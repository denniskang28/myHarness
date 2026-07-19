# UI Intake Note Templates

Use these templates for draft output. Adapt headings to the prototype, but keep the
distinction between design reference, adopted product behavior, and unsupported prototype
behavior.

## manifest.md

```md
# UI Reference Manifest

## Source

- Name:
- Source Path:
- Imported At:
- Status: Reference only
- Owner / Reviewer:

## Entry Points

| File | Purpose | Status |
| --- | --- | --- |

## Supporting Assets

| Path | Purpose | Status |
| --- | --- | --- |

## Prototype-Only Files

| Path | Reason |
| --- | --- |

## Usage Rules

- This package is a design reference, not frontend source code.
- Prototype JavaScript must not be imported into product code.
- Hardcoded data is not a product contract.
- Product behavior must be expressed through PRD, decisions, stories, designs, and API
  contracts.
```

## ui-intake.md

```md
# UI Intake: <Prototype Name>

## Summary

## Screens

| Screen | Reference File | Purpose |
| --- | --- | --- |

## Components

## Interaction Flows

### <Flow Name>

1.

## Visual Style Notes

## Implied Data

## Implied API Needs

## Security And Boundary Notes

## Baseline Mapping

| Prototype Area | Existing Baseline | Notes |
| --- | --- | --- |

## Open Questions

| Ref | Question | Impact |
| --- | --- | --- |
```

## adopted-requirements.md

```md
# Adopted Requirements From <Prototype Name>

## Adopted

| Ref | Requirement | Type | Baseline / Story | Notes |
| --- | --- | --- | --- | --- |

## Not Adopted

| Ref | Prototype Element | Reason |
| --- | --- | --- |

## Reference Only

| Ref | Prototype Element | Use |
| --- | --- | --- |

## Open Questions

| Ref | Question | Impact | Suggested Next Step |
| --- | --- | --- | --- |

## Follow-Up Classification

| Ref | Recommended Path |
| --- | --- |
```

## optional story-candidates.md

Only include this draft when the user asks for story candidates or the intake clearly
contains multiple independently testable UI capabilities.

```md
# UI Story Candidates From <Prototype Name>

| Candidate | Parent Feature | Classification | Baseline Needed | Notes |
| --- | --- | --- | --- | --- |

## Candidate: <Name>

- Proposed type:
- Depends on:
- Blocks:
- Acceptance outline:
- Test levels:
- Open questions:
```
