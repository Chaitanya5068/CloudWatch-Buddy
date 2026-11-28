# Setup

From the repository root in PowerShell, create a virtual environment, install requirements, copy .env.example to .env and terraform/terraform.tfvars.example to terraform/terraform.tfvars. Replace the example email. Use AWS CLI SSO or another approved credential chain; verify identity with aws sts get-caller-identity.

Run scripts/deploy.ps1 to initialize, validate and plan. Deployment requires explicit confirmation and incurs AWS charges. Confirm the SNS subscription. Attach the monitoring policy to an authorized principal, or set monitoring_role_name to an existing authorized role before applying. Use that principal for Python.

Run scripts/sync_config.ps1 and copy the printed settings into .env, preserving local report/log settings. With basic monitoring use a period of at least 300 seconds. Run scripts/run_monitor.ps1. Optional scripts/schedule_monitor.ps1 registers a daily 9 AM task under the current user; credentials must be available at runtime. Remove it using Unregister-ScheduledTask -TaskName CloudWatchBuddyDaily.

Run scripts/destroy.ps1 when finished. Do not commit credentials, state or reports.
