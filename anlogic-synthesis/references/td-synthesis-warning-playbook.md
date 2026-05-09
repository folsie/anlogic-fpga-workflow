# TD 综合高频告警分流手册

## 目录

- [使用方法](#使用方法)
- [顶层与工程入口类](#顶层与工程入口类)
- [多驱动与连接冲突类](#多驱动与连接冲突类)
- [PLL 与时钟原语类](#pll-与时钟原语类)
- [DDR IO 与约束耦合类](#ddr-io-与约束耦合类)
- [SerDes HPIO 时钟结构类](#serdes-hpio-时钟结构类)
- [IOCLK BUFG 连通性类](#ioclk-bufg-连通性类)
- [组合环与结构性 RTL 类](#组合环与结构性-rtl-类)
- [分流门禁](#分流门禁)

## 使用方法

先做三件事，再决定怎么修：

1. 先确认告警发生在 `read_design`、`opt_rtl` 还是 `opt_gate`
2. 再确认综合交付是否仍然成立
   - `flow.status`
   - `.opt_gate.end.f`
   - `*_gate.db`
3. 最后决定问题是否还留在综合 skill

原则：

- 告警不等于继续等待
- 告警一旦指向物理实现领域，就应切到下游 skill
- 不要拿下游症状回头稀释综合阶段的失败结论

## 顶层与工程入口类

- `SYN-8104`

优先怀疑：

- 顶层名错误
- `.prj` 未纳入实际顶层文件
- 打开了旧工程或旧 run

停线标准：

- `elaborate` 失败
- `*_elaborate.db` 缺失
- `.read_design.end.f` 缺失

处理归属：

- 仍留在 `anlogic-synthesis`
- 若本质是工程组织问题，可联动 `anlogic-project-creation`

## 多驱动与连接冲突类

- `SYN-8105`
- `SYN-8107`
- `SYN-8116`
- `SYN-8139`

优先怀疑：

- RTL 真实多驱动
- wrapper 展开后重复驱动同一 net
- IP 边界连接错误

不要做的事：

- 不要在未分清 RTL 与 wrapper 责任前直接改 primitive 端口
- 不要因为后续 place 也会报错就把它当下游问题

处理归属：

- 默认留在 `anlogic-synthesis`
- 若定位到公共 wrapper 模板问题，联动 `anlogic-learnings`

## PLL 与时钟原语类

- `SYN-8127`
- `SYN-8402`
- `SYN-8416`
- `SYN-8508`
- `SYN-8702`

优先怀疑：

- family 用错
- 原语代际用错
- 参数超出器件支持范围
- PLL 输入、反馈、输出模式组合非法

处理顺序：

1. 先查 family 与 primitive 是否匹配
2. 再查 TD 生成 wrapper 是否与当前器件对应
3. 最后再核对 SDC/ADC 里的时钟命名与端口映射

分流建议：

- family / primitive 选择问题：联动 `anlogic-project-creation`
- 时钟约束问题：联动 `anlogic-timing-constraints`
- 只要 `legalize_phy_inst` 已失败，仍以综合失败结论为主，不要拖到 place-route

## DDR IO 与约束耦合类

- `SYN-8130`
- `SYN-8212`
- `SYN-8213`
- `SYN-8220`

优先怀疑：

- bank 类型与约束不匹配
- IO/DDR 原语使用方式错误
- 约束与实际器件资源不一致

处理归属：

- 若问题出在综合命令已暴露的约束耦合，仍停在 `anlogic-synthesis`
- 若需要系统性重审时钟/IO 规则，联动 `anlogic-timing-constraints`

## SerDes HPIO 时钟结构类

- `SYN-8232`
- `SYN-8233`
- `SYN-8234`
- `SYN-8235`
- `SYN-8236`
- `SYN-8237`
- `SYN-8238`
- `SYN-8523`
- `SYN-8524`
- `SYN-8536`
- `SYN-8716`

优先怀疑：

- PH2A / PH1P 相关时钟树结构错误
- HPIO / SerDes / PCIe SerDes 资源连接非法
- wrapper 与器件 family 规划不一致

不要做的事：

- 不要把这组问题留到 place-route 再看
- 不要只因为还有 `gate.db` 就默认可以放行

处理归属：

- 综合阶段先拦截
- 同时联动 `anlogic-project-creation` 或 `anlogic-timing-constraints`

## IOCLK BUFG 连通性类

- `SYN-8713`
- `SYN-8714`

本质上是：

- 时钟连通性设计错误
- buffer 层级与 family 限制不匹配

处理归属：

- 先作为综合阶段失败处理
- 需要深入时钟规划时再联动 `anlogic-timing-constraints`

## 组合环与结构性 RTL 类

- `SYN-5033`

处理原则：

- 先在 RTL 层打断组合环
- 不要期望综合或物理实现自动修复

处理归属：

- 留在 `anlogic-synthesis`
- 若需要补验证，联动 `anlogic-modelsim`

## 分流门禁

### 继续留在 `anlogic-synthesis`

满足任一项即可：

- 问题仍处在 `read_design`、`opt_rtl`、`opt_gate`
- `flow.status`、marker、`*_gate.db` 尚未形成有效综合交付
- 告警根因仍是顶层、源列表、约束、IP/primitive 或 gate 资源映射

### 切到 `anlogic-place-route`

满足全部条件才切：

- `*_gate.db` 已有效生成
- `.opt_gate.end.f` 已闭环
- 综合阶段结论已稳定
- 当前问题已变成 `place`、`route`、拥塞、hold、route QOR、`pr.db`

### 切到 `anlogic-create-bitstream` / `anlogic-download`

满足全部条件才切：

- route 阶段已完成并交付下游
- 当前问题围绕 `bitgen`、下载、AJE/SVF、Flash/SRAM

### 一票否决

出现下面任一项，不允许因为“下游可能还能跑”而放行：

- `.opt_gate.error.f`
- `flow.status` 明确失败
- `legalize_phy_inst` 失败
- `*_gate.db` 缺失或不是本轮产物
