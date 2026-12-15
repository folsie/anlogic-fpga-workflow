---
name: anlogic-download
description: "安路 FPGA 下载 skill。Use when: 需要执行、排查或审阅 BitWriter、ChipLinker、SVF、AJE、SRAM/Flash 下载、下载器连接与下载作业管理，确认下载阶段的边界、输入、交付物和放行条件，并明确它只负责下载程序相关动作和经验，不负责 bitgen、实现或板级功能正确性判断。"
---

# Anlogic FPGA Download Skill

只负责 bitstream 生成之后的下载程序相关动作和经验。

本 skill 的职责严格限制在：

- BitWriter
- ChipLinker
- SRAM 下载
- Flash 下载
- SVF / AJE 交付
- 下载器连接
- 下载作业提交/查询/终止

本 skill 不负责：

- bitstream 生成
- 综合
- 布局布线
- 板级功能是否正确
- 在线逻辑调试本身

## 核心边界

### 本 skill 负责

- 区分 `Program SRAM`、`Program Flash`、`Verify`、`Dual Boot`、`Multi Boot`、`Program SPIBIN`
- 区分 `SVF for SRAM`、`SVF for SPI`、`AJE`、`Verify SPI Only`
- 判断下载前输入文件是否齐全且模式是否匹配
- 判断下载器连接、权限、链路与作业状态问题
- 给出下载动作本身是否闭环的结论

### 本 skill 不负责

- 不生成 `.bit`、`.bid`、`.bitgen_param.f`
- 不重新证明 `pr.db` 或 route 是否健康
- 不把“下载成功”表述成“板上逻辑一定正确”
- 不把板级异常直接归因给下载程序

### 默认停止线

满足下面任一条件，就应停在下载阶段给出结论，而不是继续跨阶段处理：

- 输入 bitstream 或交付文件缺失
- 下载器/链路/权限问题未解决
- 下载模式与目标不匹配
- 问题已经越界到 bitstream 生成或板级功能验证

## 上游输入与下游交付

### 上游最小输入

- 来自 `anlogic-create-bitstream` 的有效 `.bit`
- 必要时 `.bid`
- 若需要在线调试复用，相关 debugger/probe 配套产物
- 目标器件、下载器类型、下载目标介质信息
- 若涉及 Flash/SPI，目标 Flash 型号、地址、boot 模式信息

### 本阶段最小交付

- 明确的下载模式选择
- 明确的输入文件集合
- 明确的下载工具与操作顺序
- 明确的下载程序层面结果
- 必要时生成的 `.svf` / `.aje` / SPI 相关交付文件

### 下游如何消费

- `anlogic-debug` 消费的是下载后的板级现象与在线调试问题
- 本 skill 的成功只意味着“下载程序动作完成”，不意味着“功能验证完成”

## TD `scripts` 中与下载相关的剩余脚本

`<TD_ROOT>\scripts` 中剩余三个下载侧脚本本质上是作业包装层：

### `bsub`

- 解析 `-J`、`-q`、`-I`、`-A`、`-o`、`-log`、`-b`、`-nogui`
- 最终转发为 `dsub ...`
- 作用是“提交下载相关作业”，不是下载算法本体

### `bjobs`

- 同样解析一组兼容参数
- 最终转发为 `djob ...`
- 作用是“查询下载/作业状态”，不是验证板级功能

### `bkill`

- 解析兼容参数
- 最终转发为 `dkill ...`
- 作用是“终止下载/作业”，不是清理设计状态

关键结论：

- 这三个脚本都属于下载程序外围的作业控制层
- 它们只能说明任务是否提交、查询、终止，不说明 FPGA 已正确配置
- 因此它们应该归入本 skill，而不应散落到 bitgen 或 debug skill

## 工作流程

### 1. 先确认目标

先区分用户要的是哪一类下载动作：

- bring-up 临时下载：`Program SRAM`
- 掉电保持：`Program Flash`
- 第三方编程器：`SVF`
- MCU/CPU JTAG 仿真配置：`AJE`
- 用户数据或 SPI 专用操作

### 2. 再确认输入文件

固定检查：

- `.bit` 是否存在且是目标版本
- 是否需要 `.bin`、`.svf`、`.aje`
- 是否需要用户数据文件
- Flash 型号、地址、boot 相关设置是否明确

