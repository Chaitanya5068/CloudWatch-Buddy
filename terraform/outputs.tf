output "instance_ids" {
  value = module.ec2.instance_ids
}

output "sns_topic_arn" {
  value = module.sns.topic_arn
}

output "monitoring_policy_arn" {
  value = module.iam.policy_arn
}

output "dashboard_name" {
  value = "CloudWatch-Buddy"
}
