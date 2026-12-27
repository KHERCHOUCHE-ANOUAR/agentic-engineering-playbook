# AGENTS.md — working agreement for AI coding agents (Claude Code, Copilot, Codex…)

<One paragraph: what this service does and for whom. Link docs/architecture.md.>

## Golden rule
The LLM **reads** and **phrases**. Deterministic code **decides** and performs side effects.

## Layout
- `apps/api` — <stack>. Agent graph: `<path>`. LLM gateway: `<path>`. Domain logic: `<path>`.
- `apps/web` — <stack>.
- `infra/` — Helm chart, Terraform modules, Terragrunt envs, kind config.

## Commands (run before you say "done")
- `make check` — lint, types, tests (coverage ≥ 85%).
- `make eval PROVIDER=<p>` — behaviour changes must not regress the eval suite.
- `make kind-up` — infra/Helm changes are verified on a local cluster.

## Conventions
- New capability = domain function + graph node + audit event + templates (all languages) + flow test.
- Tests are offline: mock provider, fixed clock, no network.
- Config via `<PREFIX>_*` env vars only. Secrets never in git.
- Conventional Commits.

## Never
- Apply infrastructure to production from an agent session.
- Edit secrets, state files or lockfiles by hand.
- Weaken or delete a test to make it pass.
