---
owner: platform-enablement
audience: architects, developers, security
reviewed: 2026-09-09
review-cadence: quarterly
---

# Snowflake project-specific MCP server reference and standards

Reference architecture, security boundaries, and engineering standards for repository-embedded, project-specific Model Context Protocol (MCP) servers connecting AI coding agents to Snowflake data platforms.

Related reading: [Chapter 03 Tooling Strategy](../playbook/03-tooling-strategy.md), [Chapter 05 Rapid Prototyping](../playbook/05-rapid-prototyping.md), [Chapter 06 Security Shift-Left](../playbook/06-security-shift-left.md), [Chapter 08 GitHub + Jira](../playbook/08-github-jira.md), and [ADR 0003 Prototype on Snowflake first](../docs/adr/0003-snowflake-first-prototyping.md).

---

## 1. Architectural context and scope

This specification governs repository-embedded MCP servers (`tools/mcp/`) built as local development proofs-of-concept (POC) in project repositories.

Project-specific MCP servers embed repository domain logic, custom data structures, and local workflows for coding agents (Claude Code, GitHub Copilot CLI, Cursor) during local development, creating a clean path toward containerized deployment.

Connecting autonomous agents directly to Snowflake platforms introduces operational and security risks:

- **Ungoverned SQL execution**: Exposing raw database query tools allows agents to bypass data curation, semantic models, and business logic.
- **Credential leakage and headless hangs**: Human browser SSO (`externalbrowser`) pops interactive authentication windows that hang headless agent runtimes, CI pipelines, and background container processes.
- **Protocol framing corruption**: Writing logs or debugging strings to `stdout` breaks JSON-RPC framing over standard I/O (`stdio`), terminating client sessions.
- **Context window exhaustion**: Unbounded database query results flood LLM context windows (often exceeding 200 KB), inflating token consumption and degrading reasoning quality.
- **FinOps opacity**: Agent-driven warehouse and model consumption occurs without attribution to business initiatives or Jira Units of Work.

```mermaid
flowchart TD
    subgraph Host ["Agent Host Environment"]
        Agent["AI Coding Agent (Claude Code / Copilot CLI)"]
    end

    subgraph MCP ["Project MCP Server (tools/mcp)"]
        Transport["Transport Layer (stdio / Streamable HTTP)"]
        Guard["Governance Guardrails (Budgeting, Session Lease, QUERY_TAG)"]
        Tools["Domain Tools (Discovery, Operations, Review)"]
    end

    subgraph Snowflake ["Snowflake Cloud Data Platform"]
        Auth["Auth: Key-Pair JWT / WIF / SSO"]
        Warehouse["Compute Warehouse (Auto-Suspend: 60s)"]
        Tables["PROJECT_DEV_DB (DW / RAW / Governance Store)"]
    end

    Agent <-->|"JSON-RPC (stdio / HTTP)"| Transport
    Transport --> Guard
    Guard --> Tools
    Tools <-->|"Exclusive Lease + Parameterized SQL"| Auth
    Auth <--> Warehouse
    Warehouse <--> Tables

    classDef host fill:#E8F0FE,stroke:#1A73E8,stroke-width:2px;
    classDef mcp fill:#E6F4EA,stroke:#137333,stroke-width:2px;
    classDef sf fill:#FEF7E0,stroke:#B06000,stroke-width:2px;
    class Host host;
    class MCP mcp;
    class Snowflake sf;
```

---

## 2. The three deployment profiles

Every project MCP integration declares one of three architectural profiles:

| Profile | Execution environment | Primary use case | Ownership & boundaries |
|---|---|---|---|
| **Profile A: Custom Python MCP Server** | Local agent process or container (FastAPI / `mcp` SDK 2.x) | Project-specific domain rules, extraction pipelines, complex multi-step orchestration, custom store persistence | The project team owns transport, local authentication, connection pooling, and payload serialization. |
| **Profile B: Snowflake-Managed MCP Server** | Hosted natively inside Snowflake perimeter (`CREATE MCP SERVER`) | Cortex Agents, Cortex Analyst (semantic views), Cortex Search, and native UDFs/stored procedures | Snowflake-managed infrastructure; authenticated via Snowflake OAuth / External OAuth; bounded by native RBAC and recursion ceilings. |
| **Profile C: Streamlit in Snowflake (SiS) Adapter** | Internal Streamlit application runtime | Reusing MCP tool functions and domain logic directly within internal UI workflows | Injected `get_active_session()`. **Warning**: SiS executes with owner's rights by default; does not establish caller identity. |

