# anlogic-create-bitstream

## 作用

安路 FPGA bitstream 生成阶段 skill，负责把已放行的 `pr.db` 推进到 `.bit`、`.bid`、`.bitgen_param.f` 及 debugger/probe 收尾产物。

## 什么时候用

- 需要执行或排查 TD 的 `bitgen`、`setup_debugger`、`export_bitgen_param`
- 需要确认 `.bit`、`.bid`、`.bitgen_param.f` 是否为本轮有效交付
- 需要判断问题属于 bitgen 参数、前置 `pr.db`、probe/debugger 还是文件/权限

## 常联动的 skill

- `anlogic-place-route`
- `anlogic-download`
- `anlogic-debug`
- `anlogic-learnings`

## 主要文件

- `SKILL.md`：主说明与执行边界
- `references/td-bitstream-flow.md`：bitgen 命令、交付物与上下游关系
- `references/td-bitstream-warning-playbook.md`：高频 `BIT-*` 告警分流
