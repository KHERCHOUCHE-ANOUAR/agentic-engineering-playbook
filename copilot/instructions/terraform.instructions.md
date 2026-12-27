---
applyTo: "**/*.{tf,hcl}"
---
- Modules are environment-agnostic; environments compose them via Terragrunt (`live/<env>`).
- Pin providers with `~>`; variables typed with descriptions; sensitive outputs marked `sensitive`.
- No secrets in tfvars or HCL - read from environment or a secret manager.
