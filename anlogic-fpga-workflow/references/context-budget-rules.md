# Context Budget Rules

Use these rules before opening large files or forwarding context to another skill.

## Default

- Read the current stage summary first.
- Read only the directly relevant artifact paths second.
- Use knowledge indexes before reopening historical projects or long notes.

## Allowed Escalation

Escalate beyond the current summary only when one of these is true:

- the blocker depends on a prior-stage decision
- the summary is missing a required fixed field
- the artifact freshness is unclear
- the current issue is known to require board, family, or IP reuse knowledge

## Avoid

- full directory trees
- full transcripts
- repeated copies of the same routing rules
- reopening more than one or two long knowledge notes without index evidence

## Preferred Payload Order

1. current summary fields
2. one-line blocker
3. minimal artifact paths
4. one or two targeted knowledge-note paths
