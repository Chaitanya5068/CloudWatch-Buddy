variable "instance_ids" {
  type = list(string)
}

variable "sns_topic_arn" {
  type = string
}

variable "aws_region" {
  type = string
}

variable "cpu_threshold" {
  type = number
}

variable "metric_period" {
  type = number
}

variable "evaluation_periods" {
  type = number
}
