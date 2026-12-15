# anlogic-debug

## 作用

`anlogic-debug` 是安路 FPGA 下载后在线调试执行 skill。

它负责：

- 读取已有调试设计交付
- 在下载后配置 ChipWatcher
- 设计触发条件
- 抓取并保存波形
- 分析波形并输出结论

## 边界

- `anlogic-code-design`
  - 负责把 ChipWatcher / VIO 等调试资源设计进代码或工程
- `anlogic-download`
  - 负责下载动作本身
- `anlogic-debug`
  - 负责下载后在线抓波形闭环

## 最短入口

如果需求是“bit 已下载，帮我抓波形、保存波形、分析结论”，直接看：

1. `SKILL.md`
2. `references/debug-tool-usage-map.md`
3. `references/td-board-debug-driver.tcl`
