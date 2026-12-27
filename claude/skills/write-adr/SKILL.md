---
name: write-adr
description: Record an architecture decision as a numbered ADR in docs/adr/ (context, decision, alternatives, consequences). Use when a change picks between technologies, moves a decision boundary between the LLM and code, changes hosting/infra, or when asked "why did we choose X?".
---

# Write an ADR

1. Next number: `ls docs/adr | sort | tail -1` → increment (4 digits).
2. Create `docs/adr/NNNN-kebab-title.md` with exactly these sections:
   `# NNNN. Title` · `Status: Accepted (YYYY-MM-DD)` · `## Context` · `## Decision` ·
   `## Alternatives considered` (each with why not) · `## Consequences` (good and bad).
3. Keep it under one page. State trade-offs honestly — an ADR that lists no downside is incomplete.
4. Link it from `docs/architecture.md` under "Decisions".