```mermaid
graph LR
    subgraph ProfileA ["Profile A: Custom Python Server"]
        PyClient["Agent CLI / IDE"] -->|"stdio / Streamable HTTP"| PyServer["Python MCP Server (mcp SDK 2.x)"]
        PyServer -->|"JWT Key-Pair / SSO"| SFConn["Snowflake Python Connector"]
    end

    subgraph ProfileB ["Profile B: Snowflake-Managed"]
        ExtClient["Enterprise Agent"] -->|"OAuth 2.1"| ManagedMCP["Snowflake Managed MCP Server"]
        ManagedMCP --> CortexAgent["Cortex Agent / Analyst / Search"]
    end

    subgraph ProfileC ["Profile C: SiS Adapter"]
        SiSApp["Streamlit in Snowflake"] --> ActiveSess["Snowpark get_active_session()"]
        ActiveSess --> DomainLogic["Project Domain Services"]
    end
```

### Selection rule

1. Default to **Profile B (Managed MCP Server)** when workloads consist of natural-language business questions against curated semantic views or unstructured search over documents.
2. Select **Profile A (Custom Python MCP Server)** when the agent must orchestrate custom domain algorithms (e.g. business rule extraction, AST parsing, deterministic manifest hashing, custom review stores), execute multi-step logic outside Cortex, or run locally in offline developer test harnesses.
3. Select **Profile C (SiS Adapter)** only to share core domain functions between the headless server and the internal Streamlit web interface. An active Snowpark session is not an externally accessible MCP endpoint.

---

## 3. Security and authentication architecture

Snowflake MCP integrations enforce two distinct trust boundaries:

1. **Client $\rightarrow$ MCP Server boundary**: Authenticates the AI agent or developer to the MCP server.
2. **MCP Server $\rightarrow$ Snowflake boundary**: Authenticates the MCP server process to the Snowflake data platform.

### Boundary matrix

| Channel | Authentication standard | Required controls |
|---|---|---|
| **Client $\rightarrow$ MCP (stdio)** | Local process inheritance | Bind strictly to standard input/output. Require local machine process isolation. |
| **Client $\rightarrow$ MCP (HTTP)** | OAuth 2.1 bearer access token | Verify bearer-token signature, issuer, audience, expiry, and scopes. Validate `Origin` header. Bind listening socket strictly to `127.0.0.1` unless behind an enterprise reverse proxy with mTLS. |
| **MCP $\rightarrow$ Snowflake (Headless/CI)** | Workload Identity Federation (WIF) or RSA JWT Key-Pair | RSA 2048-bit key in PKCS#8 format (`.p8`). Retrieve private keys at runtime from AWS Secrets Manager or use WIF; never store keys in environment variables, config files, or git. |
| **MCP $\rightarrow$ Snowflake (Interactive)** | Named SSO profile (`~/.snowflake/connections.toml`) | Used only when human is present to complete IdP browser challenge (`externalbrowser`). |

### Headless vs. interactive authentication

Unattended processes (Copilot CLI plan loops, CI test runners, Docker containers) must never configure `authenticator = "externalbrowser"`. The process will hang indefinitely awaiting a browser callback that never completes.

Headless configurations must supply a dedicated JWT key-pair connection profile:

```ini
# ~/.snowflake/connections.toml (Headless service profile)
[project-dev-jwt]
account = "<org>-<account>"
user = "SVC_PROJECT_DEV"
authenticator = "snowflake_jwt"
private_key_file = "/secrets/snowflake/rsa_key.p8"
database = "PROJECT_DEV_DB"
schema = "APP"
warehouse = "COMPUTE_WH"
role = "PROJECT_DEV_AGENT_ROLE"
```

### Least-privilege role isolation

The MCP server must connect using a dedicated functional role (e.g., `PROJECT_DEV_AGENT_ROLE`). This role:

- Must have `USAGE` on required databases, schemas, and warehouses.
- Must have `SELECT` only on declared data products (e.g. `DW.CUSTOMER_PROFILE`).
- Must have `INSERT` and `UPDATE` only on designated candidate/review tables (e.g. `RAW.CHANGE_CANDIDATE`).
- Must **never** hold `ACCOUNTADMIN`, `SECURITYADMIN`, or `SYSADMIN`.
- Must have explicit query timeouts and small warehouse assignments.

