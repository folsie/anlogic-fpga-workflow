# Learnings

Corrections, insights, and best practices captured while evolving this skill.

**Categories**: correction | insight | knowledge_gap | best_practice

---

## [2026-04-27T13-05-00-000003] - 2026-04-27T13:05:00+08:00

**Author**: codex
**Category**: best_practice

**Message**:
Treat bitstream as a closed stage that ends at `.bit`, `.bitgen_param.f`, and matching debugger/probe artifacts, not as a proxy for download success.

**Context**:
TD `6.2.1` official scripts place `bitgen`, `setup_debugger`, and `export_bitgen_param` after route closure.
Bitstream should hand off verified file artifacts and should not wait for Flash/SRAM programming, SVF/AJE generation, or board bring-up results.

---
