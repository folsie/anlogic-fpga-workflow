---
name: anlogic-modelsim
description: Use when Anlogic FPGA verification inputs are ready and Codex needs to run ModelSim, organize `run.do` plus `wave.do`, preserve waveform artifacts, and enforce a fixed script-template gate before S3 release.
---

# Anlogic FPGA ModelSim Simulation Analysis Skill

## Role

把验证输入转换成明确的 pass / fail / blocked 结论，并保证 `run.do` / `wave.do` 符合固定模板，而不是“能跑就行”。

## Inputs

- 最新 `doc/stage-S2-summary.md`
- testbench top
- stimulus / checker
- pass/fail criteria
- compile order
- 用户已给出的历史 `run.do` / `wave.do` 风格（如果有）

## Boundaries

- 不重写 RTL 设计意图
- 不创建 TD 工程
- 不把“脚本跑通”当成功能正确的唯一证明

## Script Template Gate

`run.do` 只能属于以下模板族之一：

1. 单 case GUI/CLI 通用模板
2. 多 case 批跑模板
3. 用户显式提供并锁定的历史脚本模板

不允许自由发挥第四种风格。

优先级规则：

- 用户已给出 `run.do` / `wave.do` 参考并明确“风格不能变”时，必须把该参考视为最高优先级模板
- 此时不得再强行补入默认模板里的 `cd $THIS_DIR`、`modelsim.ini` 本地化、`compile.f` 驱动等结构
- 只能做保持原风格的最小修补，例如补缺失文件、修路径、修库名、修 top 名、修波形节点
- 若参考脚本内部已存在固定文件名或调用名（如 `do wave1.do`），必须继承，不得擅自改成 `wave.do`

## `run.do` 硬门禁

若未给出用户锁定风格，默认模板必须满足：

- 必须有固定目录切换：`cd $THIS_DIR` 或等价形式
- 必须显式处理 `modelsim.ini` / `modelsim.local.ini`
- 必须显式 `vlib`
- 必须显式 `vmap`
- 必须显式 `vlog` 编译顺序
- 必须显式 `vsim`
- 必须调用 `do ./wave.do` 或 `do wave.do`

若已给出用户锁定风格，则必须满足：

- 必须保留用户原有的命令组织顺序与块结构
- 必须保留用户原有变量命名、路径写法、空行节奏、注释风格
- 必须保留用户原有编译列举方式；若用户逐条 `vlog`，不得强改成 `compile.f`
- 必须保留用户原有仿真入口写法；若用户写 `vsim -voptargs="+acc"  -L ... -lib work work.tb`，不得改写成另一套包装形式
- 必须保留用户原有运行方式；若用户写 `run 400ms`，不得默认改成 `run -all`
- 必须保留用户原有波形脚本调用名；若用户写 `do wave1.do`，不得自动改成 `do wave.do`
- 允许只在必要处做最小修改：补缺失文件、修实例路径、修库映射名、修 top 名、修编译文件列表

默认禁止：

- 单 case `run.do` 中直接写 `quit`
- 用最小功能脚本替代用户固定格式
- 省略 `modelsim.ini` 本地化

如果是多 case 批跑模板：

- 允许最外层驱动命令最终 `quit -f`
- 不允许在每个 case 后 `quit`
- 每个 case 必须靠 `onfinish stop` 或等价方式返回到批跑驱动层

## Style Source Rule

- 若用户已经给过自己的 `run.do` 风格，必须优先继承
- 若用户明确要求“风格不能变”，则该风格升级为强制约束，不得被默认模板覆盖
- 若用户没有给过，只能从 [references/modelsim_config.md](references/modelsim_config.md) 的固定模板生成
- 不允许现场拼一个“只有 `vlib/vlog/vsim/run -all`”的简化脚本交付

## User-Locked Style Notes

当用户提供的参考风格接近如下特征时，必须按该特征族继承，而不是回退到默认模板：

- 顶部使用 `set PATH  ...`
- 手工 `vmap` 安路库，随后 `vlib work`、`vmap work work`
- `vlog` 逐条列出文件，允许夹杂注释行
- `vsim` 后接 `do wave1.do`、`view wave`、`run 400ms`
- `wave.do` 以 `onerror {resume}`、`quietly WaveActivateNextPane`、多组 `add wave -group ...`、`configure wave ...`、`WaveRestoreZoom ...` 组成

对这类风格的强制要求：

- 不得把逐条 `vlog` 折叠成 `compile.f`
- 不得新增 `cd $THIS_DIR`
- 不得新增 `modelsim.ini` / `modelsim.local.ini`
- 不得把 `wave1.do` 重命名为 `wave.do`
- 不得改动 `add wave` 分组顺序、`-radix hexadecimal`、`configure wave` 参数布局，除非用户自己要求
- 不得把运行时长从显式时长改成 `run -all`

## Standard Workflow

1. 确认 S2 输入完整
2. 选定模板族
3. 生成或修复 `run.do` / `wave.do`
4. 先做格式门禁检查
5. 格式通过后再运行 ModelSim
6. 保留 `work/`、`transcript`、`.wlf`
7. 形成 S3 结论

## Required Artifacts

- `compile.f`（若该工程使用）
- `run.do`
- `wave.do`
- `work/`
- `transcript`
- `vsim.wlf` 或 `<case>.wlf`

## Handoff Gate

S3 不得放行，除非以下全部成立：

- 编译和加载状态已知
- pass/fail/block 已明确
- 工件新鲜度已说明
- `.wlf` 已保留
- `run.do` 模板门禁已通过
- `wave.do` 已确认可用

`doc/stage-S3-summary.md` 必须包含：

- `current_stage`
- `goal`
- `confirmed_constraints`
- `artifacts`
- `decision`
- `blocking_reason`
- `next_action`
- `run_do_template_used`
- `wave_do_template_used`
- `modelsim_ini_strategy`
- `script_style_source`
- `format_gate_result`
- `format_gate_failures`

## Routing Rules

- 缺 stimulus / checker / pass-fail criteria：回到 `anlogic-testbench`
- 缺 compile list / sim models / library mapping：回到 `anlogic-testbench`
- RTL 假设错误：回到 `anlogic-code-design`
- `run.do` / `wave.do` 格式门禁失败：留在本 skill 修脚本，不得放行
- 仿真通过且工件完整：进入 `anlogic-project-creation`
- 若项目另有参考模型或信号对比要求，可在进入工程创建前执行可选扩展检查

## Strong Rules

- 不允许只验证“是否调用了 `wave.do`”，必须验证整套 `run.do` 格式
- 不允许默认在 `run.do` 里加入 `quit`
- 不允许为了批跑方便在每个 case 后 `quit`
- 不允许省略用户指定的脚本结构要素
- 用户已锁定风格时，不允许拿默认模板去“规范化”用户脚本
