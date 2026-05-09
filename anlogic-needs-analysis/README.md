# anlogic-needs-analysis

## 作用

安路 FPGA 需求分析 skill，负责把需求推进到工程输入级，并判断何时需要先进入 `anlogic-python-signal-pre-research` 生成参考时序基线，再进入 RTL 设计阶段。

## 什么时候用

- 需要先做型号筛选和资源/接口分析
- 需要先确认模块划分、逻辑框架和数据流
- 需要先判断是否已经拆到信号与关键时序级别

## 常联动的 skill

- `anlogic-python-signal-pre-research`
- `anlogic-design`
- `anlogic-code-design`
- `anlogic-project-creation`
- `anlogic-timing-constraints`
