# TD bitstream 阶段命令、边界与交付

## 目录

- [适用范围](#适用范围)
- [官方脚本来源](#官方脚本来源)
- [bitstream 的精确定义](#bitstream-的精确定义)
- [上游输入](#上游输入)
- [阶段顺序与命令](#阶段顺序与命令)
- [阶段交付物](#阶段交付物)
- [上下游关系](#上下游关系)
- [等待与停线规则](#等待与停线规则)
- [无效动作清单](#无效动作清单)

## 适用范围

本文件只解释 TD bitstream 阶段，即：

- `bitgen`
- `setup_debugger`
- `export_bitgen_param`
- 可选 `export_bid`
- 可选 `import_chipprobe_config` / `compile_probe`

不覆盖：

- `opt_place`
- `opt_route`
- 下载与板级调试

## 官方脚本来源

以下结论依据 `D:\work\TD\6.2.1\scripts`：

- `DefaultFlow.tcl`
- `PRFlow.tcl`
- `MultiSeed.tcl`

## bitstream 的精确定义

在 TD 官方脚本里，“bitstream 完成”不是泛化表述，而是以下事实同时成立：

1. `bitgen` 阶段已执行
2. `.bitgen.end.f` 已生成，且没有 `.bitgen.error.f`
3. `.bit` 已导出，且是本轮有效产物
4. `export_bitgen_param -file .bitgen_param.f` 已完成
5. 若启用调试链路，相关 probe/debugger 产物已与本轮匹配

只要缺少其中任意一项，就不能把结果交给下载阶段。

## 上游输入

bitstream 阶段依赖的最小输入包括：

- `*_pr.db`
- `route_flow.status` 与 route 放行结论
- 工程入口：`${prj_name}.prj` 或当前 `phy_1` run
- 可选 `cpcList` / probe 配置
- RAM / ERAM / 外部数据初始化文件

## 阶段顺序与命令

### `DefaultFlow.tcl`

bitstream 相关命令：

```tcl
commit_param -step bitgen
import_chipprobe_config $cpcList
compile_probe
bitgen -bit $prj_name.bit
setup_debugger
export_bitgen_param -file .bitgen_param.f
```

关键解释：

- `bitgen` 是 bit 文件的核心生成动作
- `setup_debugger` 与 `export_bitgen_param` 是本阶段内部收尾
- 它们不是下载动作，但决定后续调试能否直接复用

### `PRFlow.tcl`

PR bitstream 相关命令：

```tcl
commit_param -step bitgen
bitgen -bit $prj_name.bit
export_bitgen_param -file .bitgen_param.f
```

说明：

- PR 场景同样以 route 之后的数据库为前提
- `.bitgen_param.f` 依然是本阶段交付的一部分

### `MultiSeed.tcl`

bitstream 相关命令：

```tcl
bitgen -bit $prj_name.bit
setup_debugger
```

说明：

- multi-seed 也只是 route 结果的下游消费者

## 阶段交付物

### 核心交付

- `*.bit`
- `.bitgen_param.f`
- `.bitgen.end.f`

### 可选交付

- `*.bid`
- `cw/compiled.cwc`
- debugger / chipwatcher 相关产物

只有核心交付齐全，才允许放行到下载阶段。

## 上下游关系

### bitstream 的上游

- `anlogic-place-route`

### bitstream 的直接下游

- `anlogic-download`
- 必要时 `anlogic-debug`

证据来自官方脚本：

- `DefaultFlow.tcl` 先 `opt_route` 再 `bitgen`
- `PRFlow.tcl` 也是先导出 `*_pr.db` 再 bitgen

### 非 bitstream 下游

- Flash/SRAM、SVF、AJE、BitWriter/ChipLinker 不属于本阶段
- 板级 bring-up 不属于本阶段

## 等待与停线规则

### 允许等待的对象

- bitgen 当前日志增量
- `.bitgen.end.f`
- 本轮 `.bit`
- 本轮 `.bitgen_param.f`
- 必要时 `.bid`、`compiled.cwc`

### 不允许等待的对象

- 下载结果
- 板上行为
- SVF / AJE 交付
- Flash / SRAM 编程结果

### 默认停线规则

- 若当前阶段出现 `.bitgen.error.f`，立即停线
- 若日志已出现明确错误，且 `.bitgen.end.f` 缺失，立即停线
- 若两轮复查后日志、marker、关键产物时间戳都不变化，按卡住处理
- 若问题已明确转移到下载或板级调试，立即切换 skill

## 无效动作清单

- 因为板上还没验证，就继续判 bitgen 是否成功
- 只因为存在旧 `.bit` 就认定本轮 bitgen 已完成
- 只保留 `.bit`，丢掉 `.bitgen_param.f`、`.bid` 或 debugger/probe 产物
- 把 `anlogic-download` 的下载失败直接当成 bitgen 失败
