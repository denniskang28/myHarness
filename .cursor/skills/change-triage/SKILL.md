---
name: change-triage
description: Analyze an unexpected behavior, bug report, proposed fix, or small product request against this repository's approved evidence. Classify its change nature, recommend whether it is a patch, story, or feature, identify baseline impact and risks, and stop for user confirmation. Use before implementation, documentation changes, update-prd, or prd-to-stories when a developer is unsure whether work is a defect, correction, enhancement, new requirement, refactor, or investigation.
---

# Change Triage

Perform evidence-based, read-only intake. Do not write code, modify planning documents,
create work items, update a baseline, or start a pipeline. Recommend a classification and
wait for the user to confirm the record type and follow-up path.

## Read Evidence

Read `AGENTS.md` and the current baseline before classifying:

- `docs/prd.md`
- `docs/architecture.md`
- `docs/api-contract.md`
- `docs/decisions.md`
- `docs/open-questions.md`
- `docs/testing.md`
- `docs/current-state.md`

Then inspect only relevant evidence under `docs/features/`, `docs/stories/`,
`docs/designs/`, `docs/story-roadmap.md`, `docs/story-change-log.md`, and
`docs/run-logs/`. Inspect code, tests, migrations, API fixtures, and git history only
when they can establish the observed behavior or regression origin.

Read [classification-rules.md](references/classification-rules.md) before deciding.
Record the exact document, section, test, or implementation evidence for every material
claim. Prefer accepted decisions and explicit acceptance criteria over vague historical
descriptions or an individual's expectation.

## Separate Three Decisions

Classify every request on all three axes. `Change` is the umbrella intake record, not a
competing category.

1. **Nature:** `Defect`, `Correction`, `Enhancement`, `New`, `Refactor`, or
   `Investigation`.
2. **Delivery unit:** direct patch, Story, or Feature.
3. **Baseline impact:** none, local planning/documentation update, or incremental baseline
   update requiring `update-prd` and approval.

Do not infer a product requirement from a developer's expectation. If approved evidence is
missing or contradictory, classify the matter as `Investigation` or offer alternatives;
never assert `Defect` with high confidence.

## Determine The Nature

Apply the rules in this order:

1. Identify the expected behavior and cite the strongest approved source.
2. Identify the actual behavior and cite a reproduction, test result, API response, trace,
   or implementation path. State when this is unverified.
3. Mark `Defect` only when the actual behavior conflicts with an approved, unambiguous
   expectation.
4. Mark `Correction` when approved source documents are inaccurate, contradictory, or
   require clarification. A Correction changes the baseline before implementation.
5. Mark `Enhancement` when current behavior satisfies its approved scope but a request
   expands an existing capability.
6. Mark `New` when the desired outcome is not represented in approved scope.
7. Mark `Refactor` only when externally observable behavior, contracts, data semantics,
   security posture, and performance commitments remain unchanged.
8. Mark `Investigation` when evidence cannot distinguish a defect from an environment,
   configuration, data-fixture, documentation, or new-requirement issue.

When reasonable alternatives exist, present them. For example, if a request conflicts with
DEC-032, offer both `Defect: implementation violates DEC-032` and `Correction: change
DEC-032`, making clear that only the user can choose the latter.

## Choose Delivery And Baseline Path

Recommend a **direct patch** only for a bounded `Defect` or `Refactor` whose behavior,
acceptance boundary, owners, and regression tests are already clear. Record it as a
`BUG-xxx` or `CHG-xxx` after confirmation.

Recommend a **Story** when the result is independently testable and reviewable, has a
distinct acceptance outcome, changes more than one coherent component, or needs a design
or explicit test plan. Link it to the existing feature whenever it extends or modifies one.
Do not rewrite an Implemented Story; create a linked follow-up Story.

Recommend a **Feature** when work introduces a user-facing capability, a domain workflow,
or a platform concern that needs multiple Stories, roles, components, release steps, or
independent outcomes. A Feature is a planning container, not a synonym for a large diff.

Require an incremental baseline update when a confirmed request changes product scope,
business rules, architectural boundaries, public API/event contracts, data semantics,
authorization, tenant isolation, PII/egress policy, task state semantics, retention, or a
previously accepted decision. Route this path to `update-prd`; after explicit approval,
route it to `prd-to-stories` in incremental mode.

## Raise Risk Gates

Explicitly flag and require human confirmation for work touching any of the following:

- identity, roles, capability eligibility, authorization, or tenant isolation;
- PII, secrets, guardrails, trace representation, retention, or external egress;
- task state, idempotency, actions, persistence, migrations, or recovery;
- public HTTP/SSE contracts, response blocks, action schemas, compatibility, or replay;
- capability registry ownership, adapter boundaries, knowledge scope, or external providers.

These gates do not prove that the request is a baseline change. They prevent a low-risk
label from bypassing the project rules and require proportionate cross-cutting regression
coverage.

## Report And Stop

Return a concise report using this structure:

```md
## Change Triage

- Proposed record: BUG / CHG / Story / Feature / Investigation
- Nature: ...
- Delivery unit: direct patch / Story / Feature
- Baseline impact: none / local update / update-prd required
- Confidence: high / medium / low
- Risk gates: none / ...
- Related evidence: document and section IDs, tests, implementation evidence

### Evidence

- Approved expectation: ...
- Observed behavior: ...
- Gap or conflict: ...

### Recommended Follow-Up

- Record and links to create after confirmation: ...
- Required acceptance and regression scope: ...
- Next workflow: direct repair / story-design and story-pipeline / update-prd then prd-to-stories

### Confirmation Required

State the recommended classification and each credible alternative. Ask the user to confirm
one path before creating records, changing documentation, or implementing work.
```

If the evidence itself conflicts, list it as a baseline/documentation reconciliation issue
and recommend `update-prd` discussion before classifying any implementation work as a defect.
