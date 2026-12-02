# CloudWatch Buddy

**AWS resource monitoring and alert automation with Python and Terraform.**

[![CI](https://github.com/Chaitanya5068/CloudWatch-Buddy/actions/workflows/ci.yml/badge.svg?branch=feature%2Fproject-completion)](https://github.com/Chaitanya5068/CloudWatch-Buddy/actions/workflows/ci.yml)

CloudWatch Buddy discovers tagged EC2 instances, collects CPU metrics and status checks, classifies resource health, and generates timestamped CSV reports and rotating application logs. Terraform defines the AWS infrastructure and independent CloudWatch-to-SNS alerting pipeline.

## Project status

Offline monitoring verified on Windows: **28 passing tests, 96.05% statement coverage**, Ruff passed, no known dependency vulnerabilities reported by pip-audit (29 November 2026). GitHub CI passed for the demo implementation. Live AWS deployment, EC2 metric collection, dashboard visualization and CloudWatch-to-SNS email delivery were verified on 2 December 2026 in us-east-1. See [live validation evidence](docs/live-validation.md).

## Features

- Tag-based EC2 discovery and status checks using Boto3.
- CPU threshold and stale metric detection, with per-instance error handling.
- CSV reporting with spreadsheet formula-injection mitigation.
- Modular Terraform for EC2, IAM, CloudWatch and SNS.
- PowerShell deployment, monitoring, scheduling and cleanup scripts.
- Credential-free demo mode using six simulated instances.
- GitHub Actions validation without AWS deployment.

## Architecture

See the [AWS architecture and workflow diagrams](docs/architecture.md).

## Quick start: offline demo

Python 3.12 or newer is recommended (CI uses 3.12; local testing used 3.14).

```powershell
git clone -b feature/project-completion https://github.com/Chaitanya5068/CloudWatch-Buddy.git
cd CloudWatch-Buddy
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.main --demo
```

No AWS credentials are required. Reports are written to reports/ and logs to logs/ by default.

| Demo instance | CPU | Health |
|---|---:|---|
| i-demo-1 | 24% | HEALTHY |
| i-demo-2 | 92% | WARNING |
| i-demo-3 | — | NOT_RUNNING |
| i-demo-4 | 45% | CRITICAL |
| i-demo-5 | — | NO_DATA |
| i-demo-6 | 35% | STALE_DATA |

[Demo evidence and sample outputs](docs/demo-evidence.md) · [Sample CSV](docs/examples/demo-summary.csv) · [Sample log](docs/examples/demo-monitoring.log.txt)

## Repository structure

```text
src/                 Python monitoring application
  core/              Health analysis and orchestration
  services/          EC2, CloudWatch and SNS adapters
  utils/             CSV reporting and rotating logs
  demo.py            Offline simulated AWS responses
terraform/           Infrastructure configuration
  modules/           EC2, IAM, CloudWatch, SNS
scripts/             PowerShell automation
tests/               Unit and offline integration tests
docs/                Architecture, setup, testing and evidence
.github/workflows/   CI quality gates
```

## Live AWS setup

Use approved AWS credentials, a default VPC, Terraform >=1.5, and an email address you control. Follow the [setup guide](docs/setup-guide.md) before deploying. Review the plan and costs; deployment requires explicit confirmation. Confirm SNS and grant the runtime principal the monitoring policy. Synchronize Terraform outputs with Python configuration.

```powershell
.\scripts\deploy.ps1
.\scripts\sync_config.ps1
# Copy printed settings into .env before running:
.\scripts\run_monitor.ps1
```

Clean up billable resources using scripts/destroy.ps1. Do not commit credentials, Terraform state or real reports.

## Live AWS results

Two t3.micro instances were deployed in us-east-1. The Python application discovered both, collected CPU utilization (0.24% and 0.15%) and generated a CSV report. Initial UNKNOWN classifications reflected initializing instance checks; subsequent AWS status checks were OK for both. The dashboard displayed live metrics, all four alarms were OK before testing, and a manually triggered CPU alarm delivered an SNS email.

The notification test did not generate an actual CPU threshold breach. Final Python HEALTHY classification and alarm recovery were not evidenced.

### Infrastructure cleanup

Cleanup verification on 2 December 2026 showed an empty Terraform state, both EC2 instances terminated, no matching CloudWatch alarms or dashboard, no matching SNS topic, no project-tagged EBS volumes, and no matching IAM monitoring policy or security group. These checks cover the identified project resources, not unrelated or untagged resources or historical AWS charges.

[Sanitized live validation results](docs/live-validation.md)

## Quality checks

```powershell
python -m pip install pytest-cov ruff pip-audit
ruff check src tests
python -m pytest tests/ -v --cov=src --cov-report=term-missing --cov-fail-under=85
python -m pip_audit
terraform -chdir=terraform fmt -check -recursive
terraform -chdir=terraform init -backend=false
terraform -chdir=terraform validate
```

## Documentation

- [Architecture and workflows](docs/architecture.md)
- [Setup and deployment](docs/setup-guide.md)
- [Testing guide](docs/testing-guide.md)
- [Technical reference](docs/technical-reference.md)
- [Demo evidence](docs/demo-evidence.md)

## Limitations

The demo does not call AWS or send SNS email. Python warnings use a single latest datapoint; CloudWatch alarms use configured evaluation periods. The default VPC must exist. The project is a learning lab, not a production monitoring service.
