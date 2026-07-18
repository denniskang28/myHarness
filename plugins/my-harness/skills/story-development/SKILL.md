---
name: story-development
description: Implement one confirmed Story or tightly related Story batch in the current repository from its saved Approved technical design. Use only when invoked by dev-agent, or when the user explicitly requests Story implementation from an approved design; do not use for generic fixes, testing-only work, or review.
---

# Story Development Skill

Use this skill for coding a confirmed Story or tightly related Story batch.

## Required Inputs

- Target Story ID or batch.
- Target story file under `docs/stories/`.
- Saved design document path under `docs/designs/`.

## Workflow

1. Read the target story file under `docs/stories/`, including acceptance criteria.
2. Read the saved design document.
3. Read relevant architecture, decisions, open questions, testing guidance, and current code.
4. Confirm the design is `Approved`, or that the user explicitly allowed implementation from `Proposed`.
5. If code reality invalidates the design, stop and return to `design-agent`.
6. Implement the smallest change set that satisfies the story.
7. Add or update tests when appropriate.
8. Do not implement unrelated stories.
9. Do not weaken valid tests.
10. Output a test-agent handoff.

## Handoff Template

```md
# Dev Handoff

## Story / Batch

...

## Design Document

...

## Files Changed

...

## Acceptance Criteria Addressed

...

## Deviations From Design

...

## Suggested Test Focus

...
```
