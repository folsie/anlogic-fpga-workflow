---
name: anlogic-needs-analysis
description: Use when Anlogic FPGA work still needs requirement decomposition, device and resource judgment, interface analysis, module partitioning, timing/data-flow planning, or upstream design direction before RTL design begins.
---

# Anlogic FPGA Needs Analysis Skill

Use this skill as the default entrypoint for new-design requirement analysis.

## Role

Turn user requirements into engineering-input conclusions and decide whether the flow may leave the requirement stage.

## Inputs

- user goal and acceptance target
- board or system context
- device and package candidates
- interface, throughput, latency, and timing expectations
- the latest stage summary when this task is part of a larger flow

## Boundaries

- do not jump directly into RTL when requirement decomposition is still incomplete
- do not treat example projects as proof that board, device, or DDR identity has been locked
- do not replace later design, testbench, or project-creation work

## Outputs

- engineering-input conclusions
- routing guidance for the next stage
- a compact stage summary at `doc/stage-S0-summary.md`

## Not Doing

- not writing long free-form restatements when a compact summary is enough
- not routing around missing requirement evidence

## Responsibilities

- Decompose the requirement into engineering-input conclusions
- Judge device, package, speed, resource, and interface fit
- Define module partitioning, data flow, and control flow
- State clocks, resets, buffering, and throughput assumptions
- Recommend primitives, hard IP, wrappers, and TD IP priorities
- Decide whether the requirement is ready for RTL design and whether an optional reference model would reduce risk

## Downstream Skills

- `anlogic-code-design`
- `anlogic-project-creation`
- optional reference-model or timing-constraint skills when they are installed

## Default Flow

1. Clarify the functional target and system context.
2. Judge device, package, and major resource fit.
3. Judge interface capabilities and bottlenecks.
4. Form module partitioning, top-level architecture, and data flow.
5. Produce primitive/IP/wrapper guidance.
6. Decide whether the requirement has reached signal-and-timing granularity.
7. If yes, hand off to `anlogic-code-design`; optionally create a reference model first when the project needs one.
8. If not, keep the task in this stage until the decomposition is complete.

## Optional Reference Model

When signal timing or numerical behavior needs an independent baseline, create and save a reference model before RTL. The base public workflow does not require a separate reference-model skill.

## Output Requirements

At minimum, output:
- recommended device or candidate devices
- key interface judgment
- rough internal resource budget
- module partitioning
- top-level architecture
- major data flow and control flow
- primitive / hard IP / wrapper / TD IP guidance for `anlogic-code-design`
- project-input guidance for `anlogic-project-creation`
- stage-routing guidance stating whether an optional reference model is recommended
- fixed summary fields:
  - `current_stage`
  - `goal`
  - `confirmed_constraints`
  - `artifacts`
  - `decision`
  - `blocking_reason`
  - `next_action`

## Routing Rules

- Requirement or board context is still unclear: stay in this skill
- Requirement is decomposed to signal timing and sequence level: hand off to `anlogic-code-design`
- A reference model is required by the project: create it before RTL and record it in the stage summary
- Requirement is still incomplete: stay in this skill

## Hard-IP Input Lock

- For hard-IP memory projects, needs analysis must explicitly lock:
  - exact device and package
  - memory generation and interface requirements
  - whether the subsystem is hard-IP based
- State whether pins are defined by the hard-IP hookup or by normal project constraints.
- Put these decisions in the needs-analysis conclusion instead of inferring them from an example project.
