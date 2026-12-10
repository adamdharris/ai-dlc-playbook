<#
.SYNOPSIS
Installs, updates or removes the QA assistant agent and the QA skills.

.DESCRIPTION
Gets a qa-skills release package and copies its skills and agent into the folders
of each agent harness. harnesses.json, next to this script, lists the harnesses and
their folders. To support a new harness, add an entry to harnesses.json.

The script records what it installed in a .qa-skills.json file in each skills folder.
On update, it removes skills that the new release no longer contains. It does not
touch other skills. It stops if a skill or agent with the same name exists that it
did not install, unless you use -Force.

The script uses only built-in PowerShell commands, so it runs in ConstrainedLanguage
mode. To download a release, it needs the GitHub CLI (gh), signed in, with SSO
authorized for the organisation.

.PARAMETER Harness
The harnesses to install to, by name from harnesses.json. The default is every
harness whose folder exists on this computer.

.PARAMETER Version
The release version to install, for example 1.2.0. The default is the latest release.

.PARAMETER Package
A qa-skills-<version>.zip file to install. Use this instead of a download.

.PARAMETER SkillsPath
A skills folder for a harness that is not in harnesses.json. Use with -AgentPath.

.PARAMETER AgentPath
An agents folder for a harness that is not in harnesses.json. Optional.

.PARAMETER Force
Replace skills or an agent with the same name that this script did not install.

.PARAMETER Uninstall
Remove the skills and agent that this script installed.

.EXAMPLE
.\install.ps1

.EXAMPLE
.\install.ps1 -Harness copilot -Version 1.2.0

.EXAMPLE
.\install.ps1 -SkillsPath D:\my-agent\skills -AgentPath D:\my-agent\agents

.EXAMPLE
.\install.ps1 -Uninstall
#>
[CmdletBinding()]
param(
    [string[]] $Harness,
    [string] $Version = 'latest',
    [string] $Package,
    [string] $SkillsPath,
    [string] $AgentPath,
    [string] $Repo = 'adamdharris/ai-dlc-playbook',
    [switch] $Force,
    [switch] $Uninstall
)

$ErrorActionPreference = 'Stop'
$TagPrefix = 'qa-skills-v'
$StateName = '.qa-skills.json'

function Expand-HomePath([string] $Path) {
    if ($Path.StartsWith('~')) { return $HOME + $Path.Substring(1) }
    return $Path
}

function Remove-Folder([string] $Path) {
    if (-not (Test-Path -LiteralPath $Path)) { return }
    $item = Get-Item -LiteralPath $Path -Force
    if ($item.LinkType) {
        # Remove only the link. Remove-Item -Recurse on a junction can delete the target's files.
        cmd /c rmdir "$Path" | Out-Null
    } else {
        Remove-Item -LiteralPath $Path -Recurse -Force
    }
}

function Read-State([string] $SkillsDir) {
    $file = Join-Path $SkillsDir $StateName
    if (-not (Test-Path -LiteralPath $file)) { return $null }
    return Get-Content -LiteralPath $file -Raw | ConvertFrom-Json
}

function Get-Targets {
    if ($SkillsPath) {
        return @(@{ Name = 'custom'; Label = 'Custom'; Skills = $SkillsPath; Agents = $AgentPath; AgentFile = '{name}.md'; AgentSource = 'agent.md' })
    }
    $tableFile = Join-Path $PSScriptRoot 'harnesses.json'
    if (-not (Test-Path -LiteralPath $tableFile)) { throw "harnesses.json not found next to install.ps1. Download it with the script." }
    $table = Get-Content -LiteralPath $tableFile -Raw | ConvertFrom-Json
    $names = @($table | ForEach-Object { $_.name })
    foreach ($h in $Harness) {
        if ($names -notcontains $h) { throw "Unknown harness '$h'. Known harnesses: $($names -join ', ')." }
    }
    $targets = @()
    foreach ($entry in $table) {
        $wanted = if ($Harness) { $Harness -contains $entry.name } else { Test-Path -LiteralPath (Expand-HomePath $entry.detect) }
        if ($wanted) {
            $targets += @{
                Name = $entry.name; Label = $entry.label
                Skills = Expand-HomePath $entry.skills; Agents = Expand-HomePath $entry.agents
                AgentFile = $entry.agentFile; AgentSource = $entry.agentSource
            }
        }
    }
    if ($targets.Count -eq 0) { throw "Found no harness folders. Use -Harness ($($names -join ', ')) or -SkillsPath." }
    return $targets
}

function Get-ReleaseTag {
    if ($Version -ne 'latest') { return "$TagPrefix$($Version.TrimStart('v'))" }
    $json = (gh release list -R $Repo --limit 200 --exclude-drafts --exclude-pre-releases --json tagName,publishedAt) -join "`n"
    if ($LASTEXITCODE -ne 0) { throw "gh release list failed. Run 'gh auth status' and check SSO for the organisation." }
    $releases = $json | ConvertFrom-Json
    $latest = $releases | Where-Object { $_.tagName.StartsWith($TagPrefix) } | Sort-Object publishedAt | Select-Object -Last 1
    if (-not $latest) { throw "No $TagPrefix* release found in $Repo." }
    return $latest.tagName
}

