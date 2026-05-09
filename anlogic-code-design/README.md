# anlogic-code-design

## 作用

安路 FPGA 代码设计 skill，负责把已分析清楚的需求落成一致风格、可综合、可验证、可交给 `anlogic-testbench` 的 RTL 设计交付。

## 什么时候用

- 需要做 RTL 架构设计、模块拆分和接口规范
- 需要统一寄存器初始化、`always` 粒度、文件布局和命名规则
- 需要决定 primitive、wrapper、TD IP 还是普通 RTL 的使用边界
- 需要保持代码风格一致、引脚连接简单，并具备扩展性与可移植性
- 需要形成交给 `anlogic-testbench` 的设计输入

## 这次收紧后的硬规则

- 所有寄存器默认初始化为 `0`
- 默认采用“一寄存器一 `always`”的控制粒度
- 工程 RTL 不允许混入不可综合结构
- 所有工程 `.v` 文件统一放在 `src/`
- 不同模块的文件命名必须可区分、可搜索、可维护

## 常联动的 skill

- `anlogic-needs-analysis`
- `anlogic-testbench`
- `anlogic-modelsim`
- `anlogic-project-creation`
- `anlogic-ip-tooling`

## 主要文件

- `SKILL.md`：主说明与硬门禁
- `references/rtl-style-guide.md`：20 条 RTL 书写规范与示例
- `references/primitive-interface-guidelines.md`：primitive、接口和文件组织约定
- `references/rtl-init-defaults.md`：寄存器默认初始化与复位口径
- `references/handoff-to-testbench-template.md`：交给 `anlogic-testbench` 的标准输出模板
