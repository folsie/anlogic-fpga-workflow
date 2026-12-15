---
name: anlogic-project-creation
description: Use when Anlogic FPGA verification is complete and Codex needs to create the TD project from validated RTL, constraints, IP, wrappers, and a clean `anlogic-modelsim` release conclusion.
---

# Anlogic FPGA TD Project Creation Skill

Use this skill only after the verification chain has released the design.

## Role

Turn validated design inputs into a synthesis-ready TD project without re-opening resolved verification decisions.

## Inputs

- the latest `doc/stage-S3-summary.md` and simulation release conclusion
- device, package, speed, constraints, IP, wrappers, and validated RTL inputs

## Boundaries

- do not redesign RTL architecture
- do not replace requirement analysis
- do not replace testbench or simulation release
- do not use project creation as a workaround for failed verification

## Outputs

- synthesis-ready TD project input
- standard-directory mapping note when needed
- `doc/stage-S4-summary.md`

## Not Doing

- not reopening unrelated layouts before checking the stage summary

## Upstream Inputs

Prefer inputs from:
- `anlogic-needs-analysis`: device, resources, interfaces, clocks, and primitive guidance
- `anlogic-code-design`: RTL structure and wrapper choices
- `anlogic-modelsim`: simulation conclusion and preserved waveform artifacts

If the ModelSim gate has not passed, do not enter this stage. Optional reference-model or signal-comparison evidence may be included when the project uses it.

## Responsibilities

- Create or copy the TD project
- Select device / package / speed
- Organize `.al` / `.prj`
- Import RTL, constraints, IP, wrappers, and include paths
- Prepare the project inputs for synthesis and later implementation
- Keep the standard root structure such as `doc/src/tb/msim/prj/bit/constrain`
- Preserve the released `anlogic-code-design` interface contract; do not silently reshape top-level external LVDS ports during project materialization

## Not Responsible For

- Do not redesign RTL architecture
- Do not replace requirement analysis
- Do not replace testbench or simulation release
- Do not use project creation as a workaround for failed verification

## Default Flow

1. Confirm `anlogic-modelsim` has passed.
2. Lock device, package, and speed grade.
3. Establish the project directory structure.
4. Clean only unrelated stale implementation leftovers that would pollute the current project audit.
5. Organize sources, constraints, IP, and wrappers.
6. Prepare the handoff to `anlogic-synthesis`.

## Gate Rules

- If requirement inputs are incomplete: go back to `anlogic-needs-analysis`
- If RTL or interfaces are still changing: go back to `anlogic-code-design`
- If TD project import, constraint hookup, or legacy project reuse would require re-adding top-level LVDS `N` ports or keeping `generate` / `genvar` / `endgenerate` in self-written engineering RTL under `src/`, go back to `anlogic-code-design`
- If simulation artifacts are not clean: go back to `anlogic-modelsim`
- Only a clean simulation pass may release to this stage; optional comparison gates remain project-specific

## Strong Rules

- Use `constrain/` as the main constraints directory for new projects.
- Do not delete ModelSim artifacts such as `work/`, `transcript`, or `.wlf`; those remain owned by the simulation and waveform-analysis stages.
- Only clean unrelated stale implementation leftovers after confirming they are not part of the current verification evidence.
- Do not add top-level external LVDS `N` ports just to "complete" differential pairs during TD project creation; if the device, IP, or constraints need differential pairing, handle it in constraints, IP configuration, or internal wrapper / primitive connections instead of changing the released top-level code interface.
- Do not treat project creation as a place to accept self-written engineering RTL under `src/` that still contains `generate` / `genvar` / `endgenerate`; that remains a code-design gate, not a packaging exception.

## Output Requirements

- valid TD project
- selected device / package / speed result
- source / constraint / IP / wrapper import result
- minimum synthesis-ready project input
- clear statement that the stage entered only after a clean `anlogic-modelsim` pass
- explicit statement that imported project inputs still match the released `anlogic-code-design` interface contract, especially LVDS top-level `P`-only port exposure and generate-free self-written engineering RTL under `src/`
- fixed summary fields:
  - `current_stage`
  - `goal`
  - `confirmed_constraints`
  - `artifacts`
  - `decision`
  - `blocking_reason`
  - `next_action`

## Hard-IP Compatibility

- Before importing memory hard-IP assets, lock these identities explicitly:
  - device and package
  - memory generation
  - whether IO is owned by the hard-IP top-level connection or normal project constraints
- If a legacy packaged IP fails inside encrypted or packaged vendor sources during project creation or first synthesis, prefer this order:
  1. regenerate the same hard IP with the matching TD version for the same target device/package
  2. only if regeneration is not available or still blocked, evaluate a same-device validated replacement asset
- Treat imported packaged IP as a documented fallback, not the default path.
- If a nonstandard TD layout is preserved, add an explicit mapping note so later stages know where evidence and ownership live.
