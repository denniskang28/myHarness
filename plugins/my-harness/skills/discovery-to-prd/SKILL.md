---
name: discovery-to-prd
description: Turn a broad system discovery conversation, handoff, or notes into repository baseline documents such as PRD, architecture, decisions, open questions, testing strategy, current state, workflow, and AGENTS.md. Use before feature/story decomposition and before writing application code.
---

# Discovery To PRD

Use this skill after a broad product, system, architecture, or technical discovery discussion. The user-facing prompt can be short:

```text
Use discovery-to-prd skill to turn the current system analysis into repository baseline documents.
```

## Purpose

Convert discovery material into a durable repository baseline.

This skill answers:

- what system is being built
- who it is for
- what is in scope and out of scope
- what has been confirmed, proposed, rejected, or left open
- what architecture and technical direction has been discussed
- what project rules future agents should follow

Do not decompose detailed features or stories here. This skill may create a high-level feature or capability index, but detailed feature files and story breakdown belong to `prd-to-stories`.

## Inputs

Use the available discovery sources:

- current chat discussion
- attached handoff files
- user-provided notes
- existing repository docs
- architecture and technology discussion
- constraints, non-functional requirements, risks, and rejected ideas

When sources conflict, prefer explicit user confirmations and repository documents. Preserve conflicts in open questions instead of silently resolving them.

## Create Or Update

Create or update these files as appropriate:

- `AGENTS.md`
- `docs/prd.md`
- `docs/architecture.md`
- `docs/decisions.md`
- `docs/open-questions.md`
- `docs/testing.md`
- `docs/current-state.md`
- `docs/agent-workflow.md`
- `docs/handoff/requirement-analysis-handoff.md`

Do not create detailed `docs/features/*.md` story files in this skill unless the user explicitly asks for a combined one-step bootstrap. Prefer leaving story decomposition to `prd-to-stories`.

## Classification Rules

Separate material into these buckets:

- `Confirmed`: explicitly agreed requirements, constraints, or decisions
- `Draft`: plausible but not yet confirmed ideas
- `Proposed Decision`: recommended technical or product decision not yet final
- `Accepted Decision`: confirmed decision that future work must respect
- `Rejected`: ideas explicitly ruled out
- `Open Question`: unresolved question that could affect scope, design, sequencing, or tests
- `Out of Scope`: intentionally excluded work

Do not upgrade Draft or Proposed material to Confirmed unless the source clearly supports it.

## Document Requirements

`docs/prd.md` should include:

- product goal
- background and problem statement
- users and roles
- scope and out of scope
- core capabilities or feature candidates
- key business rules
- non-functional requirements
- high-level architecture references
- open question references
- baseline approval section with status `Draft` by default

`docs/architecture.md` should include:

- system overview
- main modules
- boundaries and ownership
- key runtime flows
- data and integration overview
- security, permission, observability, deployment, and testing implications
- architecture open questions

`docs/decisions.md` should use statuses:

- `Accepted`
- `Proposed`
- `Rejected`
- `Superseded`

`docs/open-questions.md` should include context, impact, related areas, and suggested next step.

`docs/testing.md` should define the initial testing strategy and expected test levels, without pretending detailed story test cases already exist.

`docs/current-state.md` should record the current phase as PRD baseline creation or review, known risks, and recommended next action.

`AGENTS.md` should define project-level source-of-truth, work types, story/design/test/git rules, and do-not rules.

## Quality Bar

The baseline is ready for user review when:

- confirmed items are clearly separated from draft or open items
- rejected ideas are preserved so they are not reintroduced accidentally
- architecture direction is explicit but not over-specified beyond the discussion
- open questions are concrete enough to resolve later
- future story decomposition can use the PRD without reading the whole chat
- no application code, migrations, or detailed implementation stories were created

## Approval Gate

End by asking the user to review the generated baseline.

The user may approve in chat:

```text
PRD baseline approved.
```

When approved, update the relevant baseline approval section if asked or if continuing in the same task. `prd-to-stories` should treat the approved repository docs as the source of truth.

## Boundaries

- Do not write application code.
- Do not create database migrations.
- Do not generate detailed stories by default.
- Do not invent facts to make the docs look complete.
- Do not treat open questions as confirmed requirements.
- Do not hide rejected ideas if they matter to future decisions.

## Output

Return:

- files created or updated
- summary of confirmed baseline
- important open questions
- proposed or accepted decisions
- recommended next command, usually:

```text
Use prd-to-stories skill to generate features, stories, roadmap, and story test matrix from the approved baseline.
```
