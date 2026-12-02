# Live AWS validation — 2 December 2026

Region: us-east-1. Evidence is transcribed from operator-supplied terminal and AWS console screenshots; account identifiers, instance IDs, IP addresses and subscription identifiers are omitted.

| Check | Observed result |
|---|---|
| Terraform provisioning | Two t3.micro EC2 instances, dashboard, monitoring policy and SNS topic |
| EC2 discovery | Both instances running |
| Python authentication | Shared AWS credentials file used successfully |
| Live CPU collection | 0.24% and 0.15% |
| Initial health classification | UNKNOWN for both while instance checks initialized |
| CSV report | Generated successfully |
| Subsequent EC2 status checks | Both system and instance checks OK |
| CloudWatch dashboard | CPU and status metrics displayed |
| CloudWatch alarms | All four OK before manual test |
| SNS subscription | Confirmed |
| Notification delivery | Email received for manual OK-to-ALARM transition at 12:36:46 UTC |

The CPU alarm threshold is 80% over two 300-second periods. The manual alarm transition verifies CloudWatch-to-SNS delivery, not an actual CPU threshold breach. Final Python HEALTHY classification and post-test alarm recovery were not evidenced.

## Cleanup

Cleanup verification on 2 December 2026 showed an empty Terraform state, both EC2 instances terminated, no matching CloudWatch alarms or dashboard, no matching SNS topic, no project-tagged EBS volumes, and no matching IAM monitoring policy or security group. These checks cover the identified project resources, not unrelated or untagged resources or historical AWS charges.


Review `terraform plan -destroy`, then run `terraform destroy` from the terraform directory and confirm only intended resources. Verify state and AWS resource removal before deleting local state. AWS charges may apply until cleanup.

## Privacy

Raw screenshots and live reports are not published. Only sanitized observations are included.
