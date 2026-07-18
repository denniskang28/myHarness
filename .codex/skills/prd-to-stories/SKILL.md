---
name: prd-to-stories
description: Convert an approved repository PRD baseline into feature files, stories, story roadmap, dependencies, statuses, priorities, development batches, and story-level testing guidance; also incrementally reconcile later PRD changes against existing features, stories, roadmap, and test matrix. Use after discovery-to-prd and PRD baseline approval, and whenever PRD changes need to update the story backlog before design-agent or story-pipeline-agent implementation.
---

# PRD To Stories

Use this skill after the PRD baseline has been reviewed and approved.

For first-time decomposition, the user-facing prompt can be short:

```text
Use prd-to-stories skill to generate the initial features, stories, roadmap, and story test matrix from the approved baseline.
```

For later PRD changes, use incremental planning language:

```text
Use prd-to-stories in incremental planning mode. Compare the updated PRD against existing features, stories, roadmap, and testing matrix. Preserve stable IDs. Do not rewrite Implemented stories; create new linked stories for changes to completed work.
```

## Purpose

Convert approved baseline documents into executable repository planning artifacts.

This skill answers:

- what the features are
- which stories belong to each feature
- which stories are MVP, later phase, blocked, or draft
- what each story must satisfy to be accepted
- what each story depends on and blocks
- what order stories should be developed in
- what tests each story requires
- what changed since the existing planning artifacts when run incrementally
- whether changed requirements should update an existing story or create a new linked story

Do not write application code. Do not create technical design documents; those belong to `story-design` via `design-agent`.

## Required Inputs

Read as needed:

- `AGENTS.md`
- `docs/prd.md`
- `docs/features/`
- `docs/stories/`
- `docs/story-roadmap.md`
- `docs/designs/`
- `docs/architecture.md`
- `docs/decisions.md`
- `docs/open-questions.md`
- `docs/testing.md`
- `docs/current-state.md`
- `docs/story-change-log.md`
- `docs/run-logs/index.md`
- `docs/handoff/requirement-analysis-handoff.md`

The PRD baseline should be approved before this skill runs. If the baseline is missing, clearly draft-only, or blocked by major open questions, stop and ask for approval or clarification.

For incremental planning mode, read existing feature, story, roadmap, and testing artifacts before proposing changes. If those artifacts do not exist, treat the run as baseline decomposition.

## Create Or Update

Create or update:

- `docs/features/feature-001-<name>.md`
- `docs/features/feature-002-<name>.md`
- additional `docs/features/*.md` files as needed
- `docs/stories/S-001-<short-name>.md`
- `docs/stories/S-002-<short-name>.md`
- additional `docs/stories/*.md` files as needed
- `docs/story-roadmap.md`
- `docs/story-change-log.md`
- `docs/testing.md`
- `docs/current-state.md`
- optionally `docs/open-questions.md` when story decomposition reveals new blockers
- optionally `docs/decisions.md` when decomposition requires proposed decisions

Do not overwrite confirmed baseline intent. If the PRD seems wrong or incomplete, stop or record a proposed baseline update instead of silently changing it.

## Planning Modes

### Baseline Decomposition Mode

Use this mode when dedicated feature and story files do not exist yet, or when the user explicitly asks for first-time decomposition.

In this mode:

- create the initial feature set
- create the initial story set with stable IDs
- create the initial story roadmap
- add or initialize the Story Test Matrix
- record the decomposition in `docs/story-change-log.md` when that file exists or is created

### Incremental Planning Mode

Use this mode when the PRD or related baseline docs changed after feature or story files already exist.

In this mode:

- compare the updated PRD and baseline docs against existing features, stories, roadmap, and testing matrix
- preserve stable feature and story IDs
- classify each change before editing or creating story files
- update only directly affected feature, story, roadmap, testing, and planning changelog sections
- do not renumber existing stories
- do not rewrite the meaning of an `Implemented` story

Classify changes as:

- `New`: a new capability or behavior not represented by an existing story
- `Enhancement`: an expansion of existing behavior
- `Correction`: a requirement clarification or acceptance criteria fix
- `Replacement`: a new behavior that supersedes a planned or implemented story
- `Deprecation`: a behavior that is no longer planned or should be removed

## Story Lifecycle Rules

Apply these rules in incremental planning mode:

- `Draft` or `Needs Review`: update the existing story when the change is still the same work item; add a change history row.
- `Confirmed`: update the existing story only when design and development have not started; move it back to `Needs Review` if acceptance criteria, API behavior, data shape, or test strategy materially changes.
- `In Development`: avoid changing the baseline story except for small clarifications; create a new follow-up story for scope changes.
- `Implemented`: do not rewrite history; create a new linked story with `Modifies`, `Extends`, `Replaces`, or `Supersedes`.
- `Deprecated`: do not reactivate the same story; create a replacement story and link it with `Replaces` or `Supersedes`.
- Stories with approved designs under `docs/designs/`: create a new linked story or mark the design as needing update through the output summary; do not silently make the design stale.

Use `docs/run-logs/index.md` only as a signal that a story may have entered or completed pipeline execution. Pipeline run logs remain owned by `story-pipeline-agent`; do not edit them here.

## Story Relationship Rules

Use relationships to preserve history while letting the backlog evolve:

- `Extends`: the new story adds behavior to a prior story without changing its original acceptance.
- `Modifies`: the new story changes behavior delivered or planned by a prior story.
- `Replaces`: the new story is the preferred future implementation instead of a prior story.
- `Supersedes`: the prior story should no longer be selected for implementation because the new story has taken over its intent.
- `Related`: the stories share context but neither changes the other's requirement.

