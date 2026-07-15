<# Report PyGuard availability and the newest local postmortem without writing state. #>
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$isWindowsHost = $env:OS -eq 'Windows_NT'
$command = Get-Command PyGuard.cmd -ErrorAction SilentlyContinue
if (-not $command) { $command = Get-Command PyGuard -ErrorAction SilentlyContinue }
$commandPath = if ($command) { $command.Source } else { $null }
if (-not $commandPath -and $isWindowsHost) {
    $candidates = @()
    if ($env:PYGUARD_HOME) {
        $candidates += Join-Path $env:PYGUARD_HOME 'PyGuard.cmd'
    }
    $candidates += Join-Path $env:LOCALAPPDATA 'Programs\PythonGuardian\PyGuard.cmd'
    $userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
    $candidates += @($userPath -split ';' | Where-Object { $_ } | ForEach-Object {
        Join-Path $_ 'PyGuard.cmd'
    })
    # Also detect a development checkout containing both this plugin and PyGuard.
    $ancestor = Get-Item -LiteralPath $PSScriptRoot
    for ($depth = 0; $depth -lt 7 -and $ancestor; $depth++) {
        $candidates += Join-Path $ancestor.FullName 'PyGuard.cmd'
        $ancestor = $ancestor.Parent
    }
    $commandPath = $candidates | Where-Object {
        Test-Path -LiteralPath $_ -PathType Leaf
    } | Select-Object -First 1
}
$evidenceRoot = Join-Path $env:LOCALAPPDATA 'PythonGuardian\jobs'
$latestJob = $null
$latestReport = $null
if (Test-Path -LiteralPath $evidenceRoot -PathType Container) {
    $latestJob = Get-ChildItem -LiteralPath $evidenceRoot -Directory -ErrorAction SilentlyContinue |
        Sort-Object LastWriteTimeUtc -Descending | Select-Object -First 1
    if ($latestJob) {
        $candidate = Join-Path $latestJob.FullName 'POSTMORTEM.md'
        if (Test-Path -LiteralPath $candidate -PathType Leaf) { $latestReport = $candidate }
    }
}
[ordered]@{
    windows = $isWindowsHost
    installed = [bool]$commandPath
    command = $commandPath
    evidence_root = $evidenceRoot
    latest_job = if ($latestJob) { $latestJob.Name } else { $null }
    latest_report = $latestReport
} | ConvertTo-Json
