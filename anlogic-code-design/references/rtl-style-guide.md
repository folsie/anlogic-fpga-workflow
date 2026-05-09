# RTL 代码书写规范

以下规范是 `anlogic-code-design` 的默认写法。若用户、协议、器件原语或工具链明确要求例外，应先说明原因，再偏离默认规则。

## 1. 采用有意义的命名，避免无意义缩写

信号、模块、变量名称必须具有描述性，避免 `a`、`tmp`、`data` 这类模糊名字。

```verilog
// bad
reg a;
reg tmp;
wire mem_wr;

// good
reg write_enable_r;
reg temp_fifo_data_r;
wire memory_write_enable;
```

## 2. 信号统一小写加下划线，常量统一大写加下划线

```verilog
wire data_valid;
reg read_pointer_r;
parameter DATA_WIDTH = 32;
localparam IDLE_STATE = 2'd0;
```

## 3. 低电平有效信号统一加 `_n` 后缀

```verilog
input wire i_rst_n;
input wire i_cs_n;
input wire i_rd_n;
```

## 4. 寄存器建议加 `_r` 后缀，打拍信号用 `_r1` / `_r2`

```verilog
reg dout_en_r;
reg dout_en_r1;
reg dout_en_r2;
```

## 5. 输入输出信号统一加 `i_` / `o_` 前缀

```verilog
module uart_tx (
    input  wire       i_clk,
    input  wire       i_rst_n,
    input  wire       i_tx_data_valid,
    input  wire [7:0] i_tx_data,
    output wire       o_tx_busy,
    output wire       o_tx_done
);
```

## 6. 使用空格缩进，禁用 Tab

统一使用空格缩进，推荐 4 个空格。

## 7. 运算符两侧添加空格

```verilog
if ((my_signal == 1'b0) && (my_bus[3:0] == 4'd5)) begin
    assign_result = operand_a + operand_b;
end
```

## 8. 每个模块独立一个文件，文件放在 `src/`，文件名与模块名对应

- 所有工程 `.v` 文件统一放在 `src/`
- 一个 `.v` 文件只放一个主模块
- 文件名与模块名保持一致或高度对应
- 不同模块通过前缀或功能后缀区分，例如 `uart_tx.v`、`uart_rx.v`、`fifo_async.v`

```verilog
// file: src/uart_tx.v
module uart_tx (
    input  wire i_clk,
    input  wire i_rst_n,
    output wire o_tx
);
```

## 9. `always` 与敏感列表之间加空格，敏感列表风格统一

```verilog
always @(posedge i_clk or negedge i_rst_n) begin
    ...
end
```

## 10. 即使只有一条语句也使用 `begin/end`

```verilog
if (data_valid) begin
    data_out_r <= data_in;
end
```

## 11. 时序逻辑使用非阻塞赋值，组合逻辑使用阻塞赋值

```verilog
always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        q_r <= 1'b0;
    end else begin
        q_r <= d;
    end
end

always @(*) begin
    y = a & b;
end
```

## 12. 组合逻辑必须覆盖所有输入分支，避免锁存器

```verilog
always @(*) begin
    if (sel) begin
        out_data = in_a;
    end else begin
        out_data = in_b;
    end
end
```

```verilog
always @(*) begin
    case (state_r)
        2'b00: out_data = in_a;
        2'b01: out_data = in_b;
        default: out_data = '0;
    endcase
end
```

## 13. 所有寄存器必须明确指定复位值，默认初始化值为 `0`

这是本项目的硬规则。若需求未指定其他值，则复位值和默认初始化值都取 `0`。

```verilog
reg [7:0] data_out_r;

initial begin
    data_out_r = 8'd0;
end

always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        data_out_r <= 8'd0;
    end else begin
        data_out_r <= i_data_in;
    end
end
```

## 14. 使用 `parameter` / `localparam` 参数化设计，避免硬编码

```verilog
module fifo_sync #(
    parameter DATA_WIDTH = 8,
    parameter FIFO_DEPTH = 16
) (
    input  wire [DATA_WIDTH-1:0] i_data,
    output wire [DATA_WIDTH-1:0] o_data
);
```

## 15. 模块端口声明使用 ANSI 风格，一行一个端口

