$ErrorActionPreference = 'Stop'
Push-Location (Join-Path (Split-Path -Parent $PSScriptRoot) 'terraform')
try {
    terraform destroy
    if ($LASTEXITCODE -ne 0) { throw 'Terraform destroy failed' }
} finally { Pop-Location }
