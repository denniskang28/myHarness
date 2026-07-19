---
name: partial-ui-reference-intake
description: Use when a user wants to reference only a specific region, component, state, or interaction from an external UI prototype such as HTML/CSS/JS/screenshots, while an existing PRD, decision, story, design, or current implementation remains the governing target. Produces a scoped partial-reference note, discovers likely target stories/files when the user does not know them, checks repository boundaries, and gives escalation guidance without doing a full UI intake, PRD update, story generation, or implementation by default.
---

# Partial UI Reference Intake

Use this skill for scoped UI reference only. It is a constrained wrapper around
`ui-reference-intake`: reuse its safety boundaries and classification guide, but keep the
analysis limited to the user-specified region, component, state, or interaction.

## Default Mode

- Read-only unless the user explicitly asks to save notes or implement.
- Analyze only the specified region, component, state, or flow.
- Do not analyze the whole prototype unless needed to understand the scoped reference.
- Do not produce full `manifest.md`, `ui-intake.md`, or `adopted-requirements.md`.
- Do not update PRD, create stories, update designs, or implement code by default.
- Output a partial-reference note draft and an escalation decision first.

## Reuse

Before classification, load the sibling `ui-reference-intake` skill and read its
classification guide (`references/classification-guide.md` inside that skill).
Resolve it from the active runtime skills root (`.codex/skills/` or
`.cursor/skills/`), or from the plugin skills tree when bootstrapping.

Apply those boundaries and classifications, but do not follow the full UI package workflow
unless this skill escalates to full `ui-reference-intake`.

Read `references/partial-note-template.md` when drafting the partial note.

## Inputs

Infer missing details when safe. The user does not need to know the originating story,
feature, design, or implementation file.

Useful inputs include:

- source artifact path or screenshot;
- target region, component, state, or interaction;
- intended change, if known;
- whether the user wants a plan, a note, or implementation;
- target page or visible product area, if known.

Ask one concise clarification question only when the target region is ambiguous enough
that analyzing the wrong area would change scope or risk.

## Target Discovery

When the user does not provide the governing story/design or implementation target:

1. Derive search terms from the user's target phrase and the prototype region, such as
   `notification popover`, `conversation rail`, `composer`, `Admin trace list`,
   `action button`, `task detail panel`, `user identity`, or `message stream`.
2. Search repository docs first:
   - `docs/decisions.md`;
   - `docs/features/`;
   - `docs/stories/`;
   - `docs/designs/`;
   - `docs/api-contract.md`;
   - `docs/current-state.md`;
   - `docs/story-roadmap.md` when sequencing matters.
3. Search implementation only as needed:
   - `frontend/src`;
   - frontend tests;
   - styles;
   - API client code.
4. Report likely governing requirement candidates with confidence.
5. If multiple candidates match, present them and ask for confirmation only if choosing
   incorrectly would change product scope, authorization, API behavior, or risk.
6. If no baseline exists, classify the request as `Investigation` or `New` and recommend
   `change-triage` or `update-prd` before implementation.

## Baseline Reading

Read only enough baseline to identify governing requirements and risk:

- Always read `AGENTS.md` when available.
- Read directly relevant PRD, decision, story, design, API, current-state, and test
  sections discovered by search.
- Read the full baseline only if the partial reference appears to introduce new behavior,
  API shape, security semantics, tenant isolation, action behavior, notification semantics,
  trace visibility, task state, PII/egress behavior, or persistence semantics.

## Workflow

1. Restate the scoped target in one sentence.
2. Inspect only the relevant prototype region and supporting CSS/JS needed to understand
   it.
3. Perform target discovery if the governing story/design/files are unknown.
4. Extract adopted visual or interaction points.
5. Extract not-adopted prototype-only behavior, fake data, or unsafe implementation
   tactics.
6. Identify governing requirements and likely target files, with confidence.
7. Check repository boundaries using the full UI intake classification guide.
8. Decide whether the work stays partial or escalates to:
   - full `ui-reference-intake`;
   - `change-triage`;
   - `update-prd`;
   - `prd-to-stories`;
   - story-design update;
   - direct implementation after user confirmation.
9. Output a partial-reference note draft and stop unless the user asked for file writes or
   implementation.

## Save Location

When the user asks to save the note, prefer:

`docs/design-references/ui/<prototype-slug>/notes/<target-slug>-reference.md`

If the note belongs to an existing story design, reference it from the design rather than
embedding large prototype excerpts.

## Output Format

Return:

```md
## Partial UI Reference Intake Result

- Source:
- Scoped target:
- Target discovery:
- Governing requirements:
- Baseline impact:
- Recommended next workflow:

### Partial Reference Note Draft

### Boundary Checks

### Escalation Decision

### Confirmation Needed
```

If the user asked for an implementation plan, add likely files and verification scope. If
the user asked for implementation, perform this intake first, then continue only when the
change does not require a baseline update or unresolved user confirmation.
