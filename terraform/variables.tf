variable "aws_region" {
  type    = string
  default = "ap-south-1"
}

variable "instance_count" {
  type    = number
  default = 2
  validation {
    condition     = var.instance_count >= 1 && floor(var.instance_count) == var.instance_count
    error_message = "Instance count must be a positive integer."
  }
}

variable "instance_type" {
  type    = string
  default = "t3.micro"
}

variable "cpu_threshold" {
  type    = number
  default = 80
  validation {
    condition     = var.cpu_threshold > 0 && var.cpu_threshold <= 100
    error_message = "CPU threshold must be in (0, 100]."
  }
}

variable "metric_period" {
  type    = number
  default = 300
  validation {
    condition     = var.metric_period >= 60 && var.metric_period <= 600 && var.metric_period % 60 == 0
    error_message = "Metric period must be a multiple of 60 between 60 and 600."
  }
}

variable "evaluation_periods" {
  type    = number
  default = 2
  validation {
    condition     = var.evaluation_periods >= 1 && var.evaluation_periods <= 10 && floor(var.evaluation_periods) == var.evaluation_periods
    error_message = "Evaluation periods must be an integer from 1 to 10."
  }
}

variable "detailed_monitoring" {
  type    = bool
  default = false
}

variable "alert_email" {
  type = string
  validation {
    condition     = can(regex("^[^@ ]+@[^@ ]+[.][^@ ]+$", var.alert_email)) && var.alert_email != "your-email@example.com"
    error_message = "Provide a real alert email address."
  }
}

variable "monitoring_role_name" {
  type    = string
  default = null
}
