# Stage Summary Template

Use this fixed structure for every stage handoff summary. Keep field names stable to improve cache reuse.

```md
# Stage Summary

- current_stage:
- goal:
- confirmed_constraints:
- artifacts:
- decision: release | block
- blocking_reason:
- next_action:

## stage

- Stage code:
- Stage owner skill:
- Pass condition:

## evidence_used

- Fresh summary inputs:
- Direct artifacts:
- Optional cross-stage evidence:

## release_decision

- Decision:
- Why:
- Minimum acceptance evidence:

## next_min_action

- Action:
- Expected output:
- Next skill:
```

Notes:

- Prefer paths and short conclusions over pasted logs.
- Leave `blocking_reason` empty when released.
- If historical layout is used, include the standard-directory mapping inside `confirmed_constraints`.
