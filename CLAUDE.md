# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project

Cadence Bikes is a synthetic Helsinki e-bike subscription and service company. This repo is an internal AI assistant for its staff: it answers questions from company documents with citations, runs guarded read-only SQL over business data, and takes approved actions. All data is synthetic.

Status: skeleton only. There is no application code or infrastructure yet; the layout below is the plan.

## Planned layout

```text
.claude/rules/            coding guidelines
devops/terraform-*/       stacks split by lifecycle: bootstrap, core, app, temp-*
projects/app/             Python Lambdas, agent, tools (src/cadence/, test/)
projects/data-gen/        seeded synthetic data generators
projects/evals/           golden question sets, scoring, CI gate
datasets/sample/          committed synthetic sample data
prompts/                  prompt templates
docs/                     operations and decisions
```

## Stack

Python, Terraform (the only IaC tool), AWS-native services: S3, Glue, Athena, Lambda, Step Functions, EventBridge, API Gateway, Bedrock (models, Knowledge Bases, Guardrails), OpenSearch.

## Rules

- Follow `.claude/rules/coding-guidelines.md` and `.claude/rules/python-genai-and-terraform.md`
- Use the AWS region `eu-north-1` only, and ask before making any change in AWS
- Expensive or always-billing resources belong in temporary stacks that are destroyed after use
- All changes go through pull requests
