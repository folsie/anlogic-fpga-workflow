# Learnings

Corrections, insights, and best practices captured while evolving this skill.

**Categories**: correction | insight | knowledge_gap | best_practice

---

## [2026-04-27T12-10-00-000001] - 2026-04-27T12:10:00+08:00

**Author**: codex
**Category**: best_practice

**Message**:
Treat synthesis as a closed stage that ends at `*_gate.db`, not as a vague "implementation in progress" bucket.

**Context**:
TD `6.2.1` official scripts show a stable boundary:
`DefaultFlow.tcl` runs `read_design -> opt_rtl -> opt_gate -> opt_place -> opt_route -> bitgen`,
`SynIpFlow.tcl` stops at `opt_gate`, and `MultiSeed.tcl` starts from `opt_place` by importing the parent `*_gate.db`.
This means synthesis should hand off a verified `gate.db` plus stage status, and should not wait for place/route/bitgen artifacts.

---
