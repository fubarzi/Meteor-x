$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location -LiteralPath $root
$pythonExe = if ($env:METEOR_PYTHON) { $env:METEOR_PYTHON } else { (Get-Command python).Source }
$version = '4.0.2'
$zip = Join-Path $root "METEOR-X-$version-win64.zip"

& $pythonExe -m PyInstaller --noconfirm --clean METEOR-X.spec
if ($LASTEXITCODE -ne 0) { throw 'Application build failed.' }
& (Join-Path $root 'build_installer.ps1')
if ($LASTEXITCODE -ne 0) { throw 'Installer build failed.' }

$stage = Join-Path $root 'cache\installer_stage'
& $pythonExe (Join-Path $root 'verify_release.py') $stage
if ($LASTEXITCODE -ne 0) { throw 'Release staging audit failed.' }
if (Test-Path -LiteralPath $zip) { Remove-Item -LiteralPath $zip -Force }
Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $zip -CompressionLevel Optimal
& $pythonExe (Join-Path $root 'verify_release.py') $zip
if ($LASTEXITCODE -ne 0) { throw 'Portable archive audit failed.' }

Get-Item $zip, (Join-Path $root "METEOR-X-$version-Setup-win64.exe") |
    Select-Object FullName, Length
