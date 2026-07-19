---
name: story-design
description: Create or update a durable technical design for one confirmed Story or tightly related Story batch in the current repository. Use only when invoked by design-agent, or when the user explicitly requests Story design; do not use for implementation, testing, review, or general product brainstorming.
---

# Story Design Skill

Use this skill before coding one Story or a tightly related Story batch.

The goal is to turn story requirements and current code reality into a saved technical plan that future implementation, testing, and review agents can reference.

## Inputs

- One Story ID, multiple tightly related Story IDs, or "next eligible story".
- Optional user constraints or preferred technical direction.
- Repository documents and current code.

## Required Sources

Read as needed:

- `AGENTS.md`
- `docs/prd.md`
- `docs/features/`
- `docs/stories/`
- `docs/story-roadmap.md`
- `docs/architecture.md`
- `docs/decisions.md`
- `docs/open-questions.md`
- `docs/testing.md`
- `docs/current-state.md`
- relevant existing code

## Workflow

1. Locate the target story or batch, preferring dedicated files under `docs/stories/`.
2. Verify story status, dependencies, blockers, accepted decisions, and required test levels.
3. Inspect the current code paths that are likely to change.
4. Identify design choices, risks, and tradeoffs.
5. Ask the user concise questions when a decision materially affects architecture, data shape, API contract, security, scope, or test strategy.
6. Draft a technical design.
7. Save the design under `docs/designs/`.
8. Update the design after user feedback.
9. Mark status as `Approved` only after explicit user confirmation, or when the user has clearly delegated design approval to the agent.

## Quality Bar

A design is ready for implementation only when it:

- identifies the target story or batch and source references
- separates goals from non-goals
- reflects current code structure, not only desired architecture
- explains the chosen approach and meaningful alternatives
- calls out API, data, security, observability, and testing impact
- names unresolved questions instead of treating them as facts
- includes an implementation checklist granular enough for `dev-agent`
- gives `test-agent` enough information to verify the acceptance criteria
- records user confirmation or explicit authorization to proceed

## File Naming

For one story:

```text
docs/designs/<story-id>-<short-name>.md
```

For a batch:

```text
docs/designs/batch-<short-name>.md
```

Use lowercase slugs and keep names stable after implementation starts.

## Design Template

```md
# Design: <Story ID or Batch Name> - <Short Name>

## Status

Proposed / Approved / Superseded / Blocked

## Target Stories

- <STORY-ID>: <story title>

## Source References

- docs/stories/<story-file>.md#...
- docs/features/<feature-file>.md#...
- docs/story-roadmap.md#...
- docs/architecture.md#...
- docs/decisions.md#...
- docs/open-questions.md#...

## Context

...

## Goals

- ...

## Non-goals

- ...

## Current Code Findings

- ...

## Proposed Approach

...

## Alternatives Considered

### Option A: <name>

- Pros:
- Cons:
- Decision:

## API Impact

...

## Data / Persistence Impact

...

## Security / Permission Impact

...

## Observability Impact

...

## Test Strategy

- Unit:
- Integration:
- API:
- Permission:
- Regression:

## Rollout / Migration Notes

...

## Risks

- ...

## Open Questions

- ...

## User Confirmation

- Approved by:
- Date:
- Notes:

## Implementation Checklist

- [ ] ...
```

## Blocking Rules

Stop before coding when:

- The design is `Blocked`.
- A required open question is unresolved.
- The story dependency is unmet and not mockable.
- The design conflicts with an accepted decision.
- The user has not approved a material architecture or data contract choice.

## Ownership Boundary

This skill owns the design method and document shape.

`design-agent` owns the role boundary and interaction contract.
`story-pipeline` owns when this skill must run before implementation.
`story-development`, `test-and-regression`, and `review` own how their agents consume the saved design.

## Output

Return:

- design document path
- status
- questions needing user input
- recommended next command
