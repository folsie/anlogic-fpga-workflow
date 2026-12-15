# TD 综合阶段命令、边界与交付

## 目录

- [适用范围](#适用范围)
- [官方脚本来源](#官方脚本来源)
- [综合的精确定义](#综合的精确定义)
- [上游输入](#上游输入)
- [阶段顺序与命令](#阶段顺序与命令)
- [阶段交付物](#阶段交付物)
- [上下游关系](#上下游关系)
- [等待与停线规则](#等待与停线规则)
- [无效动作清单](#无效动作清单)

## 适用范围

本文件只解释 TD 综合阶段，即：

- `read_design`
- `opt_rtl`
- `opt_gate`

不覆盖：

- `opt_place`
- `opt_route`
- `bitgen`
- 下载与板级调试

## 官方脚本来源

以下结论依据 `<TD_ROOT>\scripts`：

- `DefaultFlow.tcl`
- `SynIpFlow.tcl`
- `PRFlow.tcl`
- `MultiSeed.tcl`

## 综合的精确定义

在 TD 官方脚本里，“综合完成”不是一句泛化表述，而是以下事实同时成立：

1. `read_design`、`opt_rtl`、`opt_gate` 已按顺序执行
2. 当前阶段的 `.end.f` 已生成，且没有更高优先级的 `.error.f`
3. `flow.status` 已在 `opt_gate` 阶段写出
4. `*_gate.db` 已导出，且是本轮有效产物

只要缺少其中任意一项，就不能把结果交给 place-route。

## 上游输入

综合阶段依赖的最小输入包括：

- 工程入口：`${prj_name}.prj` 或 `${prj_name}.al`
- 器件导入：`import_device $device_name -package $package_name [-speed $speed]`
- 顶层入口：`top_model_name`
- 源与 IP：`.prj` 中纳入的 RTL、wrapper、netlist
- 约束输入：
  - `ADCList`
  - `IpADCList`
  - `SDCList`
  - `IpSDCList`
- 前一阶段数据库：
  - `*_elaborate.db`
  - `*_rtl.db`

## 阶段顺序与命令

### `DefaultFlow.tcl`

完整流程：

1. `read_design`
2. `opt_rtl`
3. `opt_gate`
4. `opt_place`
5. `opt_route`
6. `bitgen`

综合相关命令：

### `prepare`

```tcl
import_device $device_name -package $package_name [-speed $speed]
open_project {${prj_name}.prj}
open_project {${prj_name}.prj} -noanalyze
import_db ${prj_name}_${preStep}.db
```

含义：

- `import_device` 和 `open_project` 是综合入口上下文
- `-noanalyze` 只表示复用分析，不代表一定安全
- `import_db` 表示阶段衔接，不表示后续阶段已经成功

### `read_design`

```tcl
commit_param -step design
elaborate -top $top_model_name
read_adc $adc
read_ip_adc -ip <ip> -file <file>
read_sdc $sdc
read_sdc -ip <ip> <file>
export_db ${prj_name}_elaborate.db
```

### `opt_rtl`

```tcl
commit_param -step rtl
insert_debugger
optimize_rtl
report_area -file ${prj_name}_rtl.area
export_db ${prj_name}_rtl.db
```

### `opt_gate`

```tcl
commit_param -step gate
optimize_gate ${area_option} ${prj_name}_gate.area
legalize_phy_inst
update_timing
report_timing_status -file ${prj_name}_gate.ts
report_timing_summary -file ${prj_name}_gate.timing
flow_status -file flow.status
export_db ${prj_name}_gate.db
```

关键解释：

- `flow_status -file flow.status` 是综合阶段内部动作
- `export_db ${prj_name}_gate.db` 是综合的正式交付
- `opt_place` 之后的文件不属于综合交付

### `SynIpFlow.tcl`

stepList 只有：

- `read_design`
- `opt_rtl`
- `opt_gate`

`opt_gate` 额外包含：

```tcl
export_sdc_target -file $top_model_name.ip.map
export_sdc_target -file $top_model_name.ipr.map -encrypt
optimize_gate -ip -mapsim $top_model_name.ip.v -release $top_model_name.ipr.v -maparea ${prj_name}_gate.area
create_syn_ip
legalize_phy_inst
update_timing
report_timing_status -file ${prj_name}_gate.ts
export_db ${prj_name}_gate.db
```

这说明 IP 综合流仍以 `gate.db` 为边界，不向 place-route 延伸。

## 阶段交付物

### `read_design` 交付

- `*_elaborate.db`
- `.read_design.end.f`

### `opt_rtl` 交付

- `*_rtl.db`
- `*_rtl.area`
- `.opt_rtl.end.f`

### `opt_gate` 交付

- `*_gate.db`
- `*_gate.ts`
- `*_gate.timing`
- `flow.status`
- `.opt_gate.end.f`

只有 `opt_gate` 交付齐全时，才允许放行到下游。

## 上下游关系

### 综合的上游

- `anlogic-project-creation`
- `anlogic-project-creation`
- 必要时 `anlogic-modelsim`

### 综合的直接下游

- `anlogic-place-route`

证据来自官方脚本：

- `DefaultFlow.tcl` 的 `opt_place` 会在综合之后继续运行
- `MultiSeed.tcl` 的 `prepare` 直接 `import_db $parent/${prj_name}_gate.db`
- `PRFlow.tcl` 的 `opt_place` 会导入上游模块的 `*_gate.db` 或静态数据库

### 非综合下游

- `bitgen` 使用的是 route 后的 `pr.db`
- 下载与 AJE/SVF 交付属于 `anlogic-download`

## 等待与停线规则

### 允许等待的对象

- 当前综合阶段对应的日志增量
- 当前综合阶段对应的 `.end.f`
- `flow.status`
- 本轮 `*_gate.db` / `*_gate.timing` / `*_gate.ts`

### 不允许等待的对象

- `.place.end.f`
- `.route.end.f`
- `.bitgen.end.f`
- `*.bit`
- `*_pr.db`
- `place_flow.status`
- `route_flow.status`

### 默认停线规则

- 若当前阶段出现 `.error.f`，立即停线
- 若日志已出现明确错误，且 `.end.f` 缺失，立即停线
- 若两轮复查后日志、marker、关键产物时间戳都不变化，按卡住处理
- 若问题已明确转移到下游命令，例如 `place`、`route`、`fix_hold`、`bitgen`，立即切换 skill

## 无效动作清单

- 因为下游 `pr.db` 没出来，就继续判综合是否成功
- 因为没有 `.bit`，就继续等综合 run
- 把 `place_flow.status`、`route_flow.status` 当成综合成功依据
- 在 `MultiSeed.tcl` 已进入 seed 放置后仍用综合 marker 解释问题
- 仅因日志还在刷新就默认工具健康运行
