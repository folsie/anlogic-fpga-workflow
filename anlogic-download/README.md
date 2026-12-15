# anlogic-download

## 作用

安路 FPGA 下载阶段 skill，只负责 BitWriter、ChipLinker、SVF、AJE、SRAM/Flash 下载、下载器连接与下载作业管理。

## 什么时候用

- 需要执行或排查 BitWriter / ChipLinker 下载动作
- 需要区分 SRAM、Flash、SVF、AJE 等下载模式
- 需要处理下载器连接、作业提交/查询/终止、Flash/verify/done 相关问题

## 常联动的 skill

- `anlogic-create-bitstream`
- `anlogic-debug`

## 主要文件

- `SKILL.md`：主说明与执行边界
- `references/download-tool-flow.md`：下载工具、作业控制与模式分层
- `references/svf-aje-cheatsheet.md`：SVF / AJE 速查
