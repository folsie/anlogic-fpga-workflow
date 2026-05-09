# anlogic-project-creation

## 作用

安路 FPGA TD 工程创建 skill，负责在仿真通过后创建 TD 工程并整理实现输入。

## 什么时候用

- 已经完成需求分析、代码设计和仿真放行
- 需要创建 TD 工程、选器件、加文件、加约束、纳入 IP / wrapper
- 需要把设计输入准备给综合阶段

## 常联动的 skill

- `anlogic-needs-analysis`
- `anlogic-code-design`
- `anlogic-modelsim`
- `anlogic-ip-tooling`
- `anlogic-synthesis`

## 主要文件

- `SKILL.md`：主说明
- `references/td-project-command-map.md`：工程建立层与实现层命令边界
- `references/primitive-selection-checklist.md`：primitive / wrapper 选择检查单
