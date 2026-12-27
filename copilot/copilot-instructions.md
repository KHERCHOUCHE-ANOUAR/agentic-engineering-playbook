# Copilot instructions

`AGENTS.md` at the repo root is the single source of truth for every coding agent (Copilot, Claude
Code, Codex). Read it before generating code. Highlights to apply on every suggestion:

- Model output never makes business decisions; validation and side effects live in code.
- Typed boundaries (Pydantic / TypeScript types). No `Any` / `any` without a comment.
- Every behaviour change comes with a test; tests are offline (mock provider, fixed clock).
- Secrets only from environment/secret stores. Never in code, logs or examples.
- Run the project's check command before calling something done.
