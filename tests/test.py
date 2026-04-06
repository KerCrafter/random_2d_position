import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer

@cocotb.test()
async def should_check_first_initial_value(dut):
    #initial value => FF => '10111001'
    #x = [1011] => 11 
    #y = [1001] => 9

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    assert dut.x.value == 11 
    assert dut.y.value == 9 

@cocotb.test()
async def should_check_second_value_after_clk_edge(dut):
    #initial value => '10111001'
    #feedback = 1 (bit 7) xor 1 (bit 5) xor 1 (bit 4) xor 1 (bit 3) = 0
    #LSFR8 value => 0111 0010
    #x = [0111] => 7
    #y = [0010] => 2

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");


    assert dut.x.value == 7
    assert dut.y.value == 2 

@cocotb.test()
async def should_check_3rd_value_after_clk_edge(dut):
    #initial value => 0111 0010
    #feedback = 0 (bit 7) xor 1 (bit 5) xor 1 (bit 4) xor 0 (bit 3) = 0
    #LSFR8 value => 1110 0100
    #x = [1110] => 14 
    #y = [0100] => 4 

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");


    assert dut.x.value == 14 
    assert dut.y.value == 4 

@cocotb.test()
async def should_check_4th_value_after_clk_edge(dut):
    #initial value => 1110 0100
    #feedback = 1 (bit 7) xor 1 (bit 5) xor 0 (bit 4) xor 0 (bit 3) = 0
    #LSFR8 value => 1100 1000
    #x = [1100] => 12 
    #y = [1000] => 8 

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    assert dut.x.value == 12 
    assert dut.y.value == 8 

@cocotb.test()
async def should_check_5th_value_after_clk_edge(dut):
    dut._log.info("WIP")

    #initial value => 1100 1000
    #feedback = 1 (bit 7) xor 0 (bit 5) xor 0 (bit 4) xor 1 (bit 3) = 0
    #LSFR8 value => 1001 0000
    #x = [1001] => 9 
    #y = [0000] => 0 

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    assert dut.x.value == 9 
    assert dut.y.value == 0 

@cocotb.test()
async def should_check_6th_value_after_clk_edge(dut):
    dut._log.info("WIP")

    #initial value => 1001 0000
    #feedback = 1 (bit 7) xor 0 (bit 5) xor 1 (bit 4) xor 0 (bit 3) = 0
    #LSFR8 value => 0010 0000
    #x = [0010] => 2 
    #y = [0000] => 0 

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    assert dut.x.value == 2 
    assert dut.y.value == 0 

@cocotb.test()
async def should_check_7th_value_after_clk_edge(dut):
    #initial value => 0010 0000
    #feedback = 0 (bit 7) xor 1 (bit 5) xor 0 (bit 4) xor 0 (bit 3) = 1
    #LSFR8 value => 0100 0001
    #x = [0100] => 4 
    #y = [0001] => 1 

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    assert dut.x.value == 4 
    assert dut.y.value == 1 

@cocotb.test()
async def should_check_8th_value_after_clk_edge(dut):
    #initial value => 0100 0001
    #feedback = 0 (bit 7) xor 0 (bit 5) xor 0 (bit 4) xor 0 (bit 3) = 0
    #LSFR8 value => 1000 0010
    #x = [1000] => 8 
    #y = [0010] => 2 

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    assert dut.x.value == 8 
    assert dut.y.value == 2 

@cocotb.test()
async def should_check_9th_value_after_clk_edge(dut):
    #initial value => 1000 0010
    #feedback = 1 (bit 7) xor 0 (bit 5) xor 0 (bit 4) xor 0 (bit 3) = 1
    #LSFR8 value => 0000 0101
    #x = [0000] => 0 
    #y = [0101] => 5 

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    assert dut.x.value == 0 
    assert dut.y.value == 5 

@cocotb.test()
async def should_check_10th_value_after_clk_edge(dut):
    #initial value => 0000 0101
    #feedback = 0 (bit 7) xor 0 (bit 5) xor 0 (bit 4) xor 0 (bit 3) = 0
    #LSFR8 value => 0000 1010
    #x = [0000] => 0 
    #y = [1010] => 10 

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    dut.clk.value = 1;
    await Timer(1, unit="ns");
    dut.clk.value = 0;
    await Timer(1, unit="ns");

    assert dut.x.value == 0 
    assert dut.y.value == 10 
