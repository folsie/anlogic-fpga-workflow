# Learnings

Corrections, insights, and best practices captured while evolving this skill.

**Categories**: correction | insight | knowledge_gap | best_practice

---

## [2026-04-27T13-05-00-000001] - 2026-04-27T13:05:00+08:00

**Author**: codex
**Category**: best_practice

**Message**:
Treat place-route as a closed stage that ends at `*_pr.db`, not as a staging area for bitstream decisions.

**Context**:
TD `6.2.1` official scripts show that `bitgen` is a downstream stage after `opt_route`.
Physical implementation should hand off a verified `pr.db` plus route status and timing evidence, and should not wait for `.bit`, `.bid`, or debugger artifacts.

---
