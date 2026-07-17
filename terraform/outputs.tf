output "api_public_ip" {
  description = "Public IP address of the API instance"
  value       = aws_instance.api.public_ip
}

output "reports_bucket_name" {
  description = "S3 bucket used for automation reports"
  value       = aws_s3_bucket.reports.bucket
}
