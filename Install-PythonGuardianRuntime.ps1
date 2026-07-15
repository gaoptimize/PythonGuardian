<# Build the dedicated, non-global Python Guardian runtime and verify Claude Code.

   UNTESTED (branch #3). Claude Code is an external CLI (npm @anthropic-ai/claude-code
   or the native installer), not a pip package, so this installer only builds the
   Python runtime venv and then locates/verifies the `claude` CLI. It never installs
   or upgrades a global npm/CLI on your behalf. #>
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

# Supervision uses the machine's Claude Code CLI (not pip-installed into this venv).
$claude = $null
if ($env:PYTHON_GUARDIAN_CLAUDE -and (Test-Path -LiteralPath $env:PYTHON_GUARDIAN_CLAUDE -PathType Leaf)) {
    $claude = $env:PYTHON_GUARDIAN_CLAUDE
} elseif ($env:CLAUDE_CLI_PATH -and (Test-Path -LiteralPath $env:CLAUDE_CLI_PATH -PathType Leaf)) {
    $claude = $env:CLAUDE_CLI_PATH
} else {
    foreach ($name in 'claude.exe', 'claude.cmd', 'claude') {
        $onPath = Get-Command $name -ErrorAction SilentlyContinue
        if ($onPath) { $claude = $onPath.Source; break }
    }
}
if (-not $claude) {
    foreach ($default in @(
        (Join-Path $env:USERPROFILE '.claude\local\claude.exe'),
        (Join-Path $env:APPDATA 'npm\claude.cmd'),
        (Join-Path $env:LOCALAPPDATA 'Programs\claude\claude.exe')
    )) {
        if (Test-Path -LiteralPath $default -PathType Leaf) { $claude = $default; break }
    }
}
if (-not $claude) {
    throw @(
        'Claude Code CLI was not found.',
        'Install it with `npm install -g @anthropic-ai/claude-code` (or the native installer),',
        'authenticate it (set ANTHROPIC_API_KEY, or run `claude` once and sign in),',
        'or set PYTHON_GUARDIAN_CLAUDE to the full path of the claude executable,',
        'then re-run this installer.'
    ) -join ' '
}

Push-Location $PSScriptRoot
try {
    & $runtimePython -c "import guardian_claude; print('Guardian Claude adapter import: OK')"
    if ($LASTEXITCODE) { throw 'Could not import guardian_claude from the Guardian runtime.' }
} finally {
    Pop-Location
}
$claudeVersion = & $claude --version 2>&1 | Out-String
if ($LASTEXITCODE) {
    Write-Warning "Claude was found at $claude but --version returned exit $LASTEXITCODE"
} else {
    Write-Output ("Claude Code CLI: {0}" -f $claudeVersion.Trim())
}
if (-not $env:ANTHROPIC_API_KEY) {
    Write-Warning 'ANTHROPIC_API_KEY is not set. Headless supervision needs an API key or a prior `claude` login, or turns will fail.'
}
Write-Output "Claude Code path: $claude"
Write-Output "Python Guardian runtime ready: $runtime"
