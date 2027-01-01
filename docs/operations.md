# Operations

## Cost ceiling

AWS spend for this project must stay below USD 40 per month. AWS budgets only notify and never stop spending, so the rules below keep the ceiling out of reach.

- Expensive or always-billing resources live in temporary stacks (`devops/terraform-temp-*`) that are applied for a session and destroyed afterwards.
- No NAT gateways, always-on instances or provisioned model throughput.
- Model tests run on the small golden set, with the cheapest model that is good enough.
- At the end of every session, check the console for leftover search collections, databases and endpoints, and look at Cost Explorer.

## Working with AWS

- Region: `eu-north-1` only. Pass `--region eu-north-1` on every CLI call, and do not rely on `AWS_REGION` in the shell.
- Use the project's own AWS profile, `obp`, for every call. Never use another profile.
- Credentials are short-lived MFA sessions. Refresh the session in a normal terminal before working.
- Ask before any change in AWS. Read-only calls (`describe`, `list`, `get`, `terraform plan`) are fine.

## Stacks

| Stack | Lifecycle | State |
|---|---|---|
| `terraform-bootstrap` | Applied once, kept | Local, in the git-ignored working directory |
| `terraform-core` | Persistent data and base IAM (planned) | S3 backend |
| `terraform-app` | Application resources (planned) | S3 backend |
| `terraform-temp-*` | Applied for a session and destroyed (planned) | S3 backend |

### terraform-bootstrap

Creates the encrypted, versioned S3 bucket that stores the state of the other stacks. The bucket name is `cadence-bikes-tfstate-<account id>`. State locking uses the S3 lock file, so no lock table is needed.

```bash
cd devops/terraform-bootstrap
terraform init
terraform plan
terraform apply      # only after approval
```

Teardown: the bucket has `prevent_destroy` and holds the state of every other stack, so it is not destroyed with the others. Destroy the other stacks first, empty the bucket including all versions, remove `prevent_destroy`, then run `terraform destroy`.