---

## 4. Transport and logging hygiene

The Model Context Protocol relies strictly on valid JSON-RPC 2.0 frames. Writing non-protocol characters to `stdout` breaks JSON-RPC framing and terminates the client transport session.

### Absolute rules

1. **Zero `stdout` logging**: Never invoke `print()`, `sys.stdout.write()`, or allow third-party libraries to output to standard out.
2. **Standard error routing**: Direct all application diagnostics, warnings, and error traces to `sys.stderr`. Handlers writing to standard error are safely captured by MCP client hosts without corrupting protocol frames.
3. **Structured event telemetry**: Emit operational events (runs, tool invocations, duration) as structured JSON objects to `sys.stderr` or asynchronously to Snowflake Event Tables.

```python
import logging
import sys

def configure_mcp_logging(level: int = logging.INFO) -> None:
    """Configure the root logger to emit records to stderr."""
    root = logging.getLogger()
    root.setLevel(level)
    for handler in list(root.handlers):
        root.removeHandler(handler)
        
    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(
        logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    )
    root.addHandler(handler)
```

---

## 5. Session governance and concurrency safety

Multi-threaded MCP servers (particularly over Streamable HTTP or containerized workers) share an underlying process. Executing global session mutations across concurrent tool calls introduces critical race conditions.

### The `QUERY_TAG` concurrency vulnerability

If Request A runs `ALTER SESSION SET QUERY_TAG = '{"tool": "A"}'`, and Request B concurrently runs `ALTER SESSION SET QUERY_TAG = '{"tool": "B"}'`, Request A's subsequent query executes with Request B's tag.

### Safe session lease pattern

Servers must never execute uncoordinated session-level mutations on shared connections. Applications must use an exclusive session lease or inject query tags via query-level parameters:

```python
from collections.abc import Callable
from contextlib import contextmanager
import json
from threading import Lock
from typing import Generator
import snowflake.connector

@contextmanager
def governed_query_lease(
    connection: snowflake.connector.SnowflakeConnection,
    session_lock: Lock,
    tool_name: str,
    unit_of_work: str,
    timeout_seconds: int = 120,
) -> Generator[snowflake.connector.cursor.SnowflakeCursor, None, None]:
    """Hold the connection lock for the full session-scoped mutation/query lifecycle."""
    with session_lock:
        cur = connection.cursor()
        tag_payload = json.dumps({
            "mcp_server": "project_mcp_server",
            "tool": tool_name,
            "uow": unit_of_work,
        })
        try:
            cur.execute(f"ALTER SESSION SET STATEMENT_TIMEOUT_IN_SECONDS = {int(timeout_seconds)}")
            cur.execute("ALTER SESSION SET QUERY_TAG = %s", (tag_payload,))
            yield cur
        finally:
            try:
                cur.execute("ALTER SESSION UNSET QUERY_TAG")
            except Exception:
                pass
            cur.close()
```

### FinOps attribution (AI-DLC chapter 03 alignment)

Every query executed by an MCP tool must stamp its `QUERY_TAG` with:

- `mcp_server`: Canonical server identifier.
- `tool`: Exact tool function invoked.
- `uow`: The Jira Unit of Work key (e.g. `PROJ-123`) or Issue key driving the agent session.

This allows Snowflake administrators to join `SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY` directly against Jira delivery metrics, satisfying the AI-DLC core metric: **Cost per validated Unit of Work**.

---

## 6. SQL safety and tool separation

Do not expose raw SQL execution tools alongside governed semantic domain tools.

### Tool segregation standard

- **Forbidden**: Exposing `SYSTEM_EXECUTE_SQL` on the same MCP server as business domain tools (`list_sections`, `build_manifest`, `run_extraction`). Doing so allows an agent to bypass semantic abstractions, business logic, and audit controls.
- **Allowed**: Exposing governed domain tools that encapsulate authorized SQL queries with fixed parameters.
- **Dedicated SQL servers**: If direct SQL execution is required for exploratory ad-hoc tasks, deploy a completely separate MCP server operating under a read-only role with restricted warehouse credits.

### Bind translation (`to_qmark_sql`)

