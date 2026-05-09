# Learnings

## 2026-04-27

- `anlogic-code-design` must stay focused on RTL/code architecture and must not absorb orchestration or TD project-creation duties.
- Simpler primitive pin usage and normalized interfaces reduce downstream testbench ambiguity and rework.

## 2026-04-28

- This workspace wants stricter RTL delivery rules than generic Verilog style guides: all registers default to zero initialization, project `.v` files stay under `src/`, and unsynthesizable helper constructs must stay out of engineering RTL.
- Making initialization, file layout, and `always` granularity explicit in the skill reduces repeated clarification between code design and testbench stages.
