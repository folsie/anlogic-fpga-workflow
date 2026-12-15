# Wave Artifact Handoff

This reference defines the simulation artifact contract for the downstream waveform stages.

## Required Preserved Files

- `run.do`
- `wave.do`
- `work/`
- `transcript`
- `vsim.wlf` or renamed `<case>.wlf`

## Optional But Preferred Derived File

- `.vcd` exported from the preserved `.wlf`

Use:

```powershell
wlf2vcd -o .\wave.vcd .\vsim.wlf
```

## Required Report Fields

Every ModelSim conclusion should state:

- pass / fail / block
- whether the waveform files are freshly generated
- whether `.wlf` is preserved
- whether `.vcd` export succeeded
- saved artifact paths
- whether the flow may proceed to `anlogic-project-creation`
- whether an optional waveform-analysis step is requested by the project
