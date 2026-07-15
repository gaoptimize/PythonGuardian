<# Remove Python Guardian while retaining user crash evidence. #>
[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$installRoot = [System.IO.Path]::GetFullPath($PSScriptRoot)
$marker = Join-Path $installRoot '.python-guardian-install'
$markerText = if (Test-Path -LiteralPath $marker -PathType Leaf) {
    (Get-Content -Raw -LiteralPath $marker).Trim()
} else {
    ''
}
if ($markerText -notmatch '^PythonGuardian \d+\.\d+\.\d+$') {
    throw "Refusing to uninstall: installation marker is missing from $installRoot"
}

$runtimePython = Join-Path $installRoot 'guardian_venv\Scripts\python.exe'
$control = Join-Path $installRoot 'guardian_ctl.py'
if (Test-Path -LiteralPath $runtimePython -PathType Leaf) {
    try { & $runtimePython $control stop | Out-Null } catch { }
}
& (Join-Path $installRoot 'Install-PythonFileLauncher.ps1') -Uninstall
Remove-Item -LiteralPath 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\PythonGuardian' `
    -Recurse -Force -ErrorAction SilentlyContinue
$cleanup = Join-Path $env:TEMP ("Remove-PythonGuardianFiles-{0}.ps1" -f [guid]::NewGuid())
Copy-Item -LiteralPath (Join-Path $installRoot 'Remove-PythonGuardianFiles.ps1') `
    -Destination $cleanup -Force
Start-Process -FilePath 'powershell.exe' -WindowStyle Hidden -ArgumentList @(
    '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $cleanup, '-InstallRoot', $installRoot
)
Write-Output 'Python Guardian was unregistered. Program files will be removed momentarily.'
Write-Output 'Crash evidence under %LOCALAPPDATA%\PythonGuardian was retained.'
