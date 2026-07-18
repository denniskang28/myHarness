# Classification Rules

Use this reference with `change-triage`. It is an evidence hierarchy and decision guide,
not a substitute for user approval.

## Evidence Order

Use the strongest applicable source and disclose conflicts:

1. `AGENTS.md` project-wide constraints.
2. Accepted `DEC-*` decisions and explicitly approved PRD requirements.
3. Public API and event contracts.
4. Approved Story acceptance criteria and business rules.
5. Approved design documents for the target Story.
6. Required test specifications and passing regression tests.
7. Current state, roadmap, run logs, implementation, and git history.
8. A developer's expectation, observation, or recollection.

An implementation or historical test cannot silently override an accepted decision. A test
can establish a regression only when its expected behavior is itself traceable to approved
scope.

## Nature Decision Table

| Condition | Nature | Baseline path |
| --- | --- | --- |
| Verified behavior violates unambiguous approved expectation. | Defect | Preserve baseline; repair and add regression evidence. |
| Approved sources disagree, or approved wording is wrong/insufficient. | Correction | Discuss through `update-prd`; do not select a repair target first. |
| Approved behavior is correct, but requested scope expands an existing capability. | Enhancement | Story or Feature; use `update-prd` if the expansion changes baseline semantics. |
| Desired outcome is absent from approved scope. | New | Feature or Story; update the baseline before planning if material. |
| Observable behavior and commitments remain unchanged. | Refactor | Direct patch or technical Story; keep regression scope. |
| Reproduction or authoritative expectation is absent. | Investigation | Collect evidence; do not treat as a confirmed defect or requirement. |

## Examples

| Report | Classification | Reason |
| --- | --- | --- |
| A tenant admin can read another member's conversation, contrary to the PRD. | Defect, high risk | Implementation conflicts with an approved isolation rule. |
| Product now wants tenant admins to read all conversations. | Correction or Enhancement, high risk | This changes approved authorization semantics and needs baseline approval. |
| A page shows an empty state differently from a mockup, but no approved behavior exists. | Investigation | A personal expectation alone does not establish a defect. |
| The existing action POST returns 503 where its approved contract requires 409. | Defect | An API contract is violated. |
| Add a date-range trace filter that did not exist in the approved scope. | New or Enhancement | It adds a user-visible capability; choose Story or Feature by independent outcomes. |
| Rename an internal class while preserving all contracts and checks. | Refactor | No product behavior changes. |

## Delivery Heuristics

Use a direct patch when one verified behavior has an existing owner and focused regression
boundary. Use a Story when the work needs a distinct acceptance statement, design decision,
or cross-module verification. Use a Feature when it groups multiple independently valuable
Stories, not merely because the implementation is large.

For an Implemented Story, preserve its historical body. A later behavior change must be a
new Story linked using `Extends`, `Modifies`, `Replaces`, or `Supersedes`.
