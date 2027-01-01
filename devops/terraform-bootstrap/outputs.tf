output "state_bucket_name" {
  description = "Bucket that holds the Terraform state of the other stacks."
  value       = aws_s3_bucket.terraform_state.id
}
