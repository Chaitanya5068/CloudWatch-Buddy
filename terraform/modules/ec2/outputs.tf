output "instance_ids" {
  value = aws_instance.monitored[*].id
}
