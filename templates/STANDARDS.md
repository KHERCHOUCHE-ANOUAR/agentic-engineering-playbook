# Engineering standards for agentic AI services

Each product built with this playbook
that must read as **senior / lead AI-engineer work**: production-shaped, tested, deployable, documented.

**Reference implementation: [mawid](https://github.com/KHERCHOUCHE-ANOUAR/mawid). Mirror its structure,
quality bar and conventions.**

## Non-negotiables
1. **Git hygiene**: commits under your own identity, Conventional Commits, no secrets or build artefacts committed.
2. **Confidentiality**: no real client names or data in demos; fictional businesses are labelled as such.
3. **Golden rule: the LLM reads and phrases; deterministic code decides.** Explicit LangGraph state
   machine, typed Pydantic contracts between graph and LLM, side effects only in code, audited.
4. **Provider-agnostic LLM gateway** like `mawid/apps/api/src/mawid/llm/gateway.py`: LiteLLM for
   `anthropic | azure | openai`, plus an offline deterministic `mock` provider so the whole app, tests,
   CI and the public demo run with **zero API keys**. Token budget + graceful fallback to mock.
   Default model id: `claude-sonnet-5-5`.
5. **Tests**: pytest, mock provider, fixed clock, no network, coverage ≥ 85%, conversation/pipeline
   flow tests asserting the graph `trace` and persisted effects. `ruff` + `mypy --strict` clean.
6. **Eval suite** in `apps/api/evals/` (`python -m evals.run`) with scenarios + a markdown report,
   runnable against any provider (`make eval PROVIDER=anthropic`).

## Repo layout (same as mawid)
```
apps/api       FastAPI + LangGraph (Python 3.12, uv, hatchling, src layout), Dockerfile (multi-stage, non-root)
apps/web       Next.js 16 + Tailwind v4 (create with: CI=1 pnpm create next-app@latest web --ts --tailwind
               --app --eslint --src-dir --use-pnpm --import-alias "@/*" --turbopack --yes)
               NOTE Next 16 has breaking changes: read apps/web/node_modules/next/dist/docs/ when unsure;
               `cacheComponents` is on → wrap useSearchParams etc. in <Suspense>. output: "standalone".
infra/helm/<name>          chart with values.yaml (prod-shaped: HPA, PDB, NetworkPolicy, probes,
                           non-root, read-only FS) + values-kind.yaml
infra/kind/cluster.yaml    (use a unique cluster name = product name, hostPort as assigned)
infra/terraform/modules    neon-postgres · render-api · vercel-web (copy from mawid, rename) — must pass
                           `terraform init -backend=false && terraform validate` and `terraform fmt -check`
infra/live                 Terragrunt root.hcl + dev/prod (copy from mawid, rename) — must pass
                           `terragrunt run --all --non-interactive -- validate`
scripts/kind-smoke.sh      deploy chart on kind + a real end-to-end request through the ingress
scripts/screenshots.mjs    Playwright script that drives a real demo flow and writes docs/screenshots/*.png
.github/workflows          ci.yml + deploy.yml (copy mawid's, adapt names/paths), dependabot, CODEOWNERS,
                           PR template, copilot-instructions.md, instructions/*.instructions.md
.claude                    settings.json + hooks (guard-bash, guard-files, format, quality-gate) + 2-3 skills
                           specific to THIS product + code-reviewer/infra-reviewer agents (adapt from mawid)
AGENTS.md + CLAUDE.md (@AGENTS.md), README.md, LICENSE (MIT), SECURITY.md, CHANGELOG.md, .env.example,
Makefile (same targets as mawid), docker-compose.yml, render.yaml, .gitignore (copy mawid's FIRST)
docs/architecture.md (mermaid), docs/adr/0001..0004 (real trade-offs for this product), docs/deployment.md,
docs/screenshots/
```

## Design language (studio-wide, inspired by bold modern product sites)
Cream background `#fff8ee`, ink `#15110f`, one product accent colour (unique per product), pastel pills
(lime `#d9f26b`, lilac `#cdbdf8`, blush `#f9c6dd`, sky `#b9dcfb`, mint `#9ee6c9`), heavy display headings
with Bricolage Grotesque 800 and tight tracking (`.display` class), Inter body, rounded-3xl cards,
generous whitespace. Landing page = hero + live interactive demo (the real product, not a mock-up) +
"under the hood" panel showing the agent's trace + how-it-works + features + engineering/stack band +
footer crediting "the author" and linking the repo
`https://github.com/KHERCHOUCHE-ANOUAR/<repo>`. Plus an operator/admin console page. Mobile-friendly.

## Definition of done (verify yourself, report the actual results)
- `uv run ruff check`, `uv run mypy src`, `uv run pytest` (coverage %), `pnpm lint`, `pnpm build` all pass.
- `python -m evals.run` on mock produces a report (report the score honestly).
- `helm lint` (both values files) passes; terraform modules validate; terragrunt validate passes.
- `docker build` of both images succeeds.
- App runs locally on your assigned ports; `scripts/screenshots.mjs` captured ≥ 5 real screenshots of a
  working flow into `docs/screenshots/` — **look at them** and fix anything broken or ugly.
  (Playwright: `npm i playwright@1` in a scratch dir and `npx playwright install chromium` if needed.)
- Do NOT run kind (the lead runs kind smoke tests serially). Stop every server/process you started.
- One commit on `main` (Conventional Commit message ending with
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`), clean `git status`, no secrets, no
  `node_modules`/`.venv`/`.terraform` committed (`git gc --prune=now` after).
- Final report: what was built, every command you ran to verify and its result, eval score, known gaps.

