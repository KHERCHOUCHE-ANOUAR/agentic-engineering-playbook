---
name: add-langgraph-node
description: Add a node, route or tool to an existing LangGraph agent the safe way - typed contract change, deterministic decision logic, audit event, i18n templates, flow test, docs. Use when asked to give an agent a new capability, intent, tool or branch.
---

# Add a LangGraph node

Principle: **the model reads and phrases; code decides.** A new capability is mostly code.

1. Find the graph (`grep -rn "StateGraph(" src`) and read its module docstring and `route()`.
2. **Decision logic first**: implement the business rule as a pure function in the domain layer with
   unit tests. If you're tempted to put a rule in a prompt, put it here instead.
3. **Contract**: extend the typed extraction schema (new intent/fields) and the facts/result schema.
   Update the real-provider system prompt *and* the offline/mock provider so tests stay keyless.
4. **Node**: returns only state deltas (`facts`, `trace`, flags). Record an audit event for every
   side effect. Register it in the node list and in `route()`.
5. **User-facing text**: add templates in every supported language.
6. **Flow test**: drive a full conversation through the HTTP API; assert the `trace` path and the
   persisted side effect - not just the reply text.
7. **Docs**: update the state diagram; add an ADR if the change lets the model influence a decision
   it didn't before.
8. Run the project's check command and the eval suite (`eval-driven-change` skill).
