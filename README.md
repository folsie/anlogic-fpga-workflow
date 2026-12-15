# anlogic-fpga-workflow

这是一个面向安路 FPGA S0-S8 交付流程的公开 skill 快照，用于展示需求分析、RTL、testbench、ModelSim、TD 工程、综合、布局布线、bitstream、下载和板级调试之间的阶段边界。

> 本仓库是经过脱敏的历史快照，不是作者当前使用的最新版本，也不包含内部完整版能力。

## 包含的 skills

| 阶段 | Skill | 主要职责 |
| --- | --- | --- |
| 编排 | `anlogic-fpga-workflow` | 判断阶段、执行门禁、路由下一步 |
| S0 | `anlogic-needs-analysis` | 需求、器件、接口和资源约束分析 |
| S1 | `anlogic-code-design` | RTL 设计和设计交付 |
| S2 | `anlogic-testbench` | stimulus、checker 和通过判据 |
| S3 | `anlogic-modelsim` | 仿真脚本、执行和放行结论 |
| S4 | `anlogic-project-creation` | 从已验证输入创建 TD 工程 |
| S5 | `anlogic-synthesis` | 综合执行与放行判断 |
| S6 | `anlogic-place-route` | 布局布线与物理实现放行 |
| S7 | `anlogic-create-bitstream` | bitstream 生成与交付 |
| S8 | `anlogic-download` | 下载链路和下载动作判断 |
| S8 | `anlogic-debug` | 下载后的板级调试与波形观察 |

## 使用方式

1. 将需要的 skill 目录复制到本地 Codex skills 目录，或直接把本仓库作为只读参考。
2. 从 `anlogic-fpga-workflow` 开始判定当前阶段。
3. 每个阶段只消费上游已放行的工件，并输出阶段结论和下一步动作。
4. 示例中的 `<TD_ROOT>`、`<MODELSIM_ROOT>`、`<MODELSIM_LIB_ROOT>` 和 `<PROJECT_ROOT>` 必须替换为使用者自己的路径。

## MCP 只读接口

仓库同时提供一个可选的本地 STDIO MCP 接口，让 MCP Host 枚举和读取这 11 个公开 Skills 及其公开附件。接口只有读取能力，使用固定目录和文件类型白名单，不会读取仓库外的目录、作者本地完整版 Skills、数据库或历史经验。

安装、启动和 Codex 配置见 [mcp_server/README.md](mcp_server/README.md)。MCP 接口不会替代 Skills；它只是同一批公开内容的另一种访问方式。

## 可选扩展

本快照只提供基础闭环。参考模型、波形深度分析、信号对比、专门的 IP tooling 和约束 skill 可按项目需要另行接入，但不是本仓库基础流程的强制依赖。

## 明确排除

公开快照不包含：

- 数据库、知识库、非公开业务资料、业务台账和内部文档；
- `.learnings`、错误案例、功能请求、复盘和历史经验记录；
- 本机绝对路径、人员身份、项目或板卡特例；
- 日志、波形、构建输出、压缩包和其他二进制工件；
- 作者当前使用的最新或内部完整版 skill。

MCP 服务同样遵守上述排除范围，不提供外部数据目录、私有数据库或本地原始 Skills 的配置入口。

## 版本来源

技能内容以源仓库提交 `4a8a95b3c7408b51c6f0709a1bf9eed9498b9407` 为历史基线，并针对公开分享做了脱敏、路径泛化和基础闭环兼容调整。

## License

MIT