When changing completed or in-flight work, prefer adding a new story with relationships instead of editing the old story body.

## Feature Design Rules

A feature should group stories that share a user-facing capability, domain workflow, system module, or platform concern.

Each feature file should include:

- feature id and name
- status
- summary
- business value
- users involved
- in scope
- out of scope
- story index
- related architecture notes
- related decisions
- related open questions

Feature files should not contain full story bodies. They should link to story
files under `docs/stories/` and keep only enough story summary information for
feature-level navigation.

Prefer stable IDs such as:

```text
FEAT-001
FEAT-002
S-001
S-002
```

If the repository already uses a different ID style, follow it.

## Story Design Rules

Each story must be small enough to implement, test, and review independently.
Each story must live in its own file under `docs/stories/`.

Use stable file names:

```text
docs/stories/S-001-<short-name>.md
docs/stories/S-002-<short-name>.md
```

If the repository already uses a different ID style, follow it and keep one
story per file.

Each story should include:

- story id and name
- parent feature
- status
- priority
- release or phase
- development order
- change type
- story relationships
- user story
- description
- acceptance criteria
- business rules
- permissions
- data involved
- exceptions and edge cases
- dependencies
- blocks
- required test levels
- related architecture notes
- related decisions
- open questions
- change history

Use statuses consistently:

- `Draft`: plausible but not ready for implementation
- `Needs Review`: requires user/product review
- `Confirmed`: ready for design and development when dependencies allow
- `Blocked`: blocked by open questions, decisions, or dependencies
- `In Development`: currently being implemented
- `Implemented`: completed
- `Superseded`: replaced by a newer story and should not be selected for implementation
- `Deprecated`: no longer planned

## Decomposition Heuristics

Split a story when:

- it has multiple user goals
- it changes unrelated modules
- it needs unrelated test strategies
- it cannot be reviewed as one coherent diff
- it mixes foundation work with user-facing behavior
- acceptance criteria become too broad or vague

Mark a story `Blocked` when:

- an open question affects requirements or implementation
- a dependency is not implemented and not mockable
- an accepted decision conflicts with the proposed story
- required test strategy is unclear

Keep foundation stories explicit when they unlock multiple user-facing stories.

## Roadmap Requirements

`docs/story-roadmap.md` should include:

- dependency principles
- MVP story sequence
- phase 2 or future sequence when applicable
- active backlog
- completed history
- deprecated or superseded stories
- development batches
- dependency table
- blocked stories
- suggested next stories
- technical foundation stories

Roadmap entries should link to the corresponding files under `docs/stories/`.
The "next eligible story" set should include only active stories, such as `Confirmed` or unblocked `Needs Review` items when user review has been delegated. Exclude `Implemented`, `Deprecated`, and `Superseded` stories.

Development order should respect:

- dependencies
- risk reduction
- architecture foundations
- testability
- user value
- ability to create thin vertical slices

## Testing Updates

Update `docs/testing.md` with a Story Test Matrix.

Use test levels such as:

- unit
- integration
- API
- permission
- workflow/state transition
- regression
- contract/schema
- security
- observability

Every Confirmed story should have required test levels. If testability is unclear, mark the story `Needs Review` or `Blocked`.
The Story Test Matrix should reference story IDs and link to story files under
`docs/stories/`.

In incremental planning mode, update the Story Test Matrix only for added, modified, replaced, superseded, or deprecated stories unless the user asks for a full matrix refresh.

## Planning Change Log

Create or update `docs/story-change-log.md` as a planning audit trail. Do not use pipeline run logs for requirement or backlog history.

Each entry should include:

- date
- mode: `Baseline` or `Incremental`
- PRD or baseline sections affected
- features added or updated
- stories added, updated, deprecated, or superseded
- story relationships introduced
- roadmap changes
- testing matrix changes
- decisions or open questions needing review

## Quality Bar

The story set is ready for design and implementation when:

- each Confirmed story has clear acceptance criteria
- dependencies and blockers are visible
- story order is defensible
- MVP scope is distinguishable from later phases
- required test levels are recorded
- stories reference relevant architecture, decisions, and open questions
- story relationships are explicit when later work changes earlier work
- completed story history is preserved
- every story has a dedicated file under `docs/stories/`
- feature files link to story files instead of embedding full story bodies
- no story requires reading the original chat to understand its purpose

## Boundaries

- Do not write application code.
- Do not create migrations.
- Do not create `docs/designs/*.md`; use `design-agent` later.
- Do not treat open questions as confirmed requirements.
- Do not silently change accepted decisions.
- Do not create stories for out-of-scope work.
- Do not renumber existing features or stories.
- Do not rewrite the meaning of an `Implemented` story.
- Do not edit `docs/run-logs/`; those are owned by `story-pipeline-agent`.

## Output

Return:

- planning mode used: Baseline or Incremental
- PRD or baseline changes detected
- feature files created or updated
- story files created, updated, deprecated, or superseded
- new story relationships introduced
- number of stories by status
- MVP sequence summary
- roadmap changes
- testing matrix changes
- blocked stories and reasons
- decisions or open questions requiring review
- suggested first stories or batches
- recommended next command, usually:

```text
Use design-agent to design <STORY-ID>.
```

or:

```text
Use story-pipeline-agent to implement <STORY-ID>.
```
