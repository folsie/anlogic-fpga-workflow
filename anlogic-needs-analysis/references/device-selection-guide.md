# 器件选择指南

本文件直接基于 `D:\work\TD\6.2.1\arch\device_resource\device_resource.csv` 整理，用于把需求约束转换成可执行的器件筛选步骤。

## 字段释义

- `Family`：器件家族，如 `dr1`、`ef2`、`ef3`、`eg4`、`ph1`、`ph2`、`sf1`、`sf2`
- `Device`：具体型号
- `User IOs`：可用用户 IO 数
- `LUTs` / `DFFs`：基础逻辑规模
- `DSPs`：乘加或算法加速资源
- `PLLs`：时钟产生与整形能力
- `ERAMs(Kbits)` / `DRAMs(Kbits)` / `URAMs(Kbits)`：片上存储资源
- `Serdes Lanes`：高速串行 lane 数
- `PCIE`：PCIe 硬核支持数量
- `Hard Cores`：硬核或固化功能入口
- `SIP`：片上或封装内集成资源

## 筛选顺序

### 1. 先按硬接口 / 硬核约束筛

以下需求优先决定 family / device 候选范围：

- PCIe：优先筛 `PCIE > 0`
- SerDes：优先筛 `Serdes Lanes` 不为 `-`
- MIPI / MIPI DPHY / DSI：优先筛 `Hard Cores` 中显式带 `MIPI`、`MIPI_DPHY`、`DSI`
- MCU / RISCv / M3：优先筛 `Hard Cores` 中显式带 `MCU`、`RISCv`、`M3`
- 视频与显示相关：优先筛 `DSC Decoder`、`DSC encoder`、`SCALER`
- 板级监测或模拟资源：优先筛 `ADC`、`TS`、`TVS`、`AST`、`PVT`
- 外部存储依赖：优先筛 `SIP` 中显式带 `PSRAM`、`SDRAM`、`DDR1 SDRAM`、`Flash`

### 2. 再按 IO / package 约束筛

器件候选缩小后，再核对：

- `User IOs` 是否足够
- 是否需要更大封装才能容纳接口和 bank 分布
- 是否已有板卡/package 前提

### 3. 再按资源预算筛

最后再看容量是否够用：

- `LUTs` / `DFFs`：控制、状态机、协议适配、普通逻辑
- `DSPs`：滤波、矩阵、乘加、像素/信号处理
- `PLLs`：多时钟域、视频/高速接口、源同步恢复
- `ERAMs` / `DRAMs` / `URAMs`：缓存、FIFO、行缓冲、帧缓存、查找表

## family 级快速判断

### `dr1`

- 适合：中高资源、带 `ADC` / `TS`、部分 MIPI 接收需求
- 特征：
  - 逻辑与 DSP 资源明显高于 `ef*` / `eg4`
  - 某些型号带 `MIPI_DPHY RX Only *2`
- 适合做：需要一定资源规模、但不要求 PCIe / SerDes 的图像接收或控制类设计

### `ef2` / `ef3` / `ef4`

- 适合：资源较小、低成本、带基础 Flash 的设计
- 特征：
  - 多型号带 `4Mb Flash` 或 `8Mb Flash`
  - 少数带 `M3*1`
  - 整体不适合作为 PCIe / SerDes 主平台

### `eg4`

- 适合：中等逻辑规模、基础 ADC、部分板载 SDRAM / DDR1 SDRAM SIP 场景
- 特征：
  - 逻辑规模中等
  - 某些型号带 `64Mb SDR SDRAM` 或 `128Mb DDR1 SDRAM`

### `ph1`

- 适合：更高资源、更丰富高速接口、更强时钟/硬核能力
- 特征：
  - 多型号带 `PCIE=1`
  - 部分型号带 `Serdes Lanes=4/8/16`
  - 多型号带 `MIPI DPHY`、`MCU`、`HPIO`
- 优先用于：
  - PCIe
  - SerDes
  - MIPI
  - 更高 DSP / RAM / PLL 预算设计

### `ph2`

- 适合：最高一档高速接口与资源能力场景
- 特征：
  - `PCIE=2`
  - `Serdes Lanes=16/20`
  - `URAM` 资源显著增加
- 优先用于：高带宽、高速串行、多 PCIe、重算法设计

### `sf1` / `sf2`

- 适合：显示、DSI、PSRAM Controller、RISCv、DSC 等特定 SoC / 显示侧场景
- 特征：
  - `DSI`
  - `RISCv`
  - `PSRAM Controller`
  - `DSC Decoder` / `DSC encoder`
  - `SCALER`

## 特殊资源表达如何解释

- `MIPI_DPHY RX Only *2`
  - 表示仅接收侧能力，不能默认当成双向 MIPI
- `MIPI DPHY*2` / `MIPI*2`
  - 表示存在 MIPI 相关硬核能力，但仍需结合后续设计确认是直连原语、wrapper 还是 TD IP
- `DSI*2`
  - 更偏显示链路场景
- `ADC*1` / `TS*1` / `TVS*1` / `AST*2` / `PVT*2`
  - 表示片上监测、测试或模拟辅助能力，不应误当普通逻辑资源
- `M3*1` / `MCU` / `RISCv*1`
  - 表示片上控制核相关能力，应在系统架构阶段决定是否使用
- `HPIO Num*150`
  - 表示高速 IO 资源规模，需要在接口规划和 bank 分配阶段重点关注
- `Mem 512Mb` / `Mem 1Gb` / `32Mb PSRAM*2` / `64Mb SDR SDRAM`
  - 表示外部存储或 SIP 资源候选，不等于可以省略控制器与时序规划

## 输出策略

### 信息不足时

输出：

- 1-3 个候选型号
- 每个候选的筛选理由
- 还缺哪些条件才能定唯一器件

### 信息足够时

输出：

- 唯一推荐器件型号
- 为什么它比其他候选更合适
- 哪些资源已经接近边界

## 典型判断顺序

1. 先问是否必须 PCIe / SerDes / MIPI / DSI / MCU / RISCv / SIP
2. 再问 IO 数、package、板卡限制
3. 再估算 LUT / DFF / DSP / PLL / RAM
4. 最后在候选中比较余量与风险
