# agentic-engineering-playbook

**The guardrails, skills and review agents I use to ship production AI systems with Claude Code
and GitHub Copilot: tested, installable, and agent-agnostic.**

![ci](https://github.com/KHERCHOUCHE-ANOUAR/agentic-engineering-playbook/actions/workflows/ci.yml/badge.svg)
![hooks tested](https://img.shields.io/badge/hook%20tests-31%20passing-brightgreen)
![license](https://img.shields.io/badge/license-MIT-blue)

AI coding agents are fast. Without guardrails they are also fast at applying Terraform to prod,
printing `.env` into a transcript, or "fixing" a test by deleting it. This repo turns my working
agreement with agents into **code that runs on every agent action**, plus reusable procedures and
independent reviewers.

```bash
git clone https://github.com/KHERCHOUCHE-ANOUAR/agentic-engineering-playbook
./agentic-engineering-playbook/install.sh /path/to/your/repo
```

## What's inside

| | |
|---|---|
| **Hooks** (`claude/hooks`) | Secret-paste guard, risky-command guard (prod applies, force-push, push to main, namespace deletes), protected files (`.env`, tfstate, lockfiles), auto-format, quality gate before "done", session context. **Unit-tested.** |
| **Skills** (`claude/skills`) | `add-langgraph-node` · `eval-driven-change` · `llm-security-review` (OWASP LLM Top 10) · `write-adr` · `new-agentic-service` |
| **Subagents** (`claude/agents`) | `code-reviewer` · `infra-reviewer` · `llm-security-reviewer`: clean-context reviewers that report, never edit |
| **Copilot** (`copilot/`) | repo instructions, path-specific instructions (Python, TypeScript, Terraform), reusable prompt files |
| **Templates** | `AGENTS.md` (one source of truth for every agent), `CLAUDE.md`, `STANDARDS.md` (definition of done for agentic services) |

## How I work
Read **[docs/strategy.md](docs/strategy.md)**: which agent for which job, guardrails as code,
skills, independent review, eval-driven changes, and supervising long runs from my phone with Codync.

## Used in (private repositories, walkthrough on request)
- **mawid** (private): agentic AI receptionist
- **waraq** (private): document-intelligence pipeline
- **maarifa** (private): agentic RAG with an eval lab
- **tasdiq** (private): COD order-confirmation and fraud agent
- **raya** (private): multi-agent marketing studio

---
By **Dr. Anouar Kherchouche**, AI engineer and architect. Available for freelance work: agentic AI,
LLM platforms, AI architecture.
