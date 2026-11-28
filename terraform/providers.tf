provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = "CloudWatch-Buddy"
      Environment = "dev"
      ManagedBy   = "Terraform"
    }
  }
}
