# 公开 Skills MCP 接口

这个 MCP 服务只读访问本仓库内白名单中的 11 个脱敏 Skills。它不会读取外部目录、环境变量指定的数据源、数据库或作者本地的完整版 Skills。

## 环境

- Python 3.11+
- MCP Python SDK 2.x

```powershell
python -m pip install -r mcp_server\requirements.txt
```

## 启动

STDIO 是默认传输方式，由 MCP Host 启动服务：

```powershell
python mcp_server\server.py
```

直接运行后没有普通终端输出是正常现象，服务正在等待 Host 通过 STDIO 连接。

## Codex 配置示例

将下面内容加入 Codex 的 `config.toml`，并把占位符替换成实际绝对路径：

```toml
[mcp_servers.anlogic_public]
command = "<PYTHON_EXE>"
args = ["<REPO_ROOT>\\mcp_server\\server.py"]
cwd = "<REPO_ROOT>"
```

配置后可用 `codex mcp list` 检查服务是否已登记。

## 工具

| 工具 | 作用 |
| --- | --- |
| `list_skills` | 列出公开快照中的 11 个 Skills |
| `get_skill` | 读取指定 Skill 的 `SKILL.md` |
| `list_skill_files` | 列出指定 Skill 内可公开读取的文本文件 |
| `read_skill_file` | 读取指定 Skill 内的参考文档、模板或脚本 |

服务使用固定 Skill 白名单、文本扩展名白名单、路径越界检查和单文件大小限制。它没有写文件、执行 TD/ModelSim、下载或读取私有知识的能力。
