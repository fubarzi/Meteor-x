$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$stage = Join-Path $root 'cache\installer_stage'
$exe = Join-Path $root 'dist\METEOR-X.exe'

if (-not (Test-Path -LiteralPath $exe)) {
    throw 'Build dist\METEOR-X.exe with build_portable.ps1 first.'
}

$resolvedRoot = [IO.Path]::GetFullPath($root).TrimEnd('\', '/')
$resolvedStage = [IO.Path]::GetFullPath($stage).TrimEnd('\', '/')
if (-not $resolvedStage.StartsWith($resolvedRoot + [IO.Path]::DirectorySeparatorChar,
                                   [StringComparison]::OrdinalIgnoreCase) -or
    $resolvedStage -ne [IO.Path]::GetFullPath((Join-Path $root 'cache\installer_stage')).TrimEnd('\', '/')) {
    throw 'Installer stage path is outside the project.'
}
if (Test-Path -LiteralPath $resolvedStage) {
    Remove-Item -LiteralPath $resolvedStage -Recurse -Force
}
New-Item -ItemType Directory -Path $resolvedStage -Force | Out-Null
Copy-Item -LiteralPath $exe -Destination $stage -Force
foreach ($file in @('meteorrx.ini', 'README.md', 'START-HERE.txt', 'LICENSE')) {
    Copy-Item -LiteralPath (Join-Path $root $file) -Destination $stage -Force
}
$driverStage = Join-Path $stage 'drivers'
New-Item -ItemType Directory -Path $driverStage -Force | Out-Null
Copy-Item -Path (Join-Path $root 'drivers\*') -Destination $driverStage -Recurse -Force

$compiler = if ($env:ISCC_EXE) { $env:ISCC_EXE } else { Get-Command ISCC.exe -ErrorAction SilentlyContinue }
if (-not $compiler) {
    foreach ($candidate in @(
        (Join-Path ${env:ProgramFiles(x86)} 'Inno Setup 6\ISCC.exe'),
        (Join-Path $env:ProgramFiles 'Inno Setup 7\ISCC.exe'),
        (Join-Path $env:ProgramFiles 'Inno Setup 6\ISCC.exe')
    )) {
        if (Test-Path -LiteralPath $candidate) { $compiler = $candidate; break }
    }
}
if (-not $compiler) { throw 'Inno Setup compiler ISCC.exe was not found.' }
$compilerPath = if ($compiler -is [string]) { $compiler } else { $compiler.Source }
& $compilerPath (Join-Path $root 'METEOR-X-Setup.iss')
if ($LASTEXITCODE -ne 0) {
    throw 'Installer build failed.'
}
