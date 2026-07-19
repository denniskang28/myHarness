---
name: update-prd
description: Incrementally update an existing approved product and architecture baseline after new requirements are discussed. Use for repositories that already have a PRD, architecture, decisions, open questions, testing strategy, current state, and possibly implemented stories. Preserve historical intent, classify uncertainty explicitly, and stop before story decomposition or application-code changes.
---

# Update PRD

Incrementally reconcile the current requirements discussion with the repository baseline. Treat this as a baseline-change workflow, not initial product discovery and not story planning.

## Read First

Read these files before editing:

- `AGENTS.md`
- `docs/prd.md`
- `docs/architecture.md`
- `docs/api-contract.md`
- `docs/decisions.md`
- `docs/open-questions.md`
- `docs/testing.md`
- `docs/current-state.md`

Read `docs/features/`, `docs/stories/`, `docs/story-roadmap.md`, and `docs/designs/` when they exist only to understand implemented, in-development, or planned work. Do not modify them in this skill.

Use the current discussion, supplied notes or handoffs, and existing repository documents as inputs. Prefer explicit user confirmations and accepted repository decisions when sources conflict. Record unresolved conflicts instead of choosing silently.

## Classify The Change

For every material change, identify one baseline change type:

- `New`: introduces a capability, constraint, or user outcome not in the baseline.
- `Enhancement`: expands existing behavior without replacing it.
- `Correction`: clarifies or fixes an inaccurate requirement, rule, or acceptance assumption.
- `Replacement`: introduces a preferred behavior that replaces prior intent.
- `Deprecation`: removes or stops planning a prior behavior.

Classify the certainty of each requirement or decision separately:

- `Confirmed`: explicitly agreed requirement or constraint.
- `Draft`: plausible idea not yet agreed.
- `Proposed Decision`: recommended direction pending agreement.
- `Accepted Decision`: confirmed direction future work must respect.
- `Rejected`: explicitly ruled-out option.
- `Open Question`: unresolved issue that affects scope, design, sequencing, or tests.
- `Out of Scope`: intentionally excluded work.

Do not promote a draft or proposal to confirmed status without explicit support in the input.

## Update The Baseline

Apply the smallest coherent document changes needed to reflect the classified changes:

- Update `docs/prd.md` for product goal, users, scope, capabilities, business rules, non-functional requirements, and references to architecture or open questions.
- Update `docs/architecture.md` only when boundaries, modules, runtime flows, data/integration design, security, deployment, observability, or testing implications change.
- Update `docs/api-contract.md` when a confirmed change affects a platform API, public event, request or response shape, error behavior, or compatibility expectation. Keep endpoint and payload details as open questions when they are not yet agreed.
- Append or update `docs/decisions.md` with `Accepted`, `Proposed`, `Rejected`, or `Superseded` decisions. Preserve prior accepted decisions as history; mark them `Superseded` when replaced rather than deleting them.
- Update `docs/open-questions.md` with each unresolved question's context, impact, related areas, and suggested next step.
- Update `docs/testing.md` when a changed requirement alters the required test levels, strategy, or risks. Do not write story-level test cases.
- Update `docs/current-state.md` with the current planning state, material risks, and the next action.
- Update `AGENTS.md` only when a newly confirmed project-wide working rule is needed.

Preserve implemented behavior and previously confirmed intent as historical context. Do not rewrite an implemented result to make it appear as though the new requirement always existed. For changes that affect implemented or in-development work, describe the impact in the baseline and defer the linked-story work to `prd-to-stories` incremental planning.

If a material confirmed change alters approved baseline semantics, mark the affected approval section as needing incremental review. Do not auto-approve it. Do not downgrade an approved baseline solely because the discussion contains unrelated drafts or open questions.

## Boundaries

Do not:

- create or modify `docs/features/`, `docs/stories/`, `docs/story-roadmap.md`, `docs/story-change-log.md`, `docs/designs/`, or pipeline run logs;
- write application code, migrations, API implementations, or tests;
- renumber or reinterpret existing stories;
- invent requirements, decisions, or resolutions for open questions;
- silently erase rejected, accepted, superseded, or implemented history.

## Validate And Hand Off

Before finishing, verify that cross-references among the changed baseline documents remain accurate and run `git diff --check`.

Return:

- changed files and a concise change map;
- confirmed changes, proposed decisions, and open questions;
- any impact on implemented or in-development work;
- an explicit request for incremental baseline approval.

After the user approves the updated baseline, recommend:

```text
Use prd-to-stories in incremental planning mode. Compare the approved baseline update against existing features, stories, roadmap, and testing matrix. Preserve stable IDs and do not rewrite Implemented stories.
```
