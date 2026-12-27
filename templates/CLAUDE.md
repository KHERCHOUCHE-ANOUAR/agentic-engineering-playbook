@AGENTS.md

## Claude Code specifics
- Hooks (`.claude/settings.json`) format edited files, block risky commands and secret access,
  and run the quality gate before you stop. If the gate fails, fix the cause.
- Skills: `add-langgraph-node`, `eval-driven-change`, `llm-security-review`, `write-adr`,
  `new-agentic-service`. Subagents: `code-reviewer`, `infra-reviewer`, `llm-security-reviewer`.
- For anything non-trivial: plan first, implement, run `code-reviewer`, then open the PR.