Streamlit in Snowflake active sessions and standard Python connectors handle bind variables differently:

- Python connector supports pyformat (`%s`, `%(name)s`).
- SiS Snowpark cursors frequently fail on percent signs, forwarding `%` directly to Snowflake and raising compilation errors.

All shared query logic must compile binds to qmark (`?`) syntax or validate parameter styles strictly before cursor execution.

---

## 7. Response payload budgeting and token protection

Returning unpaginated database records or complete raw tables into an LLM context window causes token bloat, context exhaustion, and runaway API costs.

### Two-tier budgeting rule

Payload limits must be enforced **before database retrieval** and **after JSON serialization**:

1. **Pre-Retrieval Guard (SQL Level)**:
   - Always enforce `LIMIT` clauses in generated SQL (default maximum: 50 records).
   - Project explicit columns. Never issue `SELECT *`.
   - Order results deterministically to support reproducible pagination.
2. **Post-Retrieval Guard (Serialization Level)**:
   - Cap maximum serialized JSON-RPC payload size (default limit: 50 KB).
   - If an individual record or total response exceeds the byte ceiling, truncate string fields and emit a warning marker in the response payload.

For example, apply the row cap in the data-access query itself and fetch one extra row only to detect truncation:

```python
import json
from functools import wraps
from typing import Any, Callable, Dict, List

def bounded_response(max_records: int = 50, max_bytes: int = 50_000) -> Callable:
    """Decorator to enforce record count and payload byte budgets on tool returns."""
    def serialized_size(value: Any) -> int:
        return len(json.dumps(value, ensure_ascii=False).encode("utf-8"))

    def truncate_strings(value: Any, max_string_bytes: int) -> Any:
        if isinstance(value, str):
            encoded = value.encode("utf-8")
            if len(encoded) <= max_string_bytes:
                return value
            return encoded[: max_string_bytes - 3].decode("utf-8", errors="ignore") + "..."
        if isinstance(value, list):
            return [truncate_strings(item, max_string_bytes) for item in value]
        if isinstance(value, dict):
            return {
                key: truncate_strings(item, max_string_bytes)
                for key, item in value.items()
            }
        return value

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Dict[str, Any]:
            result = func(*args, **kwargs)
            if isinstance(result, list):
                total = len(result)
                truncated = total > max_records
                items = result[:max_records]
                payload = {
                    "items": items,
                    "total_count": total,
                    "returned_count": len(items),
                    "truncated": truncated,
                }
                if serialized_size(payload) <= max_bytes:
                    return payload

                payload["warning"] = (
                    f"response truncated to stay within {max_bytes} bytes"
                )
                per_item_budget = max(32, max_bytes // max(1, len(items)))
                payload["items"] = [
                    truncate_strings(item, per_item_budget)
                    for item in payload["items"]
                ]
                while payload["items"] and serialized_size(payload) > max_bytes:
                    payload["items"] = payload["items"][:-1]
                    payload["returned_count"] = len(payload["items"])
                    payload["truncated"] = True
                return payload
            return result
        return wrapper
    return decorator
```

---

## 8. Governed lifecycle and human-in-the-loop boundaries

Agents construct and analyze proposals; humans approve changes.

### Invariants for mutation tools

1. **Hold records for human review**: Tools that create or modify domain artifacts (rules, migrations, configurations) must write records strictly into an unapproved holding state (`lifecycle_status = "ready_for_review"`).
2. **Restrict approvals to humans**: Mark proposals `approved`, `published`, or `deployed` exclusively through human review workflows; do not provide approval tools to agents.
3. **Deterministic scope manifest locking**:
   - Extractions and batch transformations must execute against a locked scope manifest.
   - The manifest must record a deterministic SHA-256 hash over sorted, canonicalized source inputs and lock the coverage denominator.
4. **Idempotency keys vs. Random UUIDs**:
   - Retrying an operation after a network timeout must not create duplicate candidate records.
   - Idempotency keys must be derived deterministically:
     $$\text{idempotency\_key} = \text{SHA-256}(\text{canonical\_encode}(\text{manifest\_id}, \text{tool\_name}, \text{input\_digest}))$$

---

## 9. Standard project directory scaffold

Project repositories hosting a custom Python Snowflake MCP server must organize tools under `tools/mcp/` and maintain offline test suites under `tests/tools/`:

