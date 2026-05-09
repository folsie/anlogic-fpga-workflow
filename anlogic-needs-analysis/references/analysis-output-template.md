# 需求分析输出模板

下面的模板是 `anlogic-needs-analysis` 的强制输出格式。

## 1. 需求目标摘要

- 功能目标
- 输入来源
- 输出去向
- 性能 / 吞吐 / 时延目标
- 板卡或系统上下文

## 2. 推荐器件型号

- 唯一推荐型号，或 1-3 个候选型号
- family / device / package 结论
- 选择理由
- 如果不是唯一器件，明确缺失条件

## 3. 关键接口资源判断

- GPIO / User IO 规模
- LVDS
- MIPI / MIPI DPHY / DSI
- PCIe
- SerDes
- 外部存储接口
- 片上硬核 / SIP 依赖

## 4. 关键内部资源粗预算

- LUT
- DFF
- DSP
- PLL
- ERAM / DRAM / URAM
- FIFO / line buffer / frame buffer 倾向

## 5. 建议模块划分

- 顶层模块
- 输入适配模块
- 协议 / 控制模块
- 数据处理模块
- 缓存 / FIFO / 存储模块
- 输出适配模块
- 配置 / 状态 / 中断模块

## 6. 顶层逻辑框架

- 顶层模块如何连接
- 主要处理链是串行、并行还是分层流水
- 控制流与数据流是否解耦

## 7. 主数据流 / 控制流

- 输入路径
- 缓存点
- 处理链
- 输出路径
- 回压 / 握手 / 节拍关系
- 配置、状态回读和异常路径

## 8. 时钟 / 复位 / 缓存 / 带宽策略

- 时钟源数量
- 主时钟 / 派生时钟关系
- 跨时钟域位置
- 复位范围
- 关键缓存策略
- 带宽瓶颈点

## 9. 风险点 / 缺失条件

- 资源边界风险
- 接口能力风险
- 板级依赖风险
- 时钟约束风险
- 未确认信息

## 10. 交给 `anlogic-python-signal-pre-research` 的参考模型输入

- 关键输入 / 输出 / 内部信号清单
- 每个关键信号的位宽、方向、默认值
- 关键时间段、采样粒度、时间单位
- 重要状态切换和时序假设
- 建议优先覆盖的参考场景
- 是否已经满足进入参考模型关卡的条件

## 11. 交给 `anlogic-code-design` 的 primitive / 硬核 / IP / wrapper 建议

- 优先考虑的 primitive
- 优先考虑的 hard IP
- 优先考虑的 wrapper / TD IP
- 推荐实现方式

## 12. 交给 `anlogic-project-creation` 的工程输入

- 推荐器件型号
- package / speed 约束
- 顶层模块命名建议
- 需要的目录结构建议
- 需要纳入工程的 RTL / 约束 / IP / wrapper 类型

## 13. 交给 `anlogic-design` 的编排与放行提示

- 当前建议先进入的下一 skill
- 是否必须先进入 `anlogic-python-signal-pre-research`
- 是否允许直接进入 `anlogic-code-design`
- 当前最主要风险

## 14. 输出质量门禁

若下列任一项缺失，视为分析未完成：

- 没有推荐型号或候选型号
- 没有资源预算
- 没有接口判断
- 没有模块划分
- 没有数据流
- 没有给 `anlogic-python-signal-pre-research` 的信号与时序输入
- 没有给 `anlogic-code-design` 的 primitive / IP / wrapper 建议
- 没有给 `anlogic-design` 的编排与放行提示
