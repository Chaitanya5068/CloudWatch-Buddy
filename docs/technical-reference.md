# Technical reference

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| AWS_REGION | ap-south-1 | AWS client region |
| PROJECT_TAG | CloudWatch-Buddy | EC2 Project tag filter |
| CPU_THRESHOLD | 80 | Warning above threshold |
| METRIC_PERIOD | 300 | CloudWatch period in seconds |
| REPORT_DIR | reports | CSV destination |
| LOG_DIR | logs | Rotating log destination |

Threshold must be greater than zero and at most 100; period must be a multiple of 60 between 60 and 600; project tag must not be blank. Keep Python and Terraform settings aligned. Basic EC2 monitoring normally uses 300-second metrics.

## Health classification precedence

1. Non-running instance: NOT_RUNNING.
2. Impaired system or instance check: CRITICAL.
3. Missing CPU datapoint: NO_DATA.
4. Metric age greater than three periods: STALE_DATA.
5. Status check not OK: UNKNOWN.
6. CPU above threshold: WARNING; otherwise HEALTHY.
7. Per-instance AWS API failure: ERROR (handled by orchestration).

## AWS API and alerting

EC2 discovery uses paginated DescribeInstances and DescribeInstanceStatus. CloudWatch GetMetricStatistics requests CPUUtilization averages over a 20-minute lookback and selects the newest timestamp. The IAM policy also permits DescribeAlarms. Terraform creates per-instance CPU and status alarms, dashboard and SNS subscription. CPU alarms use the configured threshold and evaluation periods; status alarms use maximum >=1 over two 60-second periods. SNS email confirmation is required. The optional Python SNS helper is not invoked by the monitoring workflow.

## Output and operations

CSV fields: instance_id, name, instance_type, state, private_ip, cpu_utilization, metric_timestamp, metric_age_seconds, system_status, instance_status, health. Filenames use UTC timestamps. Logs rotate at 5 MiB with three backups. A warning or critical classification is not an execution failure; ERROR rows or fatal execution errors return exit code 1.

## Security and limitations

No credentials in source; use the AWS credential chain. Terraform state and local outputs are ignored by Git. No inbound security group rules, no public IPv4, encrypted root volumes and IMDSv2 required. The demo uses documentation-range IP addresses and synthetic IDs. Live AWS metric collection and SNS delivery were verified using the operator's configured identity; least-privilege policy attachment and actual threshold breach testing have not been independently verified. See [live validation](live-validation.md). CI checks statement coverage (85% minimum), lint, dependency audit and Terraform syntax; it does not deploy.
