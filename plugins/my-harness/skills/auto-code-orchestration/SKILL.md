---
name: auto-code-orchestration
description: Coordinate eligible Story delivery through the existing story-pipeline-agent using a reconstructable local state ledger. Use only when the user explicitly asks auto-code-agent to select or continue Story delivery.
---

# Auto-Code Orchestration

Use this skill only as the outer coordinator for an explicit `auto-code-agent` request.
It is optional infrastructure: existing agents and skills must continue to work unchanged
when this skill is absent or unused.

## Boundary

This skill may select one eligible Story, invoke `story-pipeline-agent`, observe the
resulting Git/PR/CI facts, and optionally perform a controlled merge. It never implements,
designs, tests, reviews, or rewrites a Story itself.

Do not modify:

- existing agent configuration or skills;
- Story, roadmap, current-state, design, or pipeline run-log documents;
- the normal input or output contract of `story-pipeline-agent`.

`story-pipeline-agent` remains the owner of Story documentation reconciliation, branch
creation, implementation delegation, testing, review, and PR creation. This coordinator
uses its ordinary Story invocation and treats its output as evidence.

## State And Evidence

Resolve the runtime root: `.codex` in Codex and `.cursor` in Cursor. Read
`<runtime-root>/auto-code/README.md` and validate the local runtime state against
`<runtime-root>/auto-code/state.schema.yaml` before dispatching work. Runtime state is an
ignored, reconstructable cache. It is never authoritative over Git, PR/CI, approved docs, or
the pipeline run log.

Each material runtime record must include the Story id, observed `main` SHA, branch/PR when
present, pipeline run-log path when present, timestamps, and a reason for its current state.
Use only these lifecycle states:

```text
reconciling
queued
pipeline_running
pipeline_passed_docs_reconciled
awaiting_pr_ci
awaiting_merge
needs_rebase_and_reverify
merged_verified
completed_on_main
paused
blocked
failed
reconciliation_required
```

`pipeline_passed_docs_reconciled` does not satisfy a dependency. Only
`completed_on_main` does. A Story whose branch contains `Implemented` documentation but
whose PR is not merged remains `awaiting_merge`.

## Startup Reconciliation

Every invocation begins with a fast reconciliation.

1. Require a clean worktree and record the current `main` SHA.
2. Read the runtime ledger, if present. If absent or unreadable, begin bootstrap
   reconciliation rather than assuming all Stories are new.
3. Reconcile any nonterminal record against its branch, PR, CI, pipeline run log, and the
   current `main` ancestry.
4. When a recorded merge SHA is reachable from `main`, verify that the associated Story,
   roadmap, current-state, and run-log evidence are present in that merge. Then mark it
   `completed_on_main`.
5. When a branch was verified against an older `main` SHA, mark it
   `needs_rebase_and_reverify`; never merge it from stale evidence.
6. When evidence conflicts or cannot be discovered, write a concise local reconciliation
   report under `<runtime-root>/auto-code/reconciliation/`, mark the record
   `reconciliation_required`, and stop.

For first use or state loss, derive historical status from `docs/story-roadmap.md`, dedicated
Story and design files, `docs/run-logs/`, Git history, and PR/CI evidence where available.
Classify every reconstructed record as verified, reconciliation-required, or unknown. Do not
invent a missing run, PR, approval, or merge.

## Eligibility

After reconciliation, choose at most one Story. It is eligible only when all conditions hold:

- the dedicated Story and roadmap do not mark it Implemented, Blocked, or superseded;
- every named Story dependency is `completed_on_main` or is independently verified on the
  current `main`;
- each named decision gate is accepted and no blocking open question remains;
- a saved design is Approved, or the normal pipeline design gate can produce one without a
  blocked question;
- no active, awaiting-merge, failed, paused, or reconciliation-required Story exists;
- the worktree is clean and no concurrent coordinator activity can be identified.

Use roadmap ordering only as a tie-breaker among otherwise eligible Stories. Never infer
eligibility from an `Implemented` label on an unmerged feature branch.

## Dispatch And Observe

1. Write `pipeline_running` with the observed `main` SHA and acquire the local coordinator
   lock under `<runtime-root>/auto-code/locks/`.
2. Invoke `story-pipeline-agent` using its normal single-Story request.
3. Wait for its terminal handoff. Do not replace missing delegated roles or simulate its
   workflow.
4. On failure, blocked design, failed tests, missing handoff, or an unresolved review finding,
   record the actual evidence and stop. Do not select another Story.
5. On a successful PR handoff, verify its branch SHA, pipeline run log, completion-state
   documentation, PR target, review result, and CI result. Record `awaiting_pr_ci` or
   `awaiting_merge` as appropriate.

## Controlled Merge

The default mode ends at a verified PR handoff. Merge is allowed only when the user has
explicitly enabled controlled auto-merge for this run.

Before merging, require all of the following:

- the PR targets `main` and is open/mergeable;
- required CI and the pipeline review are passed;
- the PR branch is verified against the current `main` SHA, with no later main commit;
- the worktree is clean and no competing active coordinator or unresolved manual delivery is
  detected;
- the PR contains the pipeline's completion-state documentation reconciliation;
- merge policy and repository permissions permit the chosen merge action.

After a merge, verify the merge SHA is reachable from `main`, recheck the documentation
evidence on `main`, mark the Story `completed_on_main`, release the lock, and begin a new
startup reconciliation before considering the next Story.

Never bypass protected branches, required checks, reviews, merge conflicts, or repository
permissions. On any failure, record the evidence, release the lock, and stop.

## Manual Coexistence

Manual use of `story-pipeline-agent` remains valid. It has no obligation to create or update
the runtime ledger. Before automatic dispatch, detect visible manual work such as a dirty
worktree, an open matching Story branch/PR, or recent pipeline evidence. If activity cannot
be safely classified, stop and require reconciliation or an explicit human decision.

The local lock coordinates auto-code instances in one workspace only. It is not a
cross-machine distributed lock. Do not run multiple autonomous coordinators against the same
repository until a separately approved shared coordination mechanism exists.

## Reporting

For each invocation, report the observed `main` SHA, selected or active Story, ledger state,
evidence paths, PR/CI status, merge status, and the reason for stopping or continuing. Do not
claim that a Story is complete until it is verified on `main`.
