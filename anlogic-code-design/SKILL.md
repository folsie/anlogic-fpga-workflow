---
name: anlogic-code-design
description: 安路 FPGA 代码设计 skill。用于 RTL 交付、顶层信号定义、IO 与高速接口设置确认、primitive/IP/wrapper 选型，以及把代码风格约束落实为发布前硬门禁。
---

# Anlogic FPGA Code Design Skill

## 作用

本 skill 负责把已经分析清楚的需求落成可综合、可维护、可交接的 RTL 设计资料与代码方案。

本 skill 不是“写完代码就结束”，而是“写完代码后必须通过硬门禁检查才能放行到 S1”。

## 什么时候用

- 需要新写或重构 RTL
- 需要确定 `top` 端口、模块边界、wrapper 分层
- 需要决定 primitive / TD IP / wrapper 的使用边界
- 需要把用户的代码风格要求变成强制约束

## 输入

- 最新需求分析结论，例如 `doc/stage-S0-summary.md`
- 器件 family / device / package / speed grade
- 接口定义、板级约束、已有工程资产
- 用户明确给出的 RTL 书写约束

## 边界

- 不负责运行仿真；仿真属于 `anlogic-modelsim`
- 不负责创建 TD 工程；工程入口属于 `anlogic-project-creation`
- 不负责下载、在线抓波形和板级调试

## 默认参考顺序

1. 先读 [references/design-default-rules.md](references/design-default-rules.md)
2. 写 RTL 前读 [references/rtl-style-guide.md](references/rtl-style-guide.md)
3. 只有在需要 primitive / wrapper 细节时再补读：
   - [references/primitive-interface-guidelines.md](references/primitive-interface-guidelines.md)
   - [references/rtl-init-defaults.md](references/rtl-init-defaults.md)

## RTL Hard Gate

以下规则对 `src/` 下自写工程 RTL 生效；厂商原语、加密文件、vendor 固定 wrapper 不在本门禁内。

### 禁止项

- 禁止出现 `function`
- 禁止出现 `task`
- 禁止出现 `generate`
- 禁止出现 `genvar`
- 禁止出现 `endgenerate`
- 禁止使用“为了硬件展开而写的 `for` 循环”
- 禁止多维数组寄存器
- 禁止用 `localparam integer` 配合 `function/task` 做复杂位宽推导

### 时序 RTL 结构要求

- 一个寄存器只允许出现在一个独立 `always` 块
- `always @(...)` 下一行必须是单独的 `begin`
- 单分支 `if/else` 不额外包 `begin/end`
- `top` 只做互联，不允许堆业务状态寄存器

### 参数化允许方式

如果需求要求“参数化”，只允许以下手段：

- `parameter`
- `localparam`
- `case`
- 明确位宽切片
- 显式模块分层

不允许靠 `function/task/generate` 实现通用化。

## 生成后必检

代码生成完成后，必须先执行文本级合规检查，再决定是否放行。

### 必检命令

```powershell
rg -n "\bfunction\b|\btask\b|\bgenerate\b|\bgenvar\b|\bendgenerate\b" src
rg -n "always\s*@\(" src
rg -n "\bfor\s*\(" src
```

### 必检内容

1. `src/` 是否命中禁止关键字
2. 是否存在一个寄存器出现在多个 `always` 块
3. `top` 是否出现业务寄存器
4. `always` 与 `begin` 的格式是否符合模板

### 放行规则

- 任一检查失败，S1 不得放行
- 必须回退并重写 RTL
- 不允许带着违规代码进入 `anlogic-testbench`

## 输出要求

至少输出：

- 顶层模块与子模块清单
- `src/` 文件清单
- 接口定义与模块边界
- primitive / IP / wrapper 选型说明
- `doc/stage-S1-summary.md`

`stage-S1-summary.md` 必须包含以下固定字段：

- `current_stage`
- `goal`
- `confirmed_constraints`
- `artifacts`
- `decision`
- `blocking_reason`
- `next_action`
- `rtl_hard_gate_result`
- `rtl_hard_gate_failures`
- `rtl_hard_gate_commands`
- `exception_approved_by_user`

默认值规则：

- 没有用户明确批准例外时，`exception_approved_by_user: none`
- 只要有一项硬门禁失败，`decision` 不能写成 `ready`、`pass`、`release`

## 路由规则

- 需求、资源、接口仍不清楚：回到 `anlogic-needs-analysis`
- 需要 testbench：把 S1 交付物提供给 `anlogic-testbench`
- RTL 假设被仿真推翻：从 `anlogic-modelsim` 回退到本 skill

## 强规则

- 不允许把硬门禁只写在参考文档里而不在 skill 主体里执行
- 不允许只给“风格建议”而不做发布前检查
- 不允许因为“代码能工作”就跳过风格硬门禁
