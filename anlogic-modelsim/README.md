# anlogic-modelsim

## 作用

安路 FPGA ModelSim 仿真分析 skill，负责消费 `anlogic-testbench` 交付，执行仿真，保留 `.wlf`，按需导出 `.vcd`，并给出可交给后续波形提取与信号对比关卡的结论。

## 什么时候用

- 已经有 testbench、stimulus、checker 和通过判定
- 需要生成或修订 `run.do` / `wave.do`
- 需要明确仿真是通过、失败还是阻塞
- 需要保留 `.wlf` 并导出 `.vcd` 给后续 `anlogic-wave-signal-analyzer`

## 常联动的 skill

- `anlogic-testbench`
- `anlogic-code-design`
- `anlogic-wave-signal-analyzer`
- `anlogic-signal-comparison`

## 主要文件

- `SKILL.md`
- `references/simulation-stage-map.md`
- `references/wave-artifact-handoff.md`
