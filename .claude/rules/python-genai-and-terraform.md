# Python, GenAI and Terraform rules

These add to `coding-guidelines.md`; they do not replace it.

## Types and data

- Type hints on every function; `mypy --strict` must pass
- Validate at the boundary (Lambda event, API request, model output, tool input) with pydantic; trust typed objects inside
- Use `dataclass(frozen=True)` or pydantic models for data structures
- Use keyword-only arguments (`*,`) when a function takes more than one argument

## Structure

- Handlers are thin: parse the event, call `lib`, return the result
- Build clients and settings in a factory and inject them
- Configuration is typed settings per environment; no `os.environ` reads scattered through the code
- Define small domain exceptions in one place (`lib/errors.py`); catch broad `Exception` only at the handler boundary

## GenAI rules

- All Bedrock calls go through one service wrapper: model id from config, timeout, retry with backoff, token usage logged as metrics
- Prompts are files in `prompts/` with named variables; never build prompts by string concatenation inside handlers
- Treat model output and retrieved text as untrusted input: validate against a schema, never execute it or interpolate it into SQL
- SQL tools: read-only workgroup, allowlisted tables, parsed and validated before execution, row and scan limits
- Every agent tool: validated input, least-privilege role, idempotency key for writes, audit log entry
- Log request id, model id, prompt version, token counts and latency; never log raw PII

## Tests

- No network or AWS calls in unit tests; stub boto3 clients
- Evals (golden question sets) are separate from unit tests and run in CI as a gate with explicit thresholds

## Tooling

- `ruff format` and `ruff check`, `mypy --strict`, `pytest`
- `terraform fmt -check`, `terraform validate`, Checkov

## Infrastructure (Terraform)

- One file per resource group (`s3.tf`, `lambda-<name>.tf`, `state-machine.tf`); state machines as `.asl.json`
- Stacks separated by lifecycle (bootstrap, core, app, temp-*); expensive resources only in `temp-*` stacks or behind a variable that defaults to off
- Consistent tags (`cadence`, `project`, `environment`, `stack`, `temporary`) set as provider default tags, so every resource carries the `cadence` tag; no secrets in code
- Document each stack's teardown steps in `docs/operations.md`
