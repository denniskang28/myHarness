---
name: ui-reference-intake
description: Use when a user provides external UI design artifacts such as HTML prototypes, generated CSS/JS/assets, multi-page demo flows, screenshots, or design-reference folders and wants to convert them into repository-compatible design-reference notes, adopted requirements, open questions, change classification, PRD/story planning inputs, without directly implementing or copying prototype code.
---

# UI Reference Intake

Use this skill to transform external UI prototype artifacts into repository planning inputs.
The prototype is evidence and inspiration, not application source code and not the source
of truth for product behavior.

## Default Mode

Default to read-only analysis:

- Do not write files unless the user explicitly asks to save the notes.
- Do not update PRD, decisions, stories, designs, tests, or application code.
- Do not copy prototype HTML, CSS, or JavaScript into product code.
- Generate draft Markdown outputs in the response first, then wait for confirmation.

If the user explicitly asks to save generated notes, use
`docs/design-references/ui/<prototype-slug>/` unless they specify another path.

## Inputs

Accept one or more of:

- A local HTML file.
- A folder containing multiple HTML files.
- CSS, JS, image, font, or generated asset files.
- Screenshots or exported design references.
- User notes describing target UI behavior.

## Required Baseline Reading

Before classifying product impact, read:

- `AGENTS.md`
- `docs/prd.md`
- `docs/architecture.md`
- `docs/api-contract.md`
- `docs/decisions.md`
- `docs/open-questions.md`
- `docs/testing.md`
- `docs/current-state.md`

Read related files under `docs/features/`, `docs/stories/`, `docs/designs/`,
`docs/story-roadmap.md`, and `docs/story-change-log.md` only as needed to map a
prototype behavior to existing work.

## Workflow

1. Confirm the mode and source path. If the source path is outside the workspace, ask only
   if access or scope is unclear; otherwise inspect it read-only.
2. Inventory the UI package:
   - entry HTML files;
   - secondary screens;
   - CSS;
   - JS;
   - images, fonts, icons, and generated assets;
   - files that appear demo-only or generated.
3. Inspect the prototype:
   - screens and layout regions;
   - components;
   - interaction flows;
   - visual style;
   - implied data;
   - implied API needs;
   - auth, tenant, Admin, trace, notification, task, action, PII, or egress implications.
4. Separate:
   - visual reference;
   - product behavior;
   - fake/demo data;
   - prototype-only JavaScript;
   - unsupported or unsafe behavior;
   - open questions.
5. Map findings to the repository baseline:
   - already covered by PRD/DEC/Story;
   - defect candidate against approved acceptance;
   - enhancement to existing scope;
   - new capability;
   - correction or baseline conflict;
   - baseline update required.
6. Produce draft notes using the templates in `references/note-templates.md`.
7. Apply the classification guidance in `references/classification-guide.md`.
8. Stop before saving notes, updating baseline documents, creating stories, or
   implementing UI unless the user explicitly requests the next workflow.

## Boundaries

- External HTML/JS is reference material, not application source.
- Prototype JavaScript must not be imported into `frontend/`.
- Hardcoded users, tenants, action ids, task ids, trace ids, API responses, and local
  storage values are demo data unless independently approved by the baseline.
- Product behavior must be captured in PRD, accepted decisions, API contracts, features,
  stories, or story designs.
- Frontend must call backend platform APIs only.
- New action behavior requires backend-registered action contracts.
- New response block behavior requires backend-registered block contracts.
- Admin, tenant, trace, notification, task, action, PII, guardrail, egress, and
  persistence behavior must follow existing repository authorization and policy rules.
- Opening, reading, or listing a notification must not silently associate a nudge with a
  conversation or invoke a capability unless an approved explicit backend operation exists.

## Output Format

Return a concise report with these sections:

```md
## UI Reference Intake Result

- Source:
- Mode:
- Baseline impact:
- Recommended next workflow:

### Package Inventory

### Generated Drafts

#### manifest.md

#### ui-intake.md

#### adopted-requirements.md

### Change Classification

| Ref | Classification | Baseline Impact | Next Step |
| --- | --- | --- | --- |

### Confirmation Needed
```

When the user asks to save the notes, create only the confirmed Markdown notes and any
minimal containing folders. Do not copy large prototype asset folders into the repository
unless the user explicitly requests a stable in-repo reference snapshot.