function Uninstall-Target($Target) {
    $state = Read-State $Target.Skills
    if (-not $state) {
        Write-Host "$($Target.Label): nothing to remove."
        return
    }
    foreach ($skill in @($state.skills)) { Remove-Folder (Join-Path $Target.Skills $skill) }
    if ($state.agentFile -and (Test-Path -LiteralPath $state.agentFile)) { Remove-Item -LiteralPath $state.agentFile -Force }
    Remove-Item -LiteralPath (Join-Path $Target.Skills $StateName) -Force
    Write-Host "$($Target.Label): removed $(@($state.skills).Count) skills and the agent."
}

function Install-Target($Target, $Manifest, [string] $PackageDir) {
    $skills = @($Manifest.skills)
    $state = Read-State $Target.Skills
    $previous = if ($state) { @($state.skills) } else { @() }
    $agentFile = $null
    if ($Target.Agents) {
        $agentFile = Join-Path $Target.Agents ($Target.AgentFile -replace '\{name\}', $Manifest.agent.name)
    }

    $conflicts = @()
    foreach ($skill in $skills) {
        if ((Test-Path -LiteralPath (Join-Path $Target.Skills $skill)) -and ($previous -notcontains $skill)) { $conflicts += "skill $skill" }
    }
    if ($agentFile -and (Test-Path -LiteralPath $agentFile) -and (-not $state -or $state.agentFile -ne $agentFile)) { $conflicts += "agent $agentFile" }
    if ($conflicts.Count -gt 0 -and -not $Force) {
        throw "$($Target.Label): these exist but this script did not install them: $($conflicts -join '; '). Use -Force to replace them."
    }

    New-Item -ItemType Directory -Force -Path $Target.Skills | Out-Null
    foreach ($old in $previous) {
        if ($skills -notcontains $old) { Remove-Folder (Join-Path $Target.Skills $old) }
    }
    foreach ($skill in $skills) {
        $dest = Join-Path $Target.Skills $skill
        Remove-Folder $dest
        Copy-Item -LiteralPath (Join-Path $PackageDir "skills\$skill") -Destination $dest -Recurse
    }

    if ($state -and $state.agentFile -and $state.agentFile -ne $agentFile -and (Test-Path -LiteralPath $state.agentFile)) {
        Remove-Item -LiteralPath $state.agentFile -Force
    }
    if ($agentFile) {
        New-Item -ItemType Directory -Force -Path $Target.Agents | Out-Null
        Copy-Item -LiteralPath (Join-Path $PackageDir "agent\$($Target.AgentSource)") -Destination $agentFile -Force
    }

    @{
        package   = $Manifest.package
        version   = $Manifest.version
        commit    = $Manifest.commit
        installed = (Get-Date -Format 'yyyy-MM-ddTHH:mm:ssK')
        skills    = $skills
        agentFile = $agentFile
    } | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $Target.Skills $StateName) -Encoding UTF8

    $agentNote = if ($agentFile) { " and the $($Manifest.agent.name) agent" } else { '' }
    Write-Host "$($Target.Label): installed $($skills.Count) skills$agentNote, version $($Manifest.version)."
}

$targets = Get-Targets
if ($Uninstall) {
    foreach ($t in $targets) { Uninstall-Target $t }
    return
}

$tempRoot = if ($env:TEMP) { $env:TEMP } elseif ($env:TMPDIR) { $env:TMPDIR } else { '/tmp' }
$work = Join-Path $tempRoot "qa-skills-$(Get-Random)"
New-Item -ItemType Directory -Force -Path $work | Out-Null
try {
    if (-not $Package) {
        if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { throw "The GitHub CLI (gh) is not installed. Install it, or use -Package." }
        $tag = Get-ReleaseTag
        Write-Host "Downloading $tag from $Repo..."
        gh release download $tag -R $Repo --pattern "qa-skills-*.zip" --dir $work
        if ($LASTEXITCODE -ne 0) { throw "gh release download failed for $tag." }
        $Package = (Get-ChildItem -LiteralPath $work -Filter 'qa-skills-*.zip' | Select-Object -First 1).FullName
    }
    if (-not $Package -or -not (Test-Path -LiteralPath $Package)) { throw "Package not found: $Package" }

    $packageDir = Join-Path $work 'package'
    New-Item -ItemType Directory -Force -Path $packageDir | Out-Null
    # tar is built into Windows 10 and later. Expand-Archive fails in ConstrainedLanguage mode on Windows PowerShell 5.1.
    if (Get-Command tar -ErrorAction SilentlyContinue) {
        tar -xf $Package -C $packageDir
        if ($LASTEXITCODE -ne 0) { throw "Could not extract $Package." }
    } else {
        Expand-Archive -LiteralPath $Package -DestinationPath $packageDir -Force
    }
    $manifest = Get-Content -LiteralPath (Join-Path $packageDir 'manifest.json') -Raw | ConvertFrom-Json

    foreach ($t in $targets) { Install-Target $t $manifest $packageDir }
    Write-Host 'Restart your agent harness to load the changes.'
} finally {
    Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
}
