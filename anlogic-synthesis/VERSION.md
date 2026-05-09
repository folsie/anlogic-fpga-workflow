# Version History

## Current Version: 1.2.0

Last Updated: 2026-04-27T12:10:00+08:00

---

## Version Log

### [1.2.0] - 2026-04-27T12:10:00+08:00

**Type**: Minor Release
**From**: 1.1.0

**Changes**:
- Tightened the synthesis-stage boundary to stop at `read_design`, `opt_rtl`, and `opt_gate`.
- Added explicit upstream inputs, downstream handoff rules, and stop-wait conditions based on TD `6.2.1` official flow scripts.
- Reworked references to separate valid synthesis actions from place/route/bitgen follow-up work.

**Author**: codex

---

### [1.1.0] - 2026-04-27T11:49:00+08:00

**Type**: Minor Release
**From**: 1.0.0

**Changes**:
- Rewrote the main skill instructions into a cleaner execution-oriented structure.
- Clarified stage-level outputs, markers, and core failure classification.
- Refreshed README and metadata versioning.

**Author**: codex

---

### [1.0.0] - 2026-04-23T23:54:00+08:00

**Type**: Initial Release

**Changes**:
- Initial synthesis skill implementation.
- Added synthesis flow and warning reference documents.

**Author**: anlogic-workspace

---

## Version Guidelines

- Use a minor version bump when the skill gains new guardrails, workflow coverage, or delivery rules without breaking invocation.
- Use a patch version bump for small wording fixes or narrow corrections.
- Use a major version bump only when the skill contract or trigger behavior changes incompatibly.