```text
<repository-root>/
├── tools/
│   └── mcp/
│       ├── __init__.py
│       ├── server.py              # MCPServer bootstrap and transport entry point
│       ├── auth.py                # Dual-mode auth resolver (JWT key-pair vs SSO)
│       ├── connection.py          # Session management, QUERY_TAG, cursor leases
│       ├── logging.py             # Stderr-only logging and JSON telemetry
│       ├── budgeting.py           # Two-tier token and payload budget decorators
│       └── tools/
│           ├── discovery.py       # Domain exploration and preview tools (read-only)
│           ├── operations.py      # Governed actions (writes to ready_for_review)
│           └── review.py          # Backlog inspection and human review support
├── tests/
│   └── tools/
│       ├── conftest.py            # Offline memory stores and mock Snowflake cursors
│       ├── test_connection.py     # Bind translation and profile resolution tests
│       └── test_mcp_tools.py      # Tool schema, invocation, and budgeting tests
├── .mcp.json                      # Local agent registration (Copilot CLI / Claude Code)
└── Dockerfile.mcp                 # Container definition for headless/SSE deployment
```

### Local client registration (`.mcp.json`)

```json
{
  "mcpServers": {
    "project_mcp_server": {
      "type": "local",
      "command": "python",
      "args": ["-m", "tools.mcp.server"],
      "env": {
        "SNOWFLAKE_CONNECTION_NAME": "project-dev-jwt",
        "MCP_SERVER_NAME": "project_mcp_server",
        "MCP_TRANSPORT": "stdio"
      },
      "tools": ["*"]
    }
  }
}
```

---

## 10. Offline testability standard

Continuous Integration (CI) runners and developer inner loops must verify MCP server functionality without requiring live Snowflake credentials.

### Mandatory test coverage

Every Snowflake MCP server pull request must supply automated unit tests covering:

1. **Clean stdio verification**: Verifies that importing server modules and invoking tools produces zero bytes on `sys.stdout`.
2. **Schema and type compliance**: Verifies that all tools register typed parameters and return well-formed JSON-RPC structures.
3. **Payload budget enforcement**: Verifies that result sets exceeding `max_records` are truncated with `truncated: true` and accurate counts.
4. **Idempotency verification**: Verifies that duplicate invocations with the same inputs resolve to the identical run record without duplicating database rows.
5. **Offline mock isolation**: Executes against an in-memory repository fixture (e.g. `MemoryRuleLifecycleStore`), isolating domain logic from the live Snowflake network.

---

## 11. Verification checklist for code review

Before merging any Snowflake MCP server implementation, verify:

- [ ] **Transport**: Server runs cleanly over `stdio` without printing to `stdout`. All logs use `sys.stderr`.
- [ ] **Auth**: Headless runs configure JWT Key-Pair authentication. No interactive browser SSO in automated contexts.
- [ ] **SQL Safety**: No raw SQL tools exposed on the domain server. All queries use parameterized binds.
- [ ] **FinOps**: Every query sets `QUERY_TAG` with `mcp_server`, `tool`, and `uow`. Statement timeout is $\le 120$ seconds.
- [ ] **Budgets**: Read tools enforce SQL limits ($\le 50$) and serialize bounded responses.
- [ ] **Lifecycle**: Mutating tools write exclusively to `ready_for_review`. No auto-approve tools exist.
- [ ] **Testing**: Test suite executes offline in CI without live Snowflake connection credentials.

---

## References

- [Model Context Protocol Specification](https://modelcontextprotocol.io/specification/2025-11-25)
- [Official Snowflake Documentation: Snowflake-managed MCP Server](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-mcp)
- [Snowflake Workload Identity Federation](https://docs.snowflake.com/en/user-guide/workload-identity-federation)
- [Streamlit in Snowflake: Owner's Rights Overview](https://docs.snowflake.com/en/developer-guide/streamlit/object-management/owners-rights)
- Related: [Chapter 03 — Tooling Strategy](../playbook/03-tooling-strategy.md) · [Chapter 05 — Rapid Prototyping](../playbook/05-rapid-prototyping.md) · [Chapter 06 — Security Shift-Left](../playbook/06-security-shift-left.md) · [Chapter 08 — GitHub + Jira](../playbook/08-github-jira.md)

---

Reviewed by: platform-enablement
