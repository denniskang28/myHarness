# UI Reference Classification Guide

Use this guide after reading the repository baseline and inspecting the prototype.

## Classifications

- `Covered`: already represented by approved PRD, decision, feature, story, or design.
- `Defect candidate`: approved behavior exists but current implementation may not satisfy
  it. Verify actual behavior before calling it a defect.
- `Enhancement`: expands an existing approved UI capability without changing core
  semantics.
- `New`: introduces a new user-facing workflow, page, component, or behavior absent from
  the baseline.
- `Correction`: approved baseline wording conflicts with the desired UI behavior or is too
  ambiguous to support implementation.
- `Reference only`: visual inspiration with no product behavior impact.
- `Not adopted`: prototype behavior conflicts with Harness/OC2 boundaries or has been
  intentionally excluded.
- `Investigation`: evidence is insufficient to decide between covered behavior, defect,
  enhancement, or new scope.

## Baseline Update Required When

Require an `update-prd` discussion before story generation or implementation when the UI
prototype implies any of these:

- A new endpoint, request/response shape, SSE event, error behavior, or API compatibility
  commitment.
- A new response block schema or action contract.
- A new action operation beyond registered action contracts.
- Changed authorization, tenant isolation, Admin access, trace visibility, PII policy,
  guardrail behavior, external egress, retention, notification semantics, task state,
  persistence, or recovery behavior.
- A new workflow not represented by existing features or stories.
- A replacement or deprecation of an accepted decision or implemented story behavior.

## Story Candidate When

Create or recommend a story candidate when the requirement:

- is independently testable;
- can be reviewed as one coherent UI/API/behavior change;
- has clear acceptance criteria and dependencies;
- does not require unresolved baseline decisions;
- extends or modifies implemented work without rewriting the implemented story body.

For implemented stories, create linked follow-up stories using `Extends`, `Modifies`,
`Replaces`, `Supersedes`, or `Related`; do not rewrite history.

## Reference Only When

Keep a prototype element as reference-only when it is:

- pure visual style;
- generated layout code with no product behavior;
- animation or demo state not needed for MVP acceptance;
- placeholder content;
- hardcoded sample data;
- an implementation tactic that conflicts with the project's frontend/backend boundary.

## Common OC2 Risk Gates

Flag these explicitly:

- frontend calls to agents, tools, scripts, LLM providers, or downstream systems;
- client-selected principal, tenant, role, task, capability, action, or trace scope;
- notification interactions that silently trigger conversation association or capability
  invocation;
- Admin trace UI that weakens tenant isolation or exposes raw data beyond approved local/test
  rules;
- response blocks or actions rendered from unregistered schemas;
- prototype secrets, credentials, tokens, connection strings, or raw production-like data.
