# Chip Viewer 在物理实现阶段的用法

## 打开门槛

- `Optimize Gate` 后可看资源分布
- `Optimize Placement` 后可看实例位置和连接起点
- `Optimize Route` 后可看真实走线

## 适合的任务

- 观察资源利用率和拥塞分布
- 查看关键时序路径
- 对模块做 `Highlight` / `Cycle Highlight`
- 对实例做 `Mark`
- 管理 `Region Constraint`
- 反写 phy-only ADC
- 固定实例位置
- `Force Route`
- ECO：`Manual Placement`、`Move Inst`、`Unroute/Auto Route`、`Save to Design`

## 使用原则

- Chip Viewer 是物理实现后的观察和修正工具，不替代 `place` / `route` 主流程
- 只有在 run 对应阶段已完成后，看到的信息才具有对应阶段的完整性
- 做 ECO 前先确认当前数据库是本轮最新产物
