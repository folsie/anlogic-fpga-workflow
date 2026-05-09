# Family Libraries Guide 到工程创建的映射

## 目的

当当前工作区缺少同器件样例时，用归档的 family Libraries Guide 作为较弱证据，帮助判断 primitive 类别、命名代际和是否值得优先让 TD 生成 wrapper。

## 证据优先级

1. 同器件同功能工程
2. 同器件不同功能工程
3. 同 family 的 TD 生成 wrapper
4. 同 family 的已验证 primitive / 仿真 / 工具日志
5. `knowledge/device/libraries/` 中的 family guide
6. TD Language Template

文档证据只能回答“这个 family 大概率有哪些 primitive 类别和命名代际”，不能直接等价为“当前工程已经验证可用”。

## 当前 family 指引

### EG4 / EF2

- 适合用途：老工程迁移时快速确认基础存储、DDR、时钟缓冲 primitive 是否存在。
- 关键词：`RAMFIFO`、`FIFO`、`DRAM`、`BRAM`、`BUFG`、`BUFIO`

### EF3 / EF4

- 适合用途：判断 `_V2` 代际是否已经出现，以及片上时钟/分频类 primitive 是否需要按新命名处理。
- 关键词：`BUFGMUX_V2`、`MBOOT_V2`、`DNA_V2`、`SEQ_DIV`、`OSC`、`OSCDIV`

### PH1A / DR1

- 适合用途：确认 PH1/DR1 family 的 ERAM、RAMFIFO、ECC、DNA、时钟 PHY primitive 是否在当前代际出现。
- 关键词：`ERAM`、`RAMFIFO`、`ECC_V2`、`DNA_V2`、`LCLK_V2`、`GCLK_V2`、`MLCLK_V2`
- 风险：PH1A 家族内已经存在多个 primitive 版本并存，不能按名字相似直接替换。

### DR1 细分选择点

- PLL：优先看 `DR1_PHY_PLL`，涉及动态相位、spread spectrum、输出使能或 derive clocks 时，不直接手写参数表，优先找 TD wrapper 或模板。
- clock backbone：
	- 全局/切换：`DR1_PHY_GCLK`
	- 局部与分频：`DR1_PHY_LCLK`
	- 邻区分发：`DR1_PHY_MLCLK`
	- IO 高速链路：`DR1_PHY_IOCLK`
	- 片内振荡分频：`DR1_PHY_OSCDIV`
- IO delay：`DR1_LOGIC_DYNAMIC_IDELAY`
- 风险：`LCLK` 的 3.5 分频、`GCLK` 的 glitchless 切换、`IOCLK/MLCLK` 的时钟域边界，都应联动 timing 约束一起判断。

### PH1P

- 适合用途：先看器件支持矩阵，再决定是否继续寻找 PH1P35/PH1P50/PH1P100 的同器件样例。
- 关键词：`PLL_V2`、`DSP*`、`DEVICE_VERSION`、`DUALBOOT`、`CLOCK_ALIGNER`、`SERDES`、动态 `IDELAY/ODELAY`
- 风险：PH1P 的高速 IO、SERDES、PLL、DSP 结构比旧 family 复杂，优先让 TD 生成 wrapper，再根据需要做外层封装。

### PH1P 细分选择点

- PLL：`PH1P_PHY_PLL`、`PH1P_PHY_PLL_V2`
- clock backbone：`PH1P_PHY_GCLK`、`PH1P_PHY_LCLK`、`PH1P_PHY_MLCLK`、`PH1P_PHY_SCLK`、`PH1P_PHY_HCLK`、`PH1P_PHY_IOCLK`、`PH1P_PHY_CLOCK_ALIGNER`
- SERDES / DDR：`PH1P_LOGIC_HR_ISERDES`、`PH1P_LOGIC_HR_OSERDES`、HR/HD `IDDR/ODDR`
- IO delay：`PH1P_LOGIC_DYNAMIC_HR_IDELAY`、`PH1P_LOGIC_DYNAMIC_HR_ODELAY`、`PH1P_LOGIC_DYNAMIC_HD_IDELAY`、`PH1P_LOGIC_DYNAMIC_HD_ODELAY`
- 选择规则：
	- 先分清 HR bank 还是 HD bank
	- 再查器件支持矩阵是否覆盖 PH1P35/50/100
	- 再决定是否能使用 cascade、SERDES ratio、PLL_V2
- 风险：PH1P100 不支持部分 cascade 形态；SERDES、CLOCK_ALIGNER、PLL_V2 这类对象优先落到 TD 生成 wrapper。

### PH2A

- 适合用途：高速时钟树、HXT、HD/HP IO、delay 原语前期评估。
- 关键词：`BUFG_CE`、`BUFG_DIV`、`BUFG_CTRL`、`HXT`、`HD_IDDR`、`DYNAMIC_HD_IDELAY`
- 风险：这类 primitive 往往与约束、bank 类型和时钟路径耦合紧，不适合脱离 timing/reference 单独回答。

### PH2A 细分选择点

- PLL / DPLL：`PH2_PHY_PLL`、`PH2_PHY_DPLL`
- clock backbone：`PH2_LOGIC_BUFG`、`PH2_LOGIC_BUFG_CE`、`PH2_LOGIC_BUFG_CE_DIV`、`PH2_LOGIC_BUFG_CTRL`、`PH2_LOGIC_BUFG_MUX`、`PH2_LOGIC_BUFG_HXT`
- SERDES / DDR：HD `IDDR/ODDR/IDDRX2/ODDRX2`、HP `IDDR/ODDR`、`PH2_LOGIC_HP_ISERDES`、`PH2_LOGIC_HP_OSERDES`
- IO delay：`PH2_LOGIC_DYNAMIC_HD_IDELAY`、`PH2_LOGIC_DYNAMIC_HD_ODELAY`，以及 HP SERDES 自带 delay 配置
- 选择规则：
	- 先判断是时钟树问题、HP/HD IO 问题还是 HXT/DPLL 问题
	- 再确认目标器件是否为 VERSION2，决定 `BUFG_HXT` 的动态分频能力
	- 对 glitchless 切换和 mux 控制，默认补 timing 审查，不只回答 primitive 名称

## 与 TD 总手册的配合方式

- 需要 GUI 或菜单路径时，查 `knowledge/td/TD_User_Guide_V6.2.notes.md`
- 需要 family primitive 范围时，查 `knowledge/device/libraries/anlogic-family-libraries-overview.md`
- 需要最终例化模板时，再查 TD Language Template 或让 TD 生成 wrapper
