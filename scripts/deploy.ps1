$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Push-Location (Join-Path $root 'terraform')
try {
    terraform init
    if ($LASTEXITCODE -ne 0) { throw 'Terraform init failed' }
    terraform validate
    if ($LASTEXITCODE -ne 0) { throw 'Terraform validate failed' }
    terraform plan
    if ($LASTEXITCODE -ne 0) { throw 'Terraform plan failed' }
    if ((Read-Host 'Type APPLY to deploy billable AWS resources') -ceq 'APPLY') {
        terraform apply
        if ($LASTEXITCODE -ne 0) { throw 'Terraform apply failed' }
    }
} finally { Pop-Location }
