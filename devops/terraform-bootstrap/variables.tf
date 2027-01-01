variable "aws_profile" {
  description = "Local AWS CLI profile used for this project."
  type        = string
  default     = "obp"
}

variable "region" {
  description = "AWS region for this project. Only Stockholm is allowed."
  type        = string
  default     = "eu-north-1"

  validation {
    condition     = var.region == "eu-north-1"
    error_message = "This project runs in eu-north-1 only."
  }
}
