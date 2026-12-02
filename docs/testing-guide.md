# Testing

Run python -m pytest tests/ -v from the repository root. Stubbed AWS responses and mocks do not deploy resources. Run terraform -chdir=terraform fmt -check -recursive, terraform -chdir=terraform init -backend=false and terraform -chdir=terraform validate.

For a separately authorized live test, deploy the lab, confirm SNS, run monitoring, inspect CSV and dashboard, and verify alarm notifications. A manually forced alarm state tests notification delivery only, not actual metric detection. Destroy resources after testing. CI performs static validation and offline tests only.

Quality checks: `ruff check src tests`, `python -m pytest tests/ --cov=src --cov-report=term-missing --cov-fail-under=85`, and `python -m pip_audit`. CI enforces 85% statement coverage. New tests mock AWS clients and logging configuration.

## Offline demo

Run `python -m src.main --demo` from the repository root after installing requirements. No AWS credentials or resources are needed. Six simulated instances exercise the real monitoring pipeline and generate CSV reports and rotating logs in the configured directories. Demo IDs start with `i-demo-`; logs explicitly identify demo mode. Default settings produce HEALTHY, WARNING, NOT_RUNNING, CRITICAL, NO_DATA and STALE_DATA. Custom thresholds can change classifications (a threshold of 100 cannot produce a CPU warning). The stale response is deliberately injected even if older than the live query window. No SNS email is sent. Run without `--demo` for live monitoring.