注册输出不要直接声明为 `output reg`，统一使用内部 `_r` 寄存器保存，再通过 `assign` 连接到 `o_*` 输出端口。

```verilog
module uart_rx (
    input  wire       i_clk,
    input  wire       i_rst_n,
    input  wire       i_rx,
    output wire [7:0] o_rx_data,
    output wire       o_rx_valid
);

reg [7:0] rx_data_r;
reg       rx_valid_r;

assign o_rx_data = rx_data_r;
assign o_rx_valid = rx_valid_r;
```

## 16. 复位优先采用“异步拉低、同步释放”或全同步复位

默认不要把纯异步复位直接散到所有业务逻辑。推荐先同步再使用。

```verilog
reg rst_sync_r1;
reg rst_sync_r2;

initial begin
    rst_sync_r1 = 1'b0;
    rst_sync_r2 = 1'b0;
end

always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        rst_sync_r1 <= 1'b0;
    end else begin
        rst_sync_r1 <= 1'b1;
    end
end

always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        rst_sync_r2 <= 1'b0;
    end else begin
        rst_sync_r2 <= rst_sync_r1;
    end
end
```

## 17. 跨时钟域单比特信号必须至少两级同步

```verilog
reg sync_reg_r1;
reg sync_reg_r2;

initial begin
    sync_reg_r1 = 1'b0;
    sync_reg_r2 = 1'b0;
end

always @(posedge i_clk_dst or negedge i_rst_n) begin
    if (!i_rst_n) begin
        sync_reg_r1 <= 1'b0;
    end else begin
        sync_reg_r1 <= async_signal;
    end
end

always @(posedge i_clk_dst or negedge i_rst_n) begin
    if (!i_rst_n) begin
        sync_reg_r2 <= 1'b0;
    end else begin
        sync_reg_r2 <= sync_reg_r1;
    end
end
```

## 18. 顶层模块只做互联，不堆业务逻辑

- 顶层主要负责例化、连接和少量必要映射
- 复杂逻辑放到子模块
- 复杂 primitive 连接优先封装成 wrapper

## 19. 状态机优先采用三段式写法

```verilog
localparam IDLE = 2'd0;
localparam WORK = 2'd1;
localparam DONE = 2'd2;

reg [1:0] current_state_r;
reg [1:0] next_state_r;
reg       out_valid_r;

initial begin
    current_state_r = IDLE;
    next_state_r = IDLE;
    out_valid_r = 1'b0;
end

always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        current_state_r <= IDLE;
    end else begin
        current_state_r <= next_state_r;
    end
end

always @(*) begin
    case (current_state_r)
        IDLE: begin
            if (i_start) begin
                next_state_r = WORK;
            end else begin
                next_state_r = IDLE;
            end
        end
        WORK: begin
            if (i_done) begin
                next_state_r = DONE;
            end else begin
                next_state_r = WORK;
            end
        end
        DONE: begin
            next_state_r = IDLE;
        end
        default: begin
            next_state_r = IDLE;
        end
    endcase
end

always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        out_valid_r <= 1'b0;
    end else begin
        case (current_state_r)
            IDLE: begin
                out_valid_r <= 1'b0;
            end
            WORK: begin
                out_valid_r <= 1'b0;
            end
            DONE: begin
                out_valid_r <= 1'b1;
            end
            default: begin
                out_valid_r <= 1'b0;
            end
        endcase
    end
end
```

## 20. 每个源文件必须包含标准文件头

```verilog
// ============================================================
// Filename    : uart_tx.v
// Module Name : uart_tx
// Engineer    : Your Name
// Create Date : 2026-04-28
// Description : UART transmit module
//
// Revision History:
//   v1.0 - 2026-04-28 - Initial release
// ============================================================
```

## 项目附加硬规则

除了上面 20 条，本项目额外固定以下口径：

1. 每个寄存器默认放在独立的 `always` 块中控制。
2. 一个 `always` 块只保留一组主 `begin/end`。
3. 工程 RTL 不允许混入不可综合结构，尤其不要把 `function`、`task`、`fork/join`、`wait`、`force/release`、`#delay` 写进交付工程代码。
4. 仿真专用辅助逻辑应放入 testbench，不应放在工程 `src/` RTL 中。
