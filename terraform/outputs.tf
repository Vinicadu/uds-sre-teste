output "artifacts_bucket_name" {
  value = aws_s3_bucket.artifacts.bucket
}

output "gitlab_runner_role_name" {
  value = aws_iam_role.gitlab_runner.name
}
