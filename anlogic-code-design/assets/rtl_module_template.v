// ============================================================
// Filename    : module_name.v
// Module Name : module_name
// Engineer    : Your Name
// Create Date : YYYY-MM-DD
// Description : Conservative Verilog-2001 RTL module template
//
// Revision History:
//   v1.0 - YYYY-MM-DD - Initial release
// ============================================================

module module_name #(
    parameter integer DATA_WIDTH = 8
) (
    input  wire                  i_clk,
    input  wire                  i_rst_n,
    input  wire                  i_data_valid,
    input  wire [DATA_WIDTH-1:0] i_data,
    output wire                  o_data_valid,
    output wire [DATA_WIDTH-1:0] o_data
);

reg [DATA_WIDTH-1:0] data_r;               // 暂存输入数据
reg                  data_valid_r;         // 暂存输入有效标记
reg [DATA_WIDTH-1:0] output_data_r;        // 对外输出的数据
reg                  output_data_valid_r;  // 对外输出有效标记

assign o_data_valid = output_data_valid_r;
assign o_data = output_data_r;

initial begin
    data_r = {DATA_WIDTH{1'b0}};
    data_valid_r = 1'b0;
    output_data_r = {DATA_WIDTH{1'b0}};
    output_data_valid_r = 1'b0;
end

always @(posedge i_clk or negedge i_rst_n)
    begin
        if (i_rst_n==1'b0)
            data_r <= {DATA_WIDTH{1'b0}};
        else
            data_r <= i_data;
    end

always @(posedge i_clk or negedge i_rst_n)
    begin
        if (i_rst_n==1'b0)
            data_valid_r <= 1'b0;
        else
            data_valid_r <= i_data_valid;
    end

always @(posedge i_clk or negedge i_rst_n)
    begin
        if (i_rst_n==1'b0)
            output_data_r <= {DATA_WIDTH{1'b0}};
        else
            output_data_r <= data_r;
    end

always @(posedge i_clk or negedge i_rst_n)
    begin
        if (i_rst_n==1'b0)
            output_data_valid_r <= 1'b0;
        else
            output_data_valid_r <= data_valid_r;
    end

endmodule
