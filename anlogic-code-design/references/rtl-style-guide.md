# RTL 代码书写规范

以下规范默认作用于 `src/` 下自写工程 RTL。厂商原语、加密文件、vendor 固定 wrapper 允许保留原格式。

## 1. 命名清晰

- 信号、模块、变量名必须有明确语义
- 避免 `tmp`、`data1`、`a` 这类弱语义名称

## 2. 普通信号统一小写加下划线

- 例如：`data_valid`
- 寄存器建议后缀 `_r`
- 打拍信号建议后缀 `_r1`、`_r2`

## 3. 输入输出统一使用 `i_` / `o_`

```verilog
input  wire       i_clk,
input  wire       i_rst_n,
output wire [7:0] o_data
```

## 4. 低有效信号统一 `_n`

- 例如：`i_rst_n`
- 例如：`i_cs_n`

## 5. 工程 RTL 统一放在 `src/`

- 一个文件只放一个主模块
- 文件名与模块名保持一致或高度对应

## 6. `top` 只做互联

- `top` 只负责实例化、连线和必要映射
- 业务状态寄存器下沉到子模块

## 7. 顶层外部 LVDS 默认只暴露 `P` 端

- `N` 端只保留在 wrapper / primitive 层

## 8. 寄存器默认显式复位到 `0`

- 若不是 `0`，必须有明确依据

## 9. 一寄存器一 `always`

- 每个寄存器默认独立放在一个 `always` 块中
- 多寄存器必须原子更新时，必须在设计说明里标记为例外

## 10. reset 判断显式写成 `signal==1'b0`

```verilog
always @(posedge i_clk or negedge i_rst_n)
    begin
        if (i_rst_n==1'b0)
            data_valid_r <= 1'b0;
        else
            data_valid_r <= next_data_valid;
    end
```

## 11. `always` 格式固定

- `always @(...)` 单独一行
- 下一行单独写 `begin`

正确示例：

```verilog
always @(posedge i_clk or negedge i_rst_n)
    begin
        if (i_rst_n==1'b0)
            cnt_r <= 8'd0;
        else
            cnt_r <= cnt_r + 1'b1;
    end
```

## 12. 单分支 `if/else` 不额外包 `begin/end`

- 单句 `if`
- 单句 `else`
- 单句 reset / 非 reset 分支

保持简洁，不额外套块。

## 13. 时序逻辑用非阻塞赋值，组合逻辑用阻塞赋值

## 14. 组合逻辑必须覆盖所有分支

- `if/else` 要完整
- `case` 必须有 `default`

## 15. 自写工程 RTL 默认不使用 `generate`

- 禁止 `generate`
- 禁止 `genvar`
- 禁止 `endgenerate`

## 16. 复杂 primitive 优先封装到 wrapper

- 时钟 primitive
- IO / DDR / SerDes / MIPI primitive
- RAM / DSP 专用资源

## 17. `wire` / `reg` 首次声明应说明用途

- 推荐在行尾加简短注释

## 18. 厂商原语和加密文件允许保留原格式

- 原语原模块
- 加密文件
- vendor 固定 wrapper

## 19. 交付前必须同时检查代码与资料

- 代码是否符合本规范
- 顶层端口表是否完整
- 资源选型是否写清楚原因和去向

## 20. 禁止 `function` / `task`

`src/` 下自写工程 RTL 禁止出现：

- `function`
- `task`

原因：

- 它们会把参数化逻辑、位宽推导和局部算法隐藏起来
- 与当前用户要求的“展开可读、结构直白”冲突

## 21. 参数化只允许的语言子集

如果必须做参数化，只允许：

- `parameter`
- `localparam`
- `case`
- 明确位宽切片
- 显式模块分层

不允许：

- `function`
- `task`
- `generate`
- 依赖复杂 helper 的位宽自动推导

## 22. 发布前 RTL 合规检查清单

发布到 S1 前，至少执行并记录：

```powershell
rg -n "\bfunction\b|\btask\b|\bgenerate\b|\bgenvar\b|\bendgenerate\b" src
rg -n "\bfor\s*\(" src
rg -n "always\s*@\(" src
```

还必须人工确认：

- 一个寄存器是否只出现在一个 `always`
- `top` 是否只做互联
- `always` 与 `begin` 格式是否一致

任一项失败，S1 不放行。
