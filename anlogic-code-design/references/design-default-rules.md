# 设计默认规则

本文件是 `anlogic-code-design` 的默认起点。若用户没有明确给出覆盖约束，先按这里执行。

## 默认规则总表

| 类别 | 默认值 | 说明 |
| --- | --- | --- |
| 单端 IO 电平 | `LVCMOS33` | 普通单端信号默认按 `LVCMOS33` 处理 |
| 差分 IO 电平 | `LVDS25` | 普通差分信号默认按 `LVDS25` 处理 |
| 顶层差分接口 | 只声明 `P` 端 | `N` 端不在顶层展开 |
| `adc` 差分约束 | 只约束 `P` 端 | 不单独写 `N` 端 |
| DDR / MIPI / SerDes 约束 | 顶层声明接口，`adc` 不直接锁脚 | 按高速专用接口处理 |
| `top` 角色 | 只做互联 | 业务寄存器下沉 |
| 自写 RTL 风格 | 遵守 `rtl-style-guide.md` | 包括一寄存器一 `always`、禁止 `function/task/generate` |

## 覆盖来源

以下来源可以覆盖默认值：

- 用户明确指令
- 已有工程固定接口或固定约束
- 原理图 / Bank 电压 / 器件限制

以下来源不能覆盖默认值：

- 纯经验判断
- “能跑就行”的临时写法

## 默认回答模板

- 单端 IO 未指定：按 `LVCMOS33`
- 差分 IO 未指定：按 `LVDS25`
- 差分接口如何写：顶层只暴露 `P` 端
- 高速接口如何约束：顶层声明接口，`adc` 不直接锁脚
- 参数化如何实现：优先 `parameter/localparam/case/切片/模块分层`，禁止 `function/task/generate`

## 发布前硬门禁提醒

即使用户没有再次强调，下列约束也默认生效：

- `src/` 下禁止 `function`
- `src/` 下禁止 `task`
- `src/` 下禁止 `generate/genvar/endgenerate`
- 一个寄存器只允许出现在一个 `always`
- `top` 不允许堆业务寄存器
