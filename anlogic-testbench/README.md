# anlogic-testbench

## 作用

安路 FPGA testbench skill，负责消费 `anlogic-code-design` 的设计交付，生成激励、checker 和仿真判定口径。

## 什么时候用

- 已经有 DUT 设计方案，需要生成可验证输入
- 需要把接口、状态机、缓存和 CDC 风险转成具体验证场景
- 需要把结果交给 `anlogic-modelsim` 跑仿真

## 常联动的 skill

- `anlogic-code-design`
- `anlogic-modelsim`
- `anlogic-debug`

## 主要文件

- `SKILL.md`：主说明
- `references/tb-pattern-catalog.md`：常见 testbench 模式
