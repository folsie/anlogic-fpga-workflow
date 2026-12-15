# TD 工程命令与阶段映射

当用户问“建工程、选器件、加文件、开始综合、开始布局布线”这些动作分别属于哪一层时，先用这张映射表区分：哪些命令属于工程 / run 管理层，哪些命令属于真正的实现内核。

## 工程建立层

- `create_project`：建立工程
- `import_device`：选择器件数据库、封装、速度等级
- `add_files`：加入 HDL、约束或其他源文件
- `add_dir`：批量加入目录
- `add_include_dir`：加入 include 路径
- `top_module`：指定顶层

这一层回答的是“工程长什么样”，不是“综合或布局布线已经做完了什么”。

## run 管理层

- `create_run`：定义 run
- `launch_runs`：启动 run
- `wait_run`：等待 run 结束
- `open_run` / `close_run`：切换 run 上下文
- `reset_runs`：清空 run 结果后重跑
- `save_design`：保存工程状态
- `save_best_bits`：汇总最佳 bit 结果

这一层回答的是“TD 调度了什么流程”，不是“实现内核具体如何优化”。

## 设计导入层

- `read_hdl`
- `read_adc`
- `read_ip_adc`
- `read_sdc`
- `clear_adc`
- `clear_sdc`
- `import_db`
- `export_db`

这一层负责把 RTL、约束和数据库送进各阶段。

## 实现内核层

- 综合：`elaborate`、`optimize_rtl`、`optimize_gate`、`legalize_phy_inst`
- 物理实现：`place`、`route`、`phys_opt`、`fix_hold`
- bitstream：`bitgen`

只有到这一层，才是在真正推进设计从 RTL 到 bit 的状态变化。

## 检查与门禁层

- `report_area`
- `report_qor`
- `report_timing_summary`
- `report_timing_exception`
- `update_timing`
- `check_timing`

这一层负责判断是否允许从一个阶段放行到下一个阶段。
