`default_nettype none

module random_2d_position (
  input wire clk,
  input wire reset,
  output reg [3:0] x,
  output reg [3:0] y
);

  always @(*) begin
    x <= 15;
    y <= 15;
  end

endmodule
