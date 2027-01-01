provider "aws" {
  region  = var.region
  profile = var.aws_profile

  default_tags {
    tags = {
      project     = "cadence-bikes"
      environment = "dev"
      stack       = "bootstrap"
      temporary   = "false"
    }
  }
}

data "aws_caller_identity" "current" {}

locals {
  state_bucket_name = "cadence-bikes-tfstate-${data.aws_caller_identity.current.account_id}"
}
