# Architecture

Terraform provisions EC2, IAM monitoring policy, CloudWatch alarms/dashboard and SNS email subscription. The Python application uses the AWS credential chain and discovers EC2 by Project tag. It retrieves status checks and CPU metrics, classifies health and writes local CSV and rotating logs.

CloudWatch independently sends alarm transitions to SNS; Python does not publish duplicate alerts. The existing SNS helper is reserved for optional summaries and is not part of the runtime path.

Default VPC required; no inbound rules or public IPv4 addresses. Standard EC2 metrics require no agent. Optional existing IAM role attachment is explicit via monitoring_role_name; the role must already exist and be assumable by the operator.

Python warnings use one datapoint; CloudWatch uses consecutive evaluation periods. A datapoint older than three configured periods is stale.
