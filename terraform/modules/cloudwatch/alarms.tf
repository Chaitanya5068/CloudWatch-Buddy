resource "aws_cloudwatch_metric_alarm" "cpu" {
  count = length(var.instance_ids)

  alarm_name          = "buddy-high-cpu-${count.index + 1}"
  alarm_description   = "High EC2 CPU utilization"
  namespace           = "AWS/EC2"
  metric_name         = "CPUUtilization"
  statistic           = "Average"
  comparison_operator = "GreaterThanThreshold"
  threshold           = var.cpu_threshold
  period              = var.metric_period
  evaluation_periods  = var.evaluation_periods
  dimensions          = { InstanceId = var.instance_ids[count.index] }
  alarm_actions       = [var.sns_topic_arn]
  ok_actions          = [var.sns_topic_arn]
  treat_missing_data  = "missing"
}

resource "aws_cloudwatch_metric_alarm" "status" {
  count = length(var.instance_ids)

  alarm_name          = "buddy-status-check-${count.index + 1}"
  alarm_description   = "EC2 status check failure"
  namespace           = "AWS/EC2"
  metric_name         = "StatusCheckFailed"
  statistic           = "Maximum"
  comparison_operator = "GreaterThanOrEqualToThreshold"
  threshold           = 1
  period              = 60
  evaluation_periods  = 2
  dimensions          = { InstanceId = var.instance_ids[count.index] }
  alarm_actions       = [var.sns_topic_arn]
  treat_missing_data  = "missing"
}
