`default_nettype none
`timescale 1ns / 1ps

module tb ();
  wire clk;
  wire reset;
  wire [3:0] x;
  wire [3:0] y;

  random_2d_position random_2d_position_inst (
      .clk (clk),
      .reset (reset),
      .x (x),
      .y (y)
  );

endmodule
