---
name: anlogic-debug
description: "安路 FPGA 在线调试执行 skill. Use when the design already has debug resources and the user needs post-download waveform capture, trigger setup, save, and analysis."
---

# Anlogic FPGA Online Debug Execution Skill

## 角色

这个 skill 只负责“下载后在线调试执行闭环”。

它不再负责把调试资源设计进代码；那部分属于 `anlogic-code-design`。

本 skill 的主线是：

1. 读取已有代码设计或调试设计交付
2. 核对在线调试产物
3. 联动 `anlogic-download` 完成下载
4. 配置 ChipWatcher
5. 设计触发条件
6. 抓取并保存波形
7. 分析波形并输出结论

## 什么时候用

- 程序已具备调试设计资源，用户需要下载后抓波形
- 需要根据已有 RTL / 调试文档配置 ChipWatcher
- 需要设置触发信号并保存波形
- 需要分析抓到的波形并整理 debug 结论
- 需要给出失败层级判断：
  - 调试资源未设计
  - 调试产物未生成
  - 下载未完成
  - ChipWatcher 未加载
  - 触发未命中
  - 板级现象与设计不一致

## 不再负责

- 规划信号表
- 按时钟域分组决定实例数
- 选择并例化 `ChipWatcher`
- 规划 probe 个数、位宽、采样时钟
- 插入 `VIO`
- 设计侧 `mark_debug` 回退策略
- 以 `ChipWatcher_0.xml`、`ChipWatcher_0.sv` 作为本 skill 的主交付

如果当前工程还没有调试资源，这不是本 skill 直接补代码的场景，应回退联动 `anlogic-code-design`。

## 输入

- 当前工程目录
- 已有代码设计或调试设计交付
- 已有调试信号表或 RTL 中的调试资源
- `bitstream / pr.db / compiled.cwc / compiled.bit` 等现成产物
- 是否已下载
- 是否连接板卡
- 最近一次 run/log/board 证据

## 联动规则

- 缺调试资源：
  - 回退联动 `anlogic-code-design`
- 缺下载动作：
  - 联动 `anlogic-download`
- 只在下载完成后由本 skill 接回：
  - `setup_debugger`
  - `config_chipwatcher`
  - `report_cwc_status`
  - 触发设计
  - 抓波形
  - 保存波形
  - 分析与总结

## 默认主流程

1. 读取代码设计或调试设计交付
2. 核对当前在线调试产物是否齐全
3. 联动 `anlogic-download` 完成下载
4. 执行 `setup_debugger`、`config_chipwatcher`
5. 设计触发条件
6. 抓取波形并保存
7. 分析波形并输出结论

## 在线调试 readiness gate

只有当以下条件都成立，才能声称“已进入在线抓波形状态”：

- `compiled.cwc` 存在
- `compiled.bit` 存在
- `setup_debugger` 已执行
- `config_chipwatcher` 已执行
- `report_cwc_status` 能看到 watcher 实例

## 触发与抓取规则

- 先根据已有设计理解信号含义
- 第一轮优先抓基础控制信号：
  - `reset`
  - `enable`
  - `ready / busy / done / error`
  - `clock alive`
- 基础链路通后，再抓业务总线
- 如果触发没命中，优先判断：
  - 触发条件是否过严
  - 信号是否根本没有跳变
  - ChipWatcher 是否真正加载
  - 板级行为是否与设计预期不一致

## 输出要求

必须输出固定波形报告，至少包含：

- 本次抓取的信号列表
- 每组 probe 的位宽与时钟域
- 使用的触发条件
- 是否真正进入在线抓取状态
- 波形文件保存位置
- 波形结论
- 失败层级：
  - 调试资源未设计
  - 调试产物未生成
  - 下载未完成
  - ChipWatcher 未加载
  - 触发未命中
  - 板级现象与设计不一致
- 固定 summary 字段：
  - `current_stage`
  - `goal`
  - `confirmed_constraints`
  - `artifacts`
  - `decision`
  - `blocking_reason`
  - `next_action`

## 参考知识

- `./references/debug-tool-usage-map.md`
- `./references/debug-playbook.md`
- `./references/td-board-debug-driver.tcl`

## 注意事项

- 本 skill 的成功标准是“下载后成功抓到并保存波形，并能输出结论”
- 不是“把调试资源设计进去”
- 如果只有 wrapper 存在、没有 `compiled.cwc` / `compiled.bit`，不能声称在线抓波形已经 ready
