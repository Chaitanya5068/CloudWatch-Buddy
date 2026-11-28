resource "aws_iam_role_policy_attachment" "monitoring" {
  count      = var.monitoring_role_name == null ? 0 : 1
  role       = var.monitoring_role_name
  policy_arn = aws_iam_policy.monitoring.arn
}
