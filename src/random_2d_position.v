`default_nettype none

module random_2d_position (
  input wire clk,
  input wire reset,
  output wire [3:0] x,
  output wire [3:0] y
);
  
  reg [7:0] state;
  wire feedback = state[7] ^ state[5] ^ state[4] ^ state[3];

  assign x = state[7:4];
  assign y = state[3:0];

  always @(posedge clk or posedge reset) begin
    if(reset) begin
      state <= 8'b10111001;
    end else begin
      state <= {state[6:0], feedback };
    end
  end

endmodule
