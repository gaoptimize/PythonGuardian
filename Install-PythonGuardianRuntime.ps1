<# Build the dedicated, non-global Python Guardian runtime and verify Grok Build. #>
[CmdletBinding()]
param([string]$Python)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$runtime = Join-Path $PSScriptRoot 'guardian_venv'

if (-not $Python) {
    $candidates = @()
    $direct = Get-Command python.exe -ErrorAction SilentlyContinue
    if ($direct) { $candidates += $direct.Source }
    $launcher = Get-Command py.exe -ErrorAction SilentlyContinue
    if ($launcher) {
        foreach ($requestedVersion in '-3.13', '-3.12', '-3.11', '-3.10', '-3') {
            try {
                $found = & $launcher.Source $requestedVersion -c 'import sys; print(sys.executable)' 2>$null
                if ($LASTEXITCODE -eq 0 -and $found) { $candidates += $found; break }
            } catch { }
        }
    }
    $Python = $candidates | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } |
        Select-Object -First 1
}
if (-not $Python -or -not (Test-Path -LiteralPath $Python -PathType Leaf)) {
    throw 'Python 3.10 or newer was not found. Install Python from python.org, then run this installer again.'
}
$version = & $Python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")'
if ([version]$version -lt [version]'3.10') { throw "Python 3.10+ is required; found $version" }
if (-not (Test-Path -LiteralPath (Join-Path $runtime 'Scripts\python.exe'))) {
    & $Python -m venv $runtime
    if ($LASTEXITCODE) { throw 'Python could not create the Guardian virtual environment.' }
}
$runtimePython = Join-Path $runtime 'Scripts\python.exe'

# Guardian no longer bundles OpenAI Codex. Supervision uses the machine's Grok Build CLI.
$grok = $null
if ($env:PYTHON_GUARDIAN_GROK -and (Test-Path -LiteralPath $env:PYTHON_GUARDIAN_GROK -PathType Leaf)) {
    $grok = $env:PYTHON_GUARDIAN_GROK
} elseif ($env:GROK_CLI_PATH -and (Test-Path -LiteralPath $env:GROK_CLI_PATH -PathType Leaf)) {
    $grok = $env:GROK_CLI_PATH
} else {
    $onPath = Get-Command grok.exe -ErrorAction SilentlyContinue
    if (-not $onPath) { $onPath = Get-Command grok -ErrorAction SilentlyContinue }
    if ($onPath) { $grok = $onPath.Source }
}
if (-not $grok) {
    $defaultGrok = Join-Path $env:USERPROFILE '.grok\bin\grok.exe'
    if (Test-Path -LiteralPath $defaultGrok -PathType Leaf) { $grok = $defaultGrok }
}
if (-not $grok) {
    throw @(
        'Grok Build CLI was not found.',
        'Install Grok Build, ensure `grok` is on PATH, sign in (`grok login`),',
        'or set PYTHON_GUARDIAN_GROK to the full path of grok.exe, then re-run this installer.'
    ) -join ' '
}

Push-Location $PSScriptRoot
try {
    & $runtimePython -c "import guardian_grok; print('Guardian Grok adapter import: OK')"
    if ($LASTEXITCODE) { throw 'Could not import guardian_grok from the Guardian runtime.' }
} finally {
    Pop-Location
}
$grokVersion = & $grok --version 2>&1 | Out-String
if ($LASTEXITCODE) {
    Write-Warning "Grok was found at $grok but --version returned exit $LASTEXITCODE"
} else {
    Write-Output ("Grok Build CLI: {0}" -f $grokVersion.Trim())
}
Write-Output "Grok Build path: $grok"
Write-Output "Python Guardian runtime ready: $runtime"
