import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer

@cocotb.test()
async def should_check_first_value(dut):
    dut._log.info("WIP")

    #initial value => FF => 8 => '1111111'
    #feedback = 1 (bit 7) xor 1 (bit 5) xor 1 (bit 4) xor 1 (bit 3) = 0
    #LSFR8 value => 0111 1111 
    #x = [0111] => 7 
    #y = [1111] => 15

    dut.reset.value = 1;
    await Timer(1, unit="ns");
    dut.reset.value = 0;

    assert dut.x.value == 15
    assert dut.y.value == 15
