$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Push-Location $root
try {
    $python = Join-Path $root '.venv/Scripts/python.exe'
    if (!(Test-Path $python)) { throw 'Create the project virtual environment first' }
    & $python -m src.main
    $code = $LASTEXITCODE
} finally { Pop-Location }
exit $code
