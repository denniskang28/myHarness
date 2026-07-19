---
name: review
description: Formally review a Story branch or pull request in the current repository against its saved design, requirements, architecture, decisions, and tests. Use only when invoked by review-agent, or when the user explicitly requests a Story, branch, or PR review; do not use for general implementation or debugging.
---

# Review Skill

Use this skill to review a branch or PR against story requirements and the saved technical design.

## Required Sources

- Target story file under `docs/stories/`, including acceptance criteria.
- Saved design document under `docs/designs/`.
- Current branch or PR diff.
- Relevant architecture, decisions, open questions, and testing docs.

## Review Checklist

- Acceptance criteria coverage.
- Business rules.
- Permissions and data visibility.
- Security and sensitive data handling.
- Architecture consistency.
- Accepted decision consistency.
- Alignment with the saved design.
- Justification for deviations from design.
- Transaction consistency.
- Idempotency.
- Test coverage and regression tests.
- Documentation updates.
- When completion-state documentation is already present, check that the story metadata,
  roadmap, current state, and run-log/index agree. Do not require `Implemented` during the
  pre-commit code-review stage; the pipeline coordinator performs that final transition.
- Unrelated changes.

## Output Format

Lead with findings, ordered by severity.

```md
# Review Report

## Critical Issues

...

## Major Issues

...

## Minor Issues

...

## Missing Tests

...

## Documentation Gaps

...

## Open Questions

...
```
