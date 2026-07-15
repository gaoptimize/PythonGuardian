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
if ($target -eq $root -or $target -eq $profile -or
    -not (Test-Path -LiteralPath $marker -PathType Leaf) -or
    (Get-Content -Raw -LiteralPath $marker).Trim() -ne 'PythonGuardian 0.1.0') {
    throw "Refusing unsafe cleanup target: $target"
}
Remove-Item -LiteralPath $target -Recurse -Force
Remove-Item -LiteralPath $PSCommandPath -Force
