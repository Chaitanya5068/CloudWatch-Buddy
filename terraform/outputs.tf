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
  value = module.cloudwatch.dashboard_name
}

output "monitoring_config" {
  value = {
    AWS_REGION    = var.aws_region
    PROJECT_TAG   = "CloudWatch-Buddy"
    CPU_THRESHOLD = tostring(var.cpu_threshold)
    METRIC_PERIOD = tostring(var.metric_period)
  }
}
