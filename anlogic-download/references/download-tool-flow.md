# 下载工具与作业控制分层

## 目录

- [适用范围](#适用范围)
- [工具边界](#工具边界)
- [推荐顺序](#推荐顺序)
- [BitWriter 模式](#bitwriter-模式)
- [ChipLinker 模式](#chiplinker-模式)
- [AJE](#aje)
- [作业控制脚本](#作业控制脚本)
- [无效动作清单](#无效动作清单)

## 适用范围

本文件只覆盖下载程序相关动作：

- BitWriter
- ChipLinker
- SRAM / Flash 下载
- SVF / AJE
- 下载作业提交、查询、终止

不覆盖：

- bitstream 生成
- 综合
- 布局布线
- 板级功能验证

## 工具边界

- `anlogic-create-bitstream`：生成位流相关产物
- BitWriter：执行 SRAM / Flash 下载、校验、擦除、读回
- ChipLinker：生成或处理 SVF / AJE / SPI 相关交付
- `bsub`：把兼容参数转发到 `dsub`，用于提交作业
- `bjobs`：把兼容参数转发到 `djob`，用于查询作业
- `bkill`：把兼容参数转发到 `dkill`，用于终止作业

关键结论：

- `bsub` / `bjobs` / `bkill` 是下载外围作业控制层
- 它们不生成 bit，不证明下载结果，也不验证板级功能

## 推荐顺序

1. 先确认 bitstream 输入是最新版本
2. bring-up 优先 `Program SRAM`
3. 需要掉电保存再用 `Program Flash`
4. 需要第三方编程器再走 `SVF`
5. 需要 MCU/CPU JTAG 仿真再走 `AJE`

## BitWriter 模式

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
- 稳定版本再进入 `Program Flash`

## ChipLinker 模式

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
- 推荐 `1MHz`

## AJE

- GUI：在 `SVF for SRAM` 中勾选 `Generate AJE File`
- CLI：`svf2aje.exe -svffile V.svf -ajefile file.aje`
- 非压缩版本追加 `-full`

## 作业控制脚本

### `bsub`

- 兼容解析 `-J`、`-q`、`-I`、`-A`、`-o`、`-log`、`-b`、`-nogui`
- 最终调用 `dsub`

### `bjobs`

- 兼容解析相同风格参数
- 最终调用 `djob`

### `bkill`

- 兼容解析相同风格参数
- 最终调用 `dkill`

解释边界：

- `bsub` 只负责提交
- `bjobs` 只负责查询
- `bkill` 只负责终止
- 三者都不承担“下载结果正确性”判断

## 无效动作清单

- 把 BitWriter / ChipLinker 当成 bit 生成工具
- 把 `bjobs` 成功当成下载成功
- 把 Flash 烧录成功当成板上功能已验证
- 直接从下载失败跳回综合或布局布线而不先区分文件/模式/链路问题
