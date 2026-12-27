---
name: eval-driven-change
description: Change an LLM prompt, model, retrieval setting or agent route safely by measuring before and after with the project's eval suite. Use whenever a change could alter model behaviour - prompt edits, model/provider swaps, temperature, chunking, top-k, new graph routes - or when asked "is the new prompt better?".
---

# Eval-driven change

Prompts are code with no compiler. Never ship a behaviour change on vibes.

1. **Baseline.** On the unchanged branch run the eval suite (usually `make eval PROVIDER=<p>` or
   `python -m evals.run`) and save the report as `evals/baseline.md` (not committed).
2. **Add the case first.** If the change fixes a failure, add a scenario that reproduces it and
   confirm it fails on the baseline.
3. **Change one variable at a time** (prompt *or* model *or* retrieval setting).
4. **Re-run** with the same provider and seed/clock. Compare: overall score, per-scenario diffs,
   latency p50/p95, tokens per turn (cost).
5. **Decide with a rule, not a feeling:** accept only if the target scenario passes, no previously
   passing scenario regresses, and cost/latency stay within ±20% unless the gain justifies it.
6. Put the before/after table in the PR description. Commit the new scenarios with the change.

If no eval suite exists yet, create `evals/` with 10 scenarios from real or realistic user
messages (happy paths, edge cases, adversarial/prompt-injection, refusal cases) before changing anything.
