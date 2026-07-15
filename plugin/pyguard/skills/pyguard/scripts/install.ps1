<# Download the official PyGuard setup only after an explicit -Install switch. #>
[CmdletBinding()]
param([switch]$Install)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$version = '0.1.0'
$name = "PythonGuardian-$version-Setup.exe"
$url = "https://github.com/gaoptimize/PythonGuardian/releases/download/v$version/$name"
$expected = 'ccafaec4c7f0d7be8bc1f5f319e347c2ba6397ac62c673e7605c5d5e14924af4'

if ($env:OS -ne 'Windows_NT') { throw 'PyGuard 0.1.0 supports Windows only.' }
if (-not $Install) {
    Write-Output "Approval required. Re-run with -Install to download and open: $url"
    Write-Output "Expected SHA-256: $expected"
    exit 2
}

$downloadRoot = Join-Path $env:TEMP 'PyGuardPlugin'
New-Item -ItemType Directory -Path $downloadRoot -Force | Out-Null
$destination = Join-Path $downloadRoot $name
Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $destination
$actual = (Get-FileHash -LiteralPath $destination -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actual -ne $expected) {
    Remove-Item -LiteralPath $destination -Force -ErrorAction SilentlyContinue
    throw "PyGuard checksum mismatch. Expected $expected; received $actual."
}
Write-Output 'Checksum verified. Opening the visible current-user installer.'
Start-Process -FilePath $destination

