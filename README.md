# CloudWatch Buddy

Python and Terraform automation for EC2 monitoring, CloudWatch alarms and SNS notifications.

## Architecture

Terraform provisions EC2, a read-only monitoring policy, CloudWatch alarms and dashboard, and SNS email subscriptions. Python discovers tagged instances, reads health and CPU metrics, detects stale data, and produces timestamped CSV reports and rotating logs. CloudWatch alerts independently of Python.

## Quick start (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
Copy-Item terraform/terraform.tfvars.example terraform/terraform.tfvars
.\scripts\deploy.ps1
```

Before deploying, configure approved AWS credentials and replace the example alert email. Deployment is billable and requires confirmation. Confirm SNS email and ensure the Python principal has the monitoring policy. Optionally set monitoring_role_name to attach the policy to an existing role. Run scripts/sync_config.ps1 and copy its output into .env.

```powershell
.\scripts\run_monitor.ps1
.\.venv\Scripts\python.exe -m pytest tests/ -v
```

Reports and logs are local and excluded from Git. The monitor returns nonzero on API errors, including partial failures. No inbound access or public IPv4 is configured. A default VPC is required.

See [architecture](docs/architecture.md), [setup](docs/setup-guide.md) and [testing](docs/testing-guide.md). CI runs tests, lint, dependency auditing and Terraform validation, not deployment.

Clean up billable resources with scripts/destroy.ps1.
