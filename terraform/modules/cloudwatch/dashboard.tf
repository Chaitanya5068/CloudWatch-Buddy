resource "aws_cloudwatch_dashboard" "buddy" {
  dashboard_name = "CloudWatch-Buddy"

  dashboard_body = jsonencode({
    widgets = [
      {
        type   = "metric"
        x      = 0
        y      = 0
        width  = 24
        height = 6
        properties = {
          title  = "EC2 CPU Utilization"
          region = var.aws_region
          period = var.metric_period
          stat   = "Average"
          metrics = [
            for id in var.instance_ids :
            ["AWS/EC2", "CPUUtilization", "InstanceId", id]
          ]
        }
      },
      {
        type   = "metric"
        x      = 0
        y      = 6
        width  = 24
        height = 6
        properties = {
          title  = "EC2 Status Checks"
          region = var.aws_region
          period = 60
          stat   = "Maximum"
          metrics = [
            for id in var.instance_ids :
            ["AWS/EC2", "StatusCheckFailed", "InstanceId", id]
          ]
        }
      }
    ]
  })
}
