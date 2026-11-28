variable "aws_region" {
  type    = string
  default = "ap-south-1"
}

variable "instance_count" {
  type    = number
  default = 2
}

variable "instance_type" {
  type    = string
  default = "t3.micro"
}

variable "cpu_threshold" {
  type    = number
  default = 80
}

variable "metric_period" {
  type    = number
  default = 300
}

variable "evaluation_periods" {
  type    = number
  default = 2
}

variable "detailed_monitoring" {
  type    = bool
  default = false
}

variable "alert_email" {
  type = string
}
