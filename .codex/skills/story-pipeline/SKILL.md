---
name: story-pipeline
description: Procedure for story-pipeline-agent to coordinate one confirmed Story or tightly related Story batch in the current repository after outer routing dispatches the coordinator. Use only for an explicit story-pipeline-agent or formal Story-pipeline request; do not use for generic implementation, testing, or review.
---

# Story Pipeline Skill

Use this skill to implement one confirmed Story or a tightly related Story batch.

This skill owns the full pipeline. The user-facing command can be short:

```text
Use story-pipeline-agent to implement <STORY-ID>.
```

## Execution Boundary

This skill is the procedure followed by `story-pipeline-agent`. It does not select, invoke,
or recursively dispatch a pipeline coordinator; that is the responsibility of the outer
agent-routing layer.

## Runtime Delegation

Role work must be delegated to the matching role agents. Never simulate those roles in the
coordinator session.

- **Codex:** spawn project custom agents from `.codex/agents/` (`design-agent`,
  `dev-agent`, `test-agent`, `review-agent`).
- **Cursor:** delegate via the Task/subagent tool to project subagents from
  `.cursor/agents/` with the same names.

If a required delegation is unavailable, stop with the failure report below instead of
performing that role yourself.

## Pipeline

1. Read `AGENTS.md` if present and relevant docs.
2. Select or validate the target Story or batch, using `docs/story-roadmap.md` and the dedicated files under `docs/stories/`.
3. Check story status, dependencies, blockers, accepted decisions, and required test levels.
4. Run the design gate:
   - Look for a relevant file under `docs/designs/`.
   - If missing, use `design-agent` with the `story-design` skill to create it.
   - If stale, incomplete, Blocked, or inconsistent with current docs/code, use `design-agent` to update it.
   - Proceed to coding only when the design is `Approved`, or when the user explicitly authorizes implementing a `Proposed` design.
5. Create or confirm the branch:
   - create new feature branches from the current `main` HEAD
   - one story: `feature/<story-id>-<short-name>`
   - batch: `feature/batch-<short-name>`
6. Use `dev-agent` with the saved design document as required context.
7. Use `test-agent` with the saved design document as required context.
8. If tests fail, return the report to `dev-agent`, fix, and rerun tests.
9. Repeat the dev/test loop at most 3 times.
10. Obtain the review-agent conclusion after tests pass. Return review findings for repair
    and repeat verification if needed.
11. If tests and review pass, reconcile the completed story or batch state before committing:
   - update the dedicated story metadata to `Implemented` and append completion evidence without changing its approved meaning;
   - update `docs/story-roadmap.md` when present, including every listed status, completed history, backlog count, and suggested-next-story entry affected by the completion;
   - update `docs/current-state.md` when present;
   - update the pipeline run log and index; and
   - search the story ID across those files and resolve contradictory current active/completed status claims, while preserving dated historical run-log events.
12. Commit, push, and create a PR into `main`.
13. Do not auto-merge.

## Markdown Run Log

Maintain one Markdown log for each pipeline run:

```text
docs/run-logs/<run-id>.md
```

Also update `docs/run-logs/index.md`. Use `docs/run-logs/README.md` as the
format contract.

The pipeline agent owns this file. Other agents should report concise Markdown
handoffs; the pipeline agent summarizes those handoffs in the run log.

The log must capture:

- run metadata and branch
- agent invocation counts for design-agent, dev-agent, test-agent, and review-agent
- first start and last end time for each invoked agent
- skill used by each agent
- each dev/test round and retry reason
- build status, test status, failure type, and return target for failed rounds
- test automation metrics reported by test-agent
- command summaries and results

Keep the log focused on coordination facts and metrics. Do not write detailed
outcome prose, JSON, or JSONL.

## Design Gate

Implementation must not start from chat memory alone.

The pipeline needs a durable design document so later agents can understand:

- why this implementation shape was chosen
- what alternatives were rejected
- which files/modules are expected to change
- which tests prove the story
- which risks and open questions remain

Proceed to coding only when:

- the design status is `Approved`, or
- the user explicitly authorizes implementing a `Proposed` design

Stop when:

- the design is `Blocked`
- a blocking open question remains unresolved
- a dependency is unmet and not explicitly mockable
- the design conflicts with an accepted decision
- the design is stale relative to current repository docs or code

## Dev/Test Loop

- Use `dev-agent` for implementation and pass the saved design document path.
- Use `test-agent` for automated tests and pass the saved design document path.
- If tests fail, return the test report to `dev-agent`.
- Repeat the dev/test loop at most 3 times.
- Treat each dev-agent implementation/fix followed by test-agent verification as one numbered round.
- Record whether each failed round is a compile failure, test failure, environment issue, missing dependency, unclear requirement, design conflict, or architecture conflict.
- Do not weaken valid tests to pass the suite.
- Keep test code in the repository for future regression.

## PR Handoff

After tests and review pass:

1. Update the completed story metadata to `Implemented` and append completion evidence.
2. Reconcile `docs/story-roadmap.md` when present: all S- or batch-status entries, completed history, counts, and the suggested next story must agree.
3. Update `docs/current-state.md` when present.
4. Update the run log and index, then search the story ID across the story, roadmap, current-state, and run-log files for contradictory current active/completed status claims; preserve dated historical run-log events.
5. Commit the branch only after the reconciliation check passes.
6. Push the branch.
7. Create a PR into `main`.
8. Do not auto-merge.

## Failure Conditions

- Blocking open question.
- Unmet dependency that is not explicitly mockable.
- Accepted decision conflict.
- Design is Blocked or not approved for implementation.
- Tests fail after 3 dev/test loops.
- Test environment is unavailable and no reasonable local verification fallback exists.
- Scope expands beyond the selected story or batch.

## Failure Report Template

```md
# Failure Report

## Story / Batch

...

## Design Document

...

## Branch

...

## Attempts

...

## Current Status

...

## Failing Tests or Blocker

...

## Root Cause Hypothesis

...

## Possible Issue Type

- unclear requirement
- design not approved
- architecture conflict
- implementation bug
- test design issue
- environment issue
- missing dependency

## Files Changed So Far

...

## Recommended Human Decision

...

## Suggested Next Prompt

...
```
