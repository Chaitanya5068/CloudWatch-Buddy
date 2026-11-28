$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Push-Location (Join-Path $root 'terraform')
try {
    $raw = terraform output -json monitoring_config
    if ($LASTEXITCODE -ne 0) { throw 'Terraform output failed' }
    $config = $raw | ConvertFrom-Json
    foreach ($entry in $config.PSObject.Properties) {
        Write-Output ($entry.Name + '=' + $entry.Value)
    }
} finally { Pop-Location }
