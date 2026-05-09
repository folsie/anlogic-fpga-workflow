# Version History

## Current Version: 1.2.0

Last Updated: 2026-04-27T21:10:00+08:00

---

## Version Log

### [1.2.0] - 2026-04-27T21:10:00+08:00

**Type**: Minor Release
**From**: 1.1.0

**Changes**:
- Renamed the public skill identity from the previous bitstream label to `anlogic-create-bitstream`.
- Replaced downstream routing references from the previous download-stage label to `anlogic-download`.
- Kept the bitgen-stage boundary unchanged while removing old-chain naming residue.

**Author**: codex

---

### [1.1.0] - 2026-04-27T13:05:00+08:00

**Type**: Minor Release
**From**: 1.0.0

**Changes**:
- Tightened the bitstream-stage boundary to stop at `.bit`, `.bitgen_param.f`, and debugger/probe handoff artifacts.
- Added explicit upstream inputs, downstream handoff rules, and stop-wait conditions based on TD `6.2.1` official flow scripts.
- Reworked references to separate valid bitgen actions from route and download follow-up work.

**Author**: codex

---

### [1.0.0] - 2026-04-27T12:49:00+08:00

**Type**: Initial Release

**Changes**:
- Initial bitstream creation skill implementation.
- Added bitstream flow and warning reference documents.

**Author**: anlogic-workspace

---
