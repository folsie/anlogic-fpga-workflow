# RTL 寄存器默认初始化规则

## 默认规则

1. 新写或重构 RTL 时，所有寄存器必须显式初始化。
2. 用户未单独指定时，默认初始化值一律为 `0`。
3. 若项目约定采用 `initial` 初始化，则 `initial` 值必须与复位后的目标值一致。
4. 所有寄存器默认放在独立的 `always` 块中进行控制。
5. 一个 `always` 块只保留一组主 `begin/end`。

## 推荐写法

```verilog
reg        data_valid_r;
reg [7:0]  state_r;
reg [15:0] counter_r;

initial begin
    data_valid_r = 1'b0;
    state_r = 8'd0;
    counter_r = 16'd0;
end

always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        data_valid_r <= 1'b0;
    end else begin
        data_valid_r <= next_data_valid;
    end
end

always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        state_r <= 8'd0;
    end else begin
        state_r <= next_state;
    end
end

always @(posedge i_clk or negedge i_rst_n) begin
    if (!i_rst_n) begin
        counter_r <= 16'd0;
    end else begin
        counter_r <= counter_r + 1'b1;
    end
end
```

## 适用场景

- 新模块开发
- 旧模块重构
- 需要让仿真初态更确定
- 需要减少上电不定态引起的联调歧义

## 一致性要求

- 若模块同时有 reset 分支，`initial` 赋值应与 reset 后目标值一致
- 若 reset 后不是 `0`，则以明确协议或功能需求为准
- 若用户明确指定其他初始值，应以用户要求覆盖默认值
- 若采用“一寄存器一 always”，仍需保证寄存器间时序关系与原始设计意图一致

## 例外情况

- 厂商 primitive 或加密 IP 包装
- 综合器对某些数组或存储器初始化支持受限
- 需要通过外部加载文件初始化 RAM / ROM
- 状态机多个寄存器必须同步转移且机械拆分会明显降低可读性

这些情况允许例外，但必须在设计说明中写清楚原因，不能默默偏离默认规则。
