# anlogic-synthesis

## 作用

安路 FPGA 综合阶段 skill，负责把 TD 工程从 RTL 推进到 `gate.db`，并判断 `read_design`、`opt_rtl`、`opt_gate` 三个阶段是否真正闭环。

## 什么时候用

- 需要执行或排查 TD 综合流程
- 需要确认 `gate.db`、面积报告和 gate 时序摘要是否有效
- 需要判断问题属于工程入口、顶层/源列表、约束，还是 primitive/IP 映射

## 常联动的 skill

- `anlogic-design`
- `anlogic-modelsim`
- `anlogic-place-route`
- `anlogic-debug`
- `anlogic-learnings`

## 主要文件

- `SKILL.md`：主说明与执行约束
- `references/td-synthesis-flow.md`：综合阶段命令、产物和 marker 判断
- `references/td-synthesis-warning-playbook.md`：高频 `SYN-*` / PLL / 时钟结构告警排查
