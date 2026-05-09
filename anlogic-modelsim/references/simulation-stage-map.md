# 仿真阶段与 TD GUI 工具映射

## flow 阶段与仿真类型

- `Read Design` -> Behavioral Simulation
- `Optimize RTL` -> Post RTL Simulation
- `Optimize Gate` -> Post Gate Simulation
- `Optimize Placement` + `Optimize Routing` -> Post Route Simulation

## TD GUI 工具职责

- `Simulation Libraries Compiler`：编译器件库与 IP 仿真库
- `Project Simulation`：按阶段生成 testbench、脚本和网表相关文件

## 当前工作区落地规则

- GUI 工具可以辅助生成，但不替代当前工作区的固定路径 `run.do`
- 最终交付前，仍要用当前仓库的脚本与库映射做一次真实运行验证

## testbench 注意事项

- 顶部补 `timescale`
- 输入先初始化
- GSR 释放后再启时钟
- 使用器件源语时补齐对应 GSR 模型
