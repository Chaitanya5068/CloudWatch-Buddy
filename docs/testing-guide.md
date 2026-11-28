# Testing

Run python -m pytest tests/ -v from the repository root. Stubbed AWS responses and mocks do not deploy resources. Run terraform -chdir=terraform fmt -check -recursive, terraform -chdir=terraform init -backend=false and terraform -chdir=terraform validate.

For a separately authorized live test, deploy the lab, confirm SNS, run monitoring, inspect CSV and dashboard, and verify alarm notifications. A manually forced alarm state tests notification delivery only, not actual metric detection. Destroy resources after testing. CI performs static validation and offline tests only.

Quality checks: `ruff check src tests`, `python -m pytest tests/ --cov=src --cov-report=term-missing --cov-fail-under=85`, and `python -m pip_audit`. CI enforces 85% statement coverage. New tests mock AWS clients and logging configuration.
