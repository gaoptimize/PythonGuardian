<# Deferred file cleanup invoked only by the validated uninstaller. #>
[CmdletBinding()]
param([Parameter(Mandatory)][string]$InstallRoot)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Start-Sleep -Seconds 2
$target = [System.IO.Path]::GetFullPath($InstallRoot)
$marker = Join-Path $target '.python-guardian-install'
$root = [System.IO.Path]::GetPathRoot($target)
$profile = [System.IO.Path]::GetFullPath($env:USERPROFILE)
$markerText = if (Test-Path -LiteralPath $marker -PathType Leaf) {
    (Get-Content -Raw -LiteralPath $marker).Trim()
} else {
    ''
}
if ($target -eq $root -or $target -eq $profile -or
    $markerText -notmatch '^PythonGuardian \d+\.\d+\.\d+$') {
    throw "Refusing unsafe cleanup target: $target"
}
Remove-Item -LiteralPath $target -Recurse -Force
Remove-Item -LiteralPath $PSCommandPath -Force
