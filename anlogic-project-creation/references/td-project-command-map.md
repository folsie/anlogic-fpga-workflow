# TD 工程命令与阶段映射

当任务目标是“在仿真通过后创建 TD 工程、选器件、纳入文件与约束”时，优先由 `anlogic-project-creation` 使用这张映射表区分工程建立层与后续实现层。

## 工程建立层

- `create_project`
- `import_device`
- `add_files`
- `add_dir`
- `add_include_dir`
- `top_module`

这一层回答的是“工程如何被组织”，不是“综合或布局布线是否已通过”。

## run 管理层

- `create_run`
- `launch_runs`
- `wait_run`
- `open_run` / `close_run`
- `reset_runs`
- `save_design`

这一层只说明 TD 调度动作，不说明实现已经健康。

## 设计导入层

- `read_hdl`
- `read_adc`
- `read_ip_adc`
- `read_sdc`
- `import_db`
- `export_db`

这一层负责把已验证的 RTL、约束和数据库纳入工程。

## 使用建议

1. 用户问建工程、选器件、纳入文件时，优先回答工程建立层
2. 用户问综合为何失败时，切到 `anlogic-synthesis`
3. 不要把 `launch_runs` 成功当成综合、布局布线或 bitgen 成功
