---
name: test-and-regression
description: Add, update, and run automated verification for one confirmed Story or tightly related Story batch in the current repository using its saved design and implementation diff. Use only when invoked by test-agent, or when the user explicitly requests Story-level testing or regression verification; do not use for generic test questions.
---

# Test and Regression Skill

Use this skill to add, update, and run automated tests for a Story or tightly related Story batch.

## Required Inputs

- Target Story ID or batch.
- Target story file under `docs/stories/`.
- Saved design document path under `docs/designs/`.
- Current implementation diff.

## Workflow

1. Read the target story file under `docs/stories/`, including acceptance criteria.
2. Read `docs/testing.md`.
3. Read the saved design document.
4. Inspect the current diff and affected code.
5. Add or update tests for the required levels.
6. Keep regression tests in the repository.
7. Run relevant tests.
8. Count automated test cases added, updated, or removed.
9. Classify build and test failures.
10. Return actionable feedback to `dev-agent`.

## Test Metrics

Report metrics in Markdown so `story-pipeline-agent` can update the pipeline
run log:

- test files added
- test files modified
- automated test cases added
- automated test cases updated
- automated test cases removed
- test coverage levels covered
- build status
- test status
- failure type

Counting rules:

- One JUnit test method, pytest test function, Jest `it`/`test`, or equivalent executable test body counts as one automated test case.
- A parameterized test counts as one test case unless the implementation explicitly defines independent business scenarios that should be tracked separately.
- Updated test cases are existing executable test bodies whose scenario, assertions, fixtures, or coverage purpose changed.
- Removed test cases are deleted, disabled, or skipped executable test bodies.
- Manual verification notes do not count as automated test cases.

## Test Report Template

```md
# Test Report

## Story / Batch

...

## Design Document

...

## Tests Added or Updated

...

## Test Automation Metrics

| Metric | Count |
|---|---:|
| Test files added | 0 |
| Test files modified | 0 |
| Automated test cases added | 0 |
| Automated test cases updated | 0 |
| Automated test cases removed | 0 |

## Test Coverage Levels

| Level | Cases Added | Cases Updated | Files |
|---|---:|---:|---|

## Commands Run

...

## Build Status

passed / failed / not_run

## Test Status

passed / failed / not_run

## Result

Passed / Failed

## Failed Tests

...

## Failure Classification

implementation bug / test bug / environment issue / unclear requirement / design conflict / architecture conflict / missing dependency

## Feedback for Dev Agent

...

## Regression Coverage

...
```
