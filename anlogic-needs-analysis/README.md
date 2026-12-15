# anlogic-needs-analysis

## 作用

安路 FPGA 需求分析 skill，负责把需求推进到工程输入级，并判断何时可以进入 RTL 设计阶段。

## 什么时候用

- 需要先做型号筛选和资源/接口分析
- 需要先确认模块划分、逻辑框架和数据流
- 需要先判断是否已经拆到信号与关键时序级别

## 下游 skill

- `anlogic-code-design`
- `anlogic-project-creation`

需要独立时序或数值基线时，可以先增加参考模型；它不是基础公开流程的强制依赖。
