# Partial UI Reference Note Template

Use this template for scoped reference notes. Keep it short and tied to the region,
component, state, or interaction the user named.

```md
# Partial UI Reference: <Region / Component / Flow>

## Source

- Prototype:
- Region / Component / Flow:
- Supporting files inspected:
- Scope:

## Intended Use

- Target page / product area:
- Target story/design/files, if known:
- Use type: visual reference / interaction reference / both

## Governing Requirements

| Source | Requirement | Confidence |
| --- | --- | --- |

## Adopted From Reference

| Ref | Adopted Point | Use |
| --- | --- | --- |

## Not Adopted

| Ref | Prototype Element | Reason |
| --- | --- | --- |

## Boundary Checks

| Area | Result | Notes |
| --- | --- | --- |
| Frontend/backend API boundary |  |  |
| Auth/tenant/principal |  |  |
| Actions/response blocks |  |  |
| Notifications |  |  |
| Admin/trace |  |  |
| Task/conversation state |  |  |
| PII/egress/secrets |  |  |

## Implementation Notes

- Do not import prototype JavaScript.
- Treat backend state as authoritative.
- Use existing backend APIs unless a baseline update approves a new contract.
- Preserve keyboard, screen-reader, and responsive behavior.

## Open Questions

| Ref | Question | Impact |
| --- | --- | --- |

## Escalation Decision

- Stays partial reference:
- Full UI intake needed:
- Change triage needed:
- update-prd needed:
- Story/design update needed:
- Direct implementation eligible:
```
