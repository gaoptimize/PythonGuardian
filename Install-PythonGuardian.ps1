<# Install Python Guardian per-user from the EXE or portable ZIP. #>
[CmdletBinding()]
param(
    [string]$InstallDir = (Join-Path $env:LOCALAPPDATA 'Programs\PythonGuardian'),
    [string]$Python
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$source = $PSScriptRoot
$destination = [System.IO.Path]::GetFullPath($InstallDir)
$sourceFull = [System.IO.Path]::GetFullPath($source)

$payload = @(
    'guardian_client.py', 'guardian_common.py', 'guardian_ctl.py', 'guardian_claude.py',
    'guardian_panic.py', 'guardian_report_viewer.pyw', 'python_arg_launcher.pyw',
    'python_console_runner.py', 'python_guardian_broker.pyw', 'pyguard.py',
    'Install-PythonFileLauncher.ps1', 'Install-PythonGuardianRuntime.ps1',
    'Install-PythonGuardian.ps1', 'Uninstall-PythonGuardian.ps1',
    'Remove-PythonGuardianFiles.ps1', 'LICENSE', 'README.md', 'readme.txt',
    'THIRD_PARTY_NOTICES.txt', 'VERSION'
)

New-Item -ItemType Directory -Path $destination -Force | Out-Null
if ($sourceFull -ne $destination) {
    foreach ($name in $payload) {
        $item = Join-Path $source $name
        if (-not (Test-Path -LiteralPath $item -PathType Leaf)) { throw "Package is missing $name" }
        Copy-Item -LiteralPath $item -Destination (Join-Path $destination $name) -Force
    }
    $injectTarget = Join-Path $destination 'guardian_inject'
    New-Item -ItemType Directory -Path $injectTarget -Force | Out-Null
    Copy-Item -LiteralPath (Join-Path $source 'guardian_inject\sitecustomize.py') `
        -Destination (Join-Path $injectTarget 'sitecustomize.py') -Force
}

$version = '0.3.0'
$versionFile = Join-Path $destination 'VERSION'
if (Test-Path -LiteralPath $versionFile -PathType Leaf) {
    $version = (Get-Content -Raw -LiteralPath $versionFile).Trim()
}
Set-Content -LiteralPath (Join-Path $destination '.python-guardian-install') `
    -Value "PythonGuardian $version" -Encoding ASCII
& (Join-Path $destination 'Install-PythonGuardianRuntime.ps1') -Python $Python
& (Join-Path $destination 'Install-PythonFileLauncher.ps1')

$uninstallKey = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\PythonGuardian'
New-Item -Path $uninstallKey -Force | Out-Null
New-ItemProperty -LiteralPath $uninstallKey -Name DisplayName -Value 'Python Guardian' `
    -PropertyType String -Force | Out-Null
New-ItemProperty -LiteralPath $uninstallKey -Name DisplayVersion -Value $version `
    -PropertyType String -Force | Out-Null
New-ItemProperty -LiteralPath $uninstallKey -Name Publisher -Value 'Thomas M. Schaefer' `
    -PropertyType String -Force | Out-Null
New-ItemProperty -LiteralPath $uninstallKey -Name URLInfoAbout `
    -Value 'mailto:Tom@6NowPossibleThings.ai' -PropertyType String -Force | Out-Null
$uninstallCommand = "powershell.exe -NoProfile -ExecutionPolicy Bypass -File `"$destination\Uninstall-PythonGuardian.ps1`""
New-ItemProperty -LiteralPath $uninstallKey -Name UninstallString -Value $uninstallCommand `
    -PropertyType String -Force | Out-Null
New-ItemProperty -LiteralPath $uninstallKey -Name QuietUninstallString -Value $uninstallCommand `
    -PropertyType String -Force | Out-Null
New-ItemProperty -LiteralPath $uninstallKey -Name NoModify -Value 1 `
    -PropertyType DWord -Force | Out-Null
New-ItemProperty -LiteralPath $uninstallKey -Name NoRepair -Value 1 `
    -PropertyType DWord -Force | Out-Null

Write-Output ''
Write-Output "Python Guardian $version installed successfully."
Write-Output "Location: $destination"
Write-Output 'Right-click a .py or .pyw file and choose Show more options.'
Write-Output 'Supervision requires Claude Code (`claude`) on this machine.'
