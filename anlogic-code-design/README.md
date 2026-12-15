# anlogic-code-design

## 作用

`anlogic-code-design` 是安路 FPGA RTL 设计资料与代码设计 skill。

它以默认规则为入口，但仍保留步骤分册、总表索引和编码参考，目标是支持真正的 RTL 编写与交付，而不是只回答几条默认约束。

## 怎么看

先看默认规则：

- [references/design-default-rules.md](references/design-default-rules.md)

再按任务进入对应总表或步骤分册：

- [references/design-workflow-index.md](references/design-workflow-index.md)
- [步骤 1：Verilog 编程与设计步骤](references/design-step-01-programming-workflow.md)
- [步骤 2：顶层文件与信号定义](references/design-step-02-top-signals.md)
- [步骤 3：单端 IO / LVDS 设置确认](references/design-step-03-io-and-lvds.md)
- [步骤 4：MIPI / DDR / SerDes 分流与设置确认](references/design-step-04-high-speed-interfaces.md)
- [步骤 5：primitive / IP / wrapper 选型与交付归档](references/design-step-05-resource-selection-and-handoff.md)

## 常用参考

- [references/io-single-ended-summary.md](references/io-single-ended-summary.md)
- [references/io-differential-summary.md](references/io-differential-summary.md)
- [references/high-speed-interface-rules.md](references/high-speed-interface-rules.md)
- [references/primitive-index.md](references/primitive-index.md)
- [references/ip-index.md](references/ip-index.md)
- [references/rtl-style-guide.md](references/rtl-style-guide.md)
- [references/primitive-interface-guidelines.md](references/primitive-interface-guidelines.md)
- [references/rtl-init-defaults.md](references/rtl-init-defaults.md)
- [references/handoff-to-testbench-template.md](references/handoff-to-testbench-template.md)
- [references/td-project-command-map.md](references/td-project-command-map.md)
