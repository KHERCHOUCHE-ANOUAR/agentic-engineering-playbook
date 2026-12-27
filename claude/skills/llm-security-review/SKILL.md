---
name: llm-security-review
description: Security review of an LLM/agent feature against the OWASP Top 10 for LLM applications (prompt injection, insecure output handling, excessive agency, sensitive data disclosure, unbounded consumption...). Use before shipping any feature where model output reaches tools, databases, HTML, shells or other users, or when asked for an AI security review.
---

# LLM security review

Review the diff and the surrounding agent code. For each item, answer **pass / risk / n.a.** with
`file:line` evidence.

1. **Prompt injection (direct & indirect).** Can user text or retrieved documents change what the
   agent is allowed to do? Untrusted content must be data, never instructions; tool permissions
   must not depend on the prompt.
2. **Excessive agency.** List every side effect the model can trigger. Each must pass through
   deterministic validation and, for irreversible actions, an explicit human/user confirmation.
3. **Insecure output handling.** Model output rendered as HTML/Markdown (XSS), executed (shell, SQL,
   eval), or used as a URL/path? Require escaping, parameterisation, allow-lists.
4. **Sensitive information disclosure.** Secrets, PII or other tenants' data in prompts, logs,
   traces or errors? Check log statements around LLM calls.
5. **Unbounded consumption.** Rate limits, input size caps, max tokens, timeouts, daily budget,
   loop/iteration limits on agent cycles.
6. **Supply chain & model provenance.** Pinned model ids and dependencies; no remote code in loaders.
7. **Data & retrieval poisoning.** Who can write to the knowledge base? Are sources attributed and
   citations verified in code?
8. **Overreliance.** Low-confidence outputs routed to a human? Refusal path exists and is tested?
9. **Auditability.** Every tool call and human override logged with actor and payload.
10. **Tests.** At least one adversarial eval scenario per risk marked "risk" above.

Finish with a short verdict: ship / ship with follow-ups (list) / block (list).
