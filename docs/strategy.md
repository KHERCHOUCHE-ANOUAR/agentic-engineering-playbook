# Operating model: shipping with AI coding agents

How I build production AI systems with Claude Code and GitHub Copilot without giving up
engineering rigour. The playbook in this repo is the tooling behind that.

## 1. One source of truth for every agent
`AGENTS.md` holds the project's rules (architecture, commands, conventions, "never" list). Claude
Code reads it through `CLAUDE.md` (`@AGENTS.md`), Copilot through `.github/copilot-instructions.md`,
Codex and other agents natively. Rules are written once and every agent follows the same contract.

## 2. Right agent for the job

| Task | Tool | Why |
|---|---|---|
| Multi-file features, refactors, infra, debugging across layers | **Claude Code** (terminal) | Plans, runs commands, reads output, iterates; hooks keep it inside the guardrails |
| Inline completion and small edits while I type | **Copilot** (IDE) | Lowest latency, stays in flow |
| Second opinion on a diff | **Copilot code review** on the PR + Claude `code-reviewer` subagent | Two different models reviewing reduces shared blind spots |
| Scripted checks in CI | `claude -p` / `copilot -p` in non-interactive mode | Same skills, automated |
| Supervising long agent runs away from the desk | **[Codync](https://github.com/leepokai/Codync)** on iPhone | Approve tool calls and answer agent questions from the phone; the agent runs on my machine with my own login |

## 3. Guardrails are code, not good intentions
Hooks (`claude/hooks/`) run on every agent action and are **unit-tested** (`tests/test_hooks.py`):

| Hook | Event | Effect |
|---|---|---|
| `session-context.sh` | SessionStart | Injects branch, dirty files and last CI status |
| `guard-prompt-secrets.py` | UserPromptSubmit | Blocks prompts that contain API keys/private keys |
| `guard-bash.py` | PreToolUse(Bash) | Blocks prod applies, destroys, force-push, push to main, namespace deletes, printing `.env` |
| `guard-files.py` | PreToolUse(Edit/Write) | Protects `.env*`, Terraform state, lockfiles |
| `format.sh` | PostToolUse(Edit/Write) | Formats the edited file with the project's own tools |
| `quality-gate.sh` | Stop | Runs fast checks before the agent may finish; failures go back to the agent |

## 4. Procedures become skills
Repeated, error-prone procedures are written down once as skills the agent loads on demand:
`add-langgraph-node`, `eval-driven-change`, `llm-security-review`, `write-adr`, `new-agentic-service`.
They encode *how we do it here*, so the result doesn't depend on how the request was phrased.

## 5. Review is a separate mind
Subagents (`code-reviewer`, `infra-reviewer`, `llm-security-reviewer`) start with a clean context and
see only the diff and the rules, never the implementer's reasoning. They report findings and don't
edit, so review stays independent of implementation.

## 6. Behaviour changes are measured
LLM behaviour has no compiler. Every prompt/model/retrieval change runs through the eval suite
before and after (`eval-driven-change`). Regressions block the change the same way a failing test does.

## The loop
```
plan (agent proposes, I approve) → implement (hooks format + guard) → quality gate (Stop hook)
→ code-reviewer subagent → eval suite (if behaviour changed) → PR → CI (tests, IaC, kind, security)
→ Copilot review → human merge → tag → gated production deploy
```
