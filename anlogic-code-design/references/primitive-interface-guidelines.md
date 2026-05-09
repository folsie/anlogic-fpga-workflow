# Primitive 与接口规范

## Primitive 使用原则

- 优先使用最少端口、最清晰连接方式
- 能用 wrapper 固化复杂引脚，就不要把复杂 primitive 连接散到业务 RTL
- family / device 相关差异应隔离在最小封装层，不污染全局接口
- 若 primitive 需要大量配置脚、测试脚或调试脚，优先封装为单独模块后再给业务层使用

## 接口命名规范

- 输入统一使用 `i_` 前缀
- 输出统一使用 `o_` 前缀
- 低有效统一使用 `_n` 后缀
- 寄存器统一建议使用 `_r` 后缀
- 打拍信号统一使用 `_r1`、`_r2` 等后缀
- 信号名统一使用小写加下划线
- 参数与常量统一使用大写加下划线

```verilog
input  wire       i_clk;
input  wire       i_rst_n;
input  wire [7:0] i_data;
output wire       o_data_valid;
output wire [7:0] o_data;
```

## 接口定义要求

- 明确每个接口所属时钟域
- 明确复位是同步还是异步拉低同步释放
- 明确握手语义、背压行为、空闲值和初始化行为
- 明确位宽、字节序、frame / line / packet 边界
- 明确多 lane、多通道或多 buffer 的扩展方式

## 寄存器与 `always` 粒度

- 默认每个寄存器使用独立 `always` 块控制
- 单个 `always` 块不混入多组无关寄存器职责
- 若多个寄存器必须原子更新，应在设计说明中标出例外原因

## Primitive 封装建议

- 时钟相关 primitive：优先单独 wrapper，避免业务模块直接连接大量时钟脚
- IO / DDR / SerDes / MIPI / LVDS primitive：优先单独 wrapper，统一电平、复位和校准接口
- RAM / DSP primitive：优先封装成资源模块，暴露清晰的数据、地址、使能和状态接口

## 文件组织要求

- 所有工程 `.v` 文件统一位于 `src/`
- 一个文件只放一个主模块
- 文件名与模块名一致或高度对应
- 不同模块通过功能名区分，避免 `top1.v`、`temp.v`、`new_module.v` 这类弱命名

推荐示例：

- `src/video_rx_top.v`
- `src/video_rx_lane_align.v`
- `src/video_rx_fifo_async.v`
- `src/video_rx_mipi_wrapper.v`

## 可扩展性要求

- 新增通道、lane、buffer 深度时，优先通过参数和 generate 扩展
- 设备迁移时，优先只替换 wrapper / primitive 封装层
- 不要把器件差异直接硬编码进多个业务模块
