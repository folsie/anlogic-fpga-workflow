module module_name #(
    parameter integer DATA_WIDTH = 8
) (
    input  wire                  clk,
    input  wire                  rst_n,
    input  wire                  in_valid,
    input  wire [DATA_WIDTH-1:0] in_data,
    output reg                   out_valid,
    output reg  [DATA_WIDTH-1:0] out_data
);

reg [DATA_WIDTH-1:0] data_reg;
reg                  valid_reg;
reg [7:0]            state_reg;

initial begin
    out_valid = 1'b0;
    out_data = {DATA_WIDTH{1'b0}};
    data_reg = {DATA_WIDTH{1'b0}};
    valid_reg = 1'b0;
    state_reg = 8'd0;
end

always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
        data_reg <= {DATA_WIDTH{1'b0}};
    end else begin
        data_reg <= in_data;
    end
end

always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
        valid_reg <= 1'b0;
    end else begin
        valid_reg <= in_valid;
    end
end

always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
        out_valid <= 1'b0;
    end else begin
        out_valid <= valid_reg;
    end
end

always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
        out_data <= {DATA_WIDTH{1'b0}};
    end else begin
        out_data <= data_reg;
    end
end

always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
        state_reg <= 8'd0;
    end else begin
        state_reg <= state_reg;
    end
end

endmodule
