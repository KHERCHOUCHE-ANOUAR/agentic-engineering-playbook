---
name: new-agentic-service
description: Scaffold a new production-shaped agentic AI service (FastAPI + LangGraph + provider gateway with offline mock, Next.js UI, Helm, Terraform/Terragrunt, CI/CD, evals, Claude/Copilot config) following templates/STANDARDS.md. Use when starting a new AI product, demo or client prototype from scratch.
---

# New agentic service

1. Read `templates/STANDARDS.md` from this playbook (non-negotiables, layout, definition of done).
2. Ask for (or infer) the product name, the env-var prefix, the one-sentence job-to-be-done, the
   side effects the agent may perform, and the languages to support.
3. Write the domain model and the **list of decisions code must make** before any prompt.
4. Scaffold in this order, verifying each step: API skeleton + health/ready/metrics → gateway with
   mock provider → graph with one end-to-end route + flow test → remaining routes → eval suite →
   web UI (live demo + operator console) → Dockerfiles + compose → Helm + kind smoke test →
   Terraform modules + Terragrunt envs → CI/CD → docs + screenshots.
5. Install this playbook into the new repo: `./install.sh <repo>`.
6. Definition of done = the checklist in STANDARDS.md, with real command output.
