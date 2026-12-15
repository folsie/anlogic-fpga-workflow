# TD 物理实现阶段命令、边界与交付

## 目录

- [适用范围](#适用范围)
- [官方脚本来源](#官方脚本来源)
- [物理实现的精确定义](#物理实现的精确定义)
- [上游输入](#上游输入)
- [阶段顺序与命令](#阶段顺序与命令)
- [阶段交付物](#阶段交付物)
- [上下游关系](#上下游关系)
- [等待与停线规则](#等待与停线规则)
- [无效动作清单](#无效动作清单)

## 适用范围

本文件只解释 TD 物理实现阶段，即：

- `opt_place`
- `opt_route`

不覆盖：

- `read_design`
- `opt_rtl`
- `opt_gate`
- `bitgen`
- 下载与板级调试

## 官方脚本来源

以下结论依据 `<TD_ROOT>\scripts`：

- `DefaultFlow.tcl`
- `PRFlow.tcl`
- `MultiSeed.tcl`

## 物理实现的精确定义

在 TD 官方脚本里，“place-route 完成”不是泛化表述，而是以下事实同时成立：

1. `opt_place`、`opt_route` 已按顺序执行
2. 当前阶段 `.end.f` 已生成，且没有更高优先级的 `.error.f`
3. `route_flow.status` 已写出并支持当前结论
4. `*_pr.db` 已导出，且是本轮有效产物

只要缺少其中任意一项，就不能把结果交给 bitgen。

## 上游输入

物理实现阶段依赖的最小输入包括：

- 工程入口：`${prj_name}.prj` 或当前 `phy_1` run
- 器件导入：`import_device $device_name -package $package_name [-speed $speed]`
- 上游数据库：`*_gate.db`
- 必要时物理阶段 ADC / debugger / wildcard 参数
- PR 场景下的 `rmList`、`static_pr.db`

## 阶段顺序与命令

### `DefaultFlow.tcl`

place-route 相关命令：

### `prepare`

```tcl
import_device $device_name -package $package_name [-speed $speed]
open_project {${prj_name}.prj}
open_project {${prj_name}.prj} -noanalyze
import_db $parent/${prj_name}_gate.db
```

含义：

- `import_db` 把综合交付送入物理实现
- `-noanalyze` 不是物理实现健康的证明

### `opt_place`

```tcl
commit_param -step place
insert_debugger
read_adc $adc
place
update_timing -mode manhattan
report_timing_status -file ${prj_name}_place.ts
report_timing_summary -file ${prj_name}_place.timing
report_area -io_info -file ${prj_name}_phy.area
flow_status -file place_flow.status
report_clock_utilization -file place_clock_utilization.txt
flow_continue_check -step place -wns $arr_pwns -congestion $arr_cong
export_db ${prj_name}_place.db
```

### `opt_route`

```tcl
commit_param -step route
set_param route fix_hold off
set_param flow qor_monitor off
route
flow_continue_check -step route -wns $arr_rwns -name ${prj_name}
fix_hold
set_param route fix_hold on
set_param flow qor_monitor on
report_qor -step route -file route.qor
report_area -io_info -file ${prj_name}_phy.area
update_timing -mode final
report_timing_status -file ${prj_name}_phy.ts
report_timing_summary -file ${prj_name}_pr.timing
report_timing_exception -file ${prj_name}_exception.timing
check_timing -verbose -file ${prj_name}_chk.timing
flow_status -file route_flow.status
report_clock_utilization -file route_clock_utilization.txt
export_db ${prj_name}_pr.db
```

关键解释：

- `place_flow.status` 与 `route_flow.status` 都属于本阶段内部证据
- `*_place.db` 只证明 place 结果，不证明 route 可放行
- `*_pr.db` 是 place-route 的正式交付

### `PRFlow.tcl`

PR 物理实现流说明：

```tcl
import_db $parent/${prj_name}_gate.db
import_db $parent/static_pr.db
import_db -link -mode ooc -inst <inst> ../<rm>/<rm>_gate.db
place -eco
route -eco
export_db ${prj_name}_pr.db
export_db -mode static static_pr.db
```

这说明：

- PR 下 place-route 仍然独立于 bitgen
- `static_pr.db` 是 PR 场景的额外交付，不是 bitgen 交付

### `MultiSeed.tcl`

stepList 是：

- `opt_place`
- `opt_route`
- `bitgen`

其 `prepare` 直接：

```tcl
import_db $parent/${prj_name}_gate.db
set_param place seed $seed
```

说明 multi-seed 只是 place-route 的变体入口。

## 阶段交付物

### `opt_place` 交付

- `*_place.db`
- `*_place.ts`
- `*_place.timing`
- `place_flow.status`
- `.opt_place.end.f`

### `opt_route` 交付

- `*_pr.db`
- `*_phy.ts`
- `*_pr.timing`
- `*_exception.timing`
- `route_flow.status`
- 必要时 `route.qor`
- `.opt_route.end.f`

只有 `opt_route` 交付齐全时，才允许放行到 bitgen。

## 上下游关系

### place-route 的上游

- `anlogic-synthesis`
- 必要时回到 `anlogic-project-creation` 重新确认约束输入

### place-route 的直接下游

- `anlogic-create-bitstream`

证据来自官方脚本：

- `DefaultFlow.tcl` 在 `opt_route` 后才进入 `bitgen_fun`
- `PRFlow.tcl` 也是在 `*_pr.db` 导出后才 bitgen

### 非 place-route 下游

- 下载与 AJE/SVF 属于 `anlogic-download`
- 板级现象排查属于 `anlogic-debug`

## 等待与停线规则

### 允许等待的对象

- 当前 place/route 阶段日志增量
- 当前阶段 `.end.f`
- `place_flow.status`、`route_flow.status`
- 本轮 `*_pr.db`、`*_pr.timing`、`*_exception.timing`

### 不允许等待的对象

- `.bitgen.end.f`
- `*.bit`
- `.bitgen_param.f`
- `compiled.cwc`
- 下载结果

### 默认停线规则

- 若当前阶段出现 `.error.f`，立即停线
- 若日志已出现明确错误，且 `.end.f` 缺失，立即停线
- 若两轮复查后日志、marker、关键产物时间戳都不变化，按卡住处理
- 若问题已明确转移到 bitgen、下载、调试，立即切换 skill

## 无效动作清单

- 因为下游 `.bit` 没出来，就继续判 place-route 是否成功
- 只因为存在 `*_pr.db` 就认定 route 已健康收敛
- 把 bitgen 的失败直接当作 route 失败
- 在 `fix_hold` 顺序被改坏后，还把结果当成可比基线
- 把 `place_flow.status`、`route_flow.status` 之外的下游状态拿来证明本阶段成功
