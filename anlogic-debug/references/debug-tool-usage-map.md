# Debug Tool Usage Map

## ChipWatcher

- 适合：
  - 在线波形采样
  - 内部信号观察
  - 下载后的板级调试观测
- 设计侧责任 skill：
  - `anlogic-code-design`
- 在线执行责任 skill：
  - `anlogic-debug`
- 默认路线：
  - 由 `anlogic-code-design` 负责显式 `ChipWatcher` IP 例化
  - 下载后由 `anlogic-debug` 执行 `setup_debugger` 与 `config_chipwatcher`
- 备用路线：
  - `mark_debug`

## VIO

- 适合：
  - 在线控制与交互式探针
- 设计侧责任 skill：
  - `anlogic-code-design`
- 在线执行责任 skill：
  - `anlogic-debug`
- 当前状态：
  - 作为第二调试资源预留
  - 若任务明确要求 `VIO`，先由 `anlogic-code-design` 负责插入与交付，再由 `anlogic-debug` 负责在线执行部分

## Chip Viewer

- 适合：
  - 物理布局布线可视化
  - 走线观察
  - 区域约束
  - ECO
  - 反看 ADC / placement 现象
- 默认责任 skill：
  - `anlogic-place-route`

## BitWizard / BitWriter / ChipLinker / SVF / AJE

- 适合：
  - 下载
  - Flash
  - 链接与编程模式
- 默认责任 skill：
  - `anlogic-download`
- 如果目标是“下载后抓波形”：
  - 由 `anlogic-debug` 主导任务闭环
  - 下载动作本身联动 `anlogic-download`
