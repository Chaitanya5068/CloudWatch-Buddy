# CloudWatch Buddy

CloudWatch Buddy is a Python and Terraform project for monitoring EC2 resources with AWS CloudWatch and SNS.

## Architecture

Terraform provisions EC2 instances, a least-privilege monitoring policy, SNS alerts, CPU/status-check alarms, and a CloudWatch dashboard. A modular Python application discovers project-tagged instances, retrieves health checks and CPU metrics, analyzes health, and creates timestamped CSV reports.

```text
Terraform -> EC2 + CloudWatch + SNS
Python -> EC2 API -> CloudWatch API -> CSV report
CloudWatch alarms -> SNS -> email
```

## Prerequisites

- Python 3.10+
- Terraform 1.5+
- AWS CLI configured with an AWS account
- An email address for SNS alerts

## Setup

```powershell
cd C:\Users\Chaitanya\CloudWatch-Buddy
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

For Terraform:

```powershell
cd terraform
Copy-Item terraform.tfvars.example terraform.tfvars
# Replace your-email@example.com in terraform.tfvars
terraform init
terraform plan
terraform apply
```

Confirm the SNS subscription email sent after apply.

## Run monitoring

```powershell
cd C:\Users\Chaitanya\CloudWatch-Buddy
python -m src.main
```

Reports are written to `reports/`, and rotating logs are written to `logs/monitoring.log`.

## Tests

```powershell
python -m pytest tests/ -v
```

The AWS tests use `botocore.stub.Stubber` and do not call live AWS services.

## Security

- Do not commit `.env`, `.tfvars`, Terraform state, reports, or logs.
- Python credentials come from the AWS credential chain.
- Terraform creates a read-only monitoring policy; it must be attached to the principal running Python.
- EC2 requires IMDSv2 and uses encrypted gp3 storage.
- The security group has no inbound rules.

## Cleanup

```powershell
cd C:\Users\Chaitanya\CloudWatch-Buddy\terraform
terraform destroy
```
