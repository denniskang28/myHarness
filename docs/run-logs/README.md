# Pipeline Run Log Contract

`story-pipeline-agent` owns pipeline run logs. Create one Markdown file for
each coordinated Story or batch run at:

```text
docs/run-logs/<run-id>.md
```

Update `docs/run-logs/index.md` for every run.

## Required Metadata

- Run ID, Story or batch, branch, and timestamps.
- Agent invocation count and first/last timestamps for design, development,
  testing, and review.
- Skill used by each invoked agent.
- Development/test round number, retry reason, and return target.
- Build status, test status, failure type, command summaries, and results.
- Test automation metrics reported by `test-agent`.

## Suggested Run Template

```md
# Pipeline Run: <run-id>

## Metadata

- Story / Batch:
- Branch:
- Started:
- Finished:

## Agent Invocations

| Agent | Skill | Invocations | First Start | Last End |
| --- | --- | ---: | --- | --- |

## Rounds

| Round | Dev Result | Test Result | Failure Type | Return Target |
| --- | --- | --- | --- | --- |

## Verification

| Command | Result |
| --- | --- |

## Test Automation Metrics

| Metric | Count |
| --- | ---: |

## PR Handoff

- Commit:
- Pull Request:
- Review Result:
```
