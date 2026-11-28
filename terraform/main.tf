module "ec2" {
  source = "./modules/ec2"

  instance_count      = var.instance_count
  instance_type       = var.instance_type
  detailed_monitoring = var.detailed_monitoring
}

module "iam" {
  source               = "./modules/iam"
  monitoring_role_name = var.monitoring_role_name
}

module "sns" {
  source      = "./modules/sns"
  alert_email = var.alert_email
}

module "cloudwatch" {
  source = "./modules/cloudwatch"

  instance_ids       = module.ec2.instance_ids
  sns_topic_arn      = module.sns.topic_arn
  aws_region         = var.aws_region
  cpu_threshold      = var.cpu_threshold
  metric_period      = var.metric_period
  evaluation_periods = var.evaluation_periods
}