### 3. 选择工具

- BitWriter：SRAM / Flash 下载、校验、擦除、读回
- ChipLinker：SVF、AJE、SPI 相关交付
- `bsub` / `bjobs` / `bkill`：下载作业提交、查询、终止

### 4. 选择模式

优先级建议：

- bring-up 优先 `Program SRAM`
- 版本稳定后再考虑 `Program Flash`
- 第三方链路优先 `SVF`
- MCU/CPU 模拟 JTAG 优先 `AJE`

BitWriter CLI 对照：

- `Program SRAM` -> `download -bit <file> -mode jtag -spd <freq> -cable <idx>`
- `Verify SRAM` -> `download -bit <file> -mode x_rdbk -cable <idx>`
- `Program Flash` -> `download -bit <file> -mode program_spi -v ...`

如果用户描述的是 GUI 模式名，而实际执行走 CLI，必须先把 GUI 术语映射成 CLI 宏再执行，不要在下载阶段临场试探模式名。

### 5. 给出边界清晰的结论

最终结论必须显式区分：

- 下载程序动作是否成功
- 是否具备进入 `anlogic-debug` 做板级验证的前提

不要把这两件事混成一句“已经 OK”。

## 常见模式

### BitWriter

- `Program SRAM`
- `Verify SRAM`
- `Program Flash`
- `Verify Flash`
- `Erase Flash`
- `Flash Read`
- `Dual Boot`
- `Multi Boot`
- `Program SPIBIN`
- `Read Save SRAM`

规则：

- 调试阶段默认优先 `Program SRAM`
- 只有当前版本已验证稳定，再进入 `Program Flash`

### ChipLinker

- `SVF for SRAM`
- `SVF for SPI`
- `Verify SPI Only`
- `Erase SPI(4k)`
- `Check Device`
- `Refresh`
- `Erase SRAM`
- `Check Status Done`
- `Check Status Lock`
- `SVF for User Data`

默认速度建议：

- 范围 `200kHz ~ 16MHz`
- 默认推荐 `1MHz`

### AJE

- GUI：在 `SVF for SRAM` 中勾选 `Generate AJE File`
- CLI：`svf2aje.exe -svffile V.svf -ajefile file.aje`
- 非压缩版本追加 `-full`

## 下载作业管理边界

### 提交

- 用 `bsub` / `dsub` 提交下载相关任务
- 这只说明任务被投递，不说明下载已成功

### 查询

- 用 `bjobs` / `djob` 查询状态
- 这只说明作业层状态，不说明 FPGA 功能正确

### 终止

- 用 `bkill` / `dkill` 终止作业
- 这只停止下载程序，不会自动恢复板卡或设计状态

## 明确禁止的无效动作

- 因为下载失败就直接重判 bitgen 成败
- 因为板上功能异常就直接归因给下载器
- 把 `bjobs` 成功返回当成“下载成功”
- 把 `Program Flash` 当成 bring-up 首选
- 把 ChipLinker 当成 bitstream 生成工具

## 输出要求

完成任务时至少给出：

- 目标下载模式
- 必需输入文件
- 推荐工具与操作顺序
- 下载程序层面是否成功
- 是否具备进入 `anlogic-debug` 的前提
- 若失败，失败点是在文件、模式、下载器、作业控制还是链路

## 与其他 skills 的联动

- 若缺少 `.bit` 或 bitstream 输入无效，回切 `anlogic-create-bitstream`
- 若下载动作完成但板级现象异常，联动 `anlogic-debug`

## 需要时再读取的 references

- 读取 [references/download-tool-flow.md](./references/download-tool-flow.md)
  - 当需要查看 BitWriter、ChipLinker、`bsub`、`bjobs`、`bkill` 的职责分层和推荐顺序时
- 读取 [references/svf-aje-cheatsheet.md](./references/svf-aje-cheatsheet.md)
  - 当需要快速区分 SVF 与 AJE 模式和参数时

## 约束

- 不要把 bitgen、实现、下载、板级验证混成一个阶段
- 不要把“下载成功”写成“功能正确”
- 不要只报现象，必须给目标模式、输入文件、工具边界和最小修复动作
