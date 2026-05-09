# anlogic-place-route

## 作用

安路 FPGA 物理实现阶段 skill，负责把综合交付的 `gate.db` 推进到 place/route 交付物 `pr.db`，并判断 `opt_place`、`opt_route` 是否真正闭环。

## 什么时候用

- 需要执行或排查 TD 的 `opt_place`、`opt_route`
- 需要确认 `pr.db`、route 时序摘要、异常路径和状态文件是否有效
- 需要判断问题属于入口数据库、place、route、hold 修复、时钟资源还是拥塞/DRC

## 常联动的 skill

- `anlogic-synthesis`
- `anlogic-timing-constraints`
- `anlogic-create-bitstream`
- `anlogic-download`
- `anlogic-learnings`

## 主要文件

- `SKILL.md`：主说明与执行边界
- `references/td-place-route-flow.md`：物理实现命令、交付物与上下游关系
- `references/td-place-route-warning-playbook.md`：高频 `PHY-*` 告警分流
- `references/chip-viewer-eco-flow.md`：Chip Viewer / ECO 复查路径
