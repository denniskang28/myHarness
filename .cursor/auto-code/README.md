# Auto-Code Runtime Ledger

`auto-code-agent` is an optional outer coordinator for the existing Story pipeline. This
directory keeps only its local coordination contract and reconstructable runtime evidence.
It does not replace the approved product baseline, Story documents, designs, Git history,
PR/CI facts, or pipeline run logs.

## Versioned Files

- `README.md` defines ownership and recovery behavior.
- `state.schema.yaml` defines the allowed runtime ledger shape and lifecycle states.

## Ignored Runtime Files

- `runtime-state.yaml` is the current local coordination cache.
- `locks/` contains one-workspace coordinator locks.
- `reconciliation/` contains regenerable local discrepancy reports.

The ignored files may be deleted or lost. On the next invocation, `auto-code-agent` must
reconcile Git, PR/CI, Story/design documents, roadmap/current-state, and pipeline run logs
before it selects work. It must stop on conflicting or insufficient evidence.

## Ownership

Only `auto-code-agent` writes the ignored runtime files. Existing agents and skills neither
read nor update them. `story-pipeline-agent` continues to own its existing run logs and
completion-state documentation reconciliation.

## Completion Rule

`completed_on_main` is the only state that satisfies a Story dependency. A passed pipeline,
approved review, green CI, or a feature-branch `Implemented` label is not sufficient until
the verified merge is reachable from `main`.

## Concurrency

The local lock protects only one auto-code process in one checkout. It cannot coordinate a
second machine or an independently run manual pipeline. The coordinator must conservatively
stop when it finds visible concurrent or ambiguous activity.
