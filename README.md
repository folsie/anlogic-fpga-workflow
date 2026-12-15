# anlogic-fpga-workflow

这是一个面向安路 FPGA S0-S8 交付流程的 skill 集合，用于组织需求分析、RTL、testbench、ModelSim、TD 工程、综合、布局布线、bitstream、下载和板级调试，并明确各阶段的输入、输出与放行边界。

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

仓库同时提供一个可选的本地 STDIO MCP 接口，让 MCP Host 枚举和读取这 11 个 Skills 及其附件。接口只有读取能力，并使用固定目录、文件类型白名单和路径越界检查。

安装、启动和 Codex 配置见 [mcp_server/README.md](mcp_server/README.md)。MCP 接口不会替代 Skills；它只是仓库内容的另一种访问方式。

## License

MIT
