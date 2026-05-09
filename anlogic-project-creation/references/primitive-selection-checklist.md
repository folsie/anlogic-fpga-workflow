# Primitive 与 Wrapper 选择检查项

## 选择顺序

1. 同器件同功能样例
2. 同器件不同功能样例
3. 同 family 的 TD 生成 wrapper
4. 同 family 的已验证 primitive 用法
5. 同 family 的 Libraries Guide 与 `knowledge/device/libraries/anlogic-family-libraries-overview.md`
6. TD Language Template
7. 仍无证据时，明确列出假设并提示需要 TD 生成或进一步核实

## 当前仓库已知样例

- PH1P35MBG484：`PH1P_LOGIC_BUFG`、`PH1P_PHY_PLL_V2`、`ph1p_phy_pll_wrapper_364b83da5ec3`
- PH1A100SFG676：`PH1_PHY_GSR`、`PH1_PHY_GCLK`、`PH1_PHY_CONFIG`、`PH1_PHY_PLL`、`PH1_PHY_ERAM`、`PH1_PHY_FIFOCTRL`、`PH1_PHY_FIFOCONTROLLER`、`PH1_PHY_PCIE`
- PH1A400SFG900：`PH1_PHY_PCIE_V2`、`PH1_PHY_SERDES_DUAL_V2`、`PH1_PHY_CONFIG_V2`、`PH1_LOGIC_DRAM`

## 风险提示

- PH1A 系列在当前仓库中已同时出现 `PH1_PHY_PCIE`、`PH1_PHY_PCIE_V2`、`PH1_PHY_PCIE_V3`，不要机械替换版本号。
- PH1P 工程不要直接沿用旧 family 的 PLL 原语名，优先参考同器件 TD 生成 wrapper。
- PH1A、PH1P、EF3 这类 family 的 guide 已出现多个 `_V2` 原语名；文档能证明“存在这一代”，不能证明“当前工程就该用这一代”。
- PH2A、PH1P 的高速时钟与 delay 原语通常与约束和 bank 类型强耦合，不要只看 primitive 名就贸然实例化。
- 若缺少 wrapper、库映射或日志证据，不要把 primitive 名字当作已验证结论。

## 输出时必须写清

- 选用了哪个 primitive 或 wrapper
- 证据来自哪个同器件工程、TD 生成结果或日志
- 若只是候选而非已验证，必须明确标成假设
- 这个选择是否影响后续仿真、综合或 bitgen 放行
