# Verilog 设计资料总索引

## 用法

本索引用于快速判断当前任务应该先看“默认规则”“总表”还是“步骤分册”，避免一上来就把整套长文都读进上下文。

默认策略：先默认规则，再按问题类型查总表，最后按需进入步骤分册。

## 一级默认规则

| 场景 | 先看哪一份 | 结果 |
| --- | --- | --- |
| 我要先确认默认电平和默认约束 | [设计默认规则](design-default-rules.md) | 直接拿到默认电平、差分和高速接口规则 |

## 二级总表

| 场景 | 再看哪一份 | 结果 |
| --- | --- | --- |
| 我要问单端 IO 电平 | [单端 IO 电平总表](io-single-ended-summary.md) | 直接查单端标准、典型电压和默认值 |
| 我要问差分 IO 电平或 P/N 规则 | [差分 IO 电平总表](io-differential-summary.md) | 直接查差分标准和 `P` 端默认规则 |
| 我要问 DDR / MIPI / SerDes 怎么处理 | [高速接口设计规则总表](high-speed-interface-rules.md) | 直接查高速接口默认实现和约束方式 |
| 我要找某类 primitive | [原语索引总表](primitive-index.md) | 先定位原语分类和资料入口 |
| 我要找某类 TD IP | [TD IP 索引总表](ip-index.md) | 先定位 IP 分类和资料入口 |

## 三级步骤分册

| 场景 | 再看哪一册 | 结果 |
| --- | --- | --- |
| 我要开始写 Verilog，但还没整理输入 | [步骤 1：Verilog 编程与设计步骤](design-step-01-programming-workflow.md) | 形成设计任务单、模块拆分、待确认问题 |
| 我要定义 `top.v` 端口和子模块边界 | [步骤 2：顶层文件与信号定义](design-step-02-top-signals.md) | 形成顶层端口定义表和边界清单 |
| 我要正式输出普通 IO 或 LVDS 的确认表 | [步骤 3：单端 IO / LVDS 设置确认](design-step-03-io-and-lvds.md) | 形成 IO 设置确认表 |
| 我要正式输出高速接口分流表 | [步骤 4：MIPI / DDR / SerDes 分流与设置确认](design-step-04-high-speed-interfaces.md) | 形成高速接口分流表 |
| 我要决定用普通 RTL、primitive、IP 还是 wrapper，并归档证据 | [步骤 5：primitive / IP / wrapper 选型与交付归档](design-step-05-resource-selection-and-handoff.md) | 形成资源选型决策表和设置证据表 |

## 默认顺序

1. 先看默认规则。
2. 再按问题类型读最少量总表。
3. 需要正式交付、流程追溯、确认表或证据链时，再进入对应步骤分册。
4. 需要写 RTL 时，再补读编码规范和原语接口说明。

## 不允许跳过的检查

- 不能跳过“出处链”直接给结论。
- 不能跳过器件封装、Bank 和供电电压直接定 IO standard。
- 不能跳过器件支持能力直接假设 MIPI / DDR / SerDes 能用普通 RTL 完成。
- 不能跳过交付归档，否则后续阶段无法精确回查设置来源。
