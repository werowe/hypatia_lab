# Build a 4-Bit CPU

[Chip design roadmap](digital_chip_design_roadmap.md)

An ALU can compute `3 - 1`. A CPU can fetch an instruction to subtract `1`, save the result, decide whether to repeat, and stop when it reaches zero. That is what we will build here.

The first version uses the **4-bit ALU, registers, and multiplexers** from the roadmap. It has one working register, called the **accumulator**, and a 16-word program ROM. Build and test it in Verilog simulation once the ALU is working on its own.

## The parts

| Part | Width | Job |
| --- | --- | --- |
| Accumulator (`ACC`) | 4 bits | Holds the number the CPU is working on. Its output feeds ALU input `A`. |
| Program counter (`PC`) | 4 bits | Holds the address of the current instruction. It can address locations 0 through 15. |
| Program ROM | 16 words × 8 bits | Supplies the instruction at the address given by the PC. In this design, its output changes when the address changes. |
| Instruction decoder | 4-bit opcode input | Chooses the ALU operation, accumulator write enable, and next PC. For a conditional jump it also reads whether ACC is zero. |
| ALU | Two 4-bit inputs, one 4-bit result | Computes ADD, SUBTRACT, AND, or XOR. It receives `ACC` and the instruction’s low four bits. |
| Accumulator input MUX | Two 4-bit inputs, one 4-bit output | Selects the ALU result or the instruction’s low four bits. The accumulator’s write enable controls whether the selected value is saved. |

The ALU uses the [same selector map as the 2-bit build](shared_alu/README.md). The low selector bit controls the B input XORs and the initial carry. Codes 00 and 01 take the arithmetic result. Codes 10 and 11 take the independent AND and XOR results.

**4-bit** refers to the width of the data the CPU works on. Each instruction is **8 bits** so it can carry a 4-bit command and a 4-bit operand.

```mermaid
flowchart TD
    PC["Program counter"] -->|address| ROM["Program ROM"]
    ROM -->|opcode| DEC["Instruction decoder"]
    ROM -->|operand| ALU["ALU"]
    ROM -->|operand| MUX["Accumulator input MUX"]
    ALU -->|result| MUX
    MUX -->|next value| ACC["Accumulator"]
    ACC -->|current value| ALU
    ACC -->|zero check| DEC
    DEC -->|operation| ALU
    DEC -->|select| MUX
    DEC -->|write enable| ACC
    DEC -->|next address| PC
```

The PC and accumulator store values on a rising clock edge. Between edges, the ROM, decoder, MUXes, and ALU work out what the next edge will store.

## How to read an instruction

The upper four bits are the **opcode**, which tells the CPU what to do. The lower four bits are the **operand**. For arithmetic they give the actual number to use. For a jump they give the destination address. Putting the number in the instruction is called using an **immediate operand**.

For example, the instruction byte `8'h31` is `0011 0001` in binary. Opcode `3` means `SUBI`, and operand `1` means subtract one. If the accumulator currently holds `0011`, the next rising edge stores `0010` and advances the PC by one.

| Opcode (hex) | Instruction | Next ACC | Next PC |
| --- | --- | --- | --- |
| `0` | `NOP` | Hold | `PC + 1` |
| `1` | `LDI n` | `n` | `PC + 1` |
| `2` | `ADDI n` | Low four bits of `ACC + n` | `PC + 1` |
| `3` | `SUBI n` | Low four bits of `ACC - n` | `PC + 1` |
| `4` | `ANDI n` | `ACC & n` | `PC + 1` |
| `5` | `XORI n` | `ACC ^ n` | `PC + 1` |
| `6` | `JMP addr` | Hold | `addr` |
| `7` | `JZ addr` | Hold | `addr` if `ACC == 0`, otherwise `PC + 1` |
| `8`–`E` | Reserved | Hold | Hold |
| `F` | `HLT` | Hold | Hold |

The low nibble is ignored for `NOP`, `HLT`, and reserved opcodes. The observable `halted` signal is high while the PC points to a halt or a reserved opcode. Holding that address keeps the instruction in place until reset. `PC + 1` wraps from address 15 to 0. For `JZ`, compare the **stored accumulator** with zero.

## Run a countdown

Start by encoding this program in the ROM. Fill unused addresses with `F0`. All addresses and byte values in this table are hexadecimal.

| Address | ROM byte | Assembly | Meaning |
| --- | --- | --- | --- |
| `0` | `13` | `LDI 3` | Load the number 3. |
| `1` | `31` | `SUBI 1` | Subtract 1 from the accumulator. |
| `2` | `74` | `JZ 4` | Go to address 4 if the accumulator is zero. |
| `3` | `61` | `JMP 1` | Go back to address 1. |
| `4` | `F0` | `HLT` | Hold the current state. |

Assert reset through a rising edge to clear `PC` and `ACC` to zero. Release reset before stepping through the following table. Read the PC and ACC after each edge, once the new values have settled.

| Rising edge after reset | PC before edge | Instruction executed | PC after edge | ACC after edge |
| --- | --- | --- | --- | --- |
| 1 | 0 | `LDI 3` | 1 | `0011` |
| 2 | 1 | `SUBI 1` | 2 | `0010` |
| 3 | 2 | `JZ 4`, condition false | 3 | `0010` |
| 4 | 3 | `JMP 1` | 1 | `0010` |
| 5 | 1 | `SUBI 1` | 2 | `0001` |
| 6 | 2 | `JZ 4`, condition false | 3 | `0001` |
| 7 | 3 | `JMP 1` | 1 | `0001` |
| 8 | 1 | `SUBI 1` | 2 | `0000` |
| 9 | 2 | `JZ 4`, condition true | 4 | `0000` |
| 10 | 4 | `HLT` | 4 | `0000` |

The difference between edges 8 and 9 matters. Edge 8 stores the subtraction result. The following instruction sees the stored zero and uses it to choose the next address. The `halted` signal goes high after edge 9, when the ROM presents `HLT`. Edge 10 shows that the two registers hold their values.

## Build it in stages

### 1. Make an accumulator with the existing ALU

Feed the accumulator output into ALU input `A`. Use a manual four-bit input for `B`. Add a MUX that can send either `B` or the ALU result to the accumulator’s data input. Begin with manual controls for MUX select, ALU operation, and register load.

Load `0011`. Select SUBTRACT, give `B` the value `0001`, and enable the register write. The next rising edge should store `0010`. Then disable the write and verify that the accumulator holds across another clock edge.

### 2. Fetch bytes with a program counter

Build a second four-bit register. Give it three possible next values: `PC + 1`, a supplied target address, or the current PC. For the first test, choose `PC + 1` on every edge and display the ROM byte for each address. Steps through addresses 0 to 4 should show `13`, `31`, `74`, `61`, and `F0`.

Keep the ROM separate from the CPU module. The CPU exposes its PC as an address and accepts the instruction byte as an input. In the first Verilog testbench, a combinational `case` on the PC is enough to represent the ROM. This also lets you test a second program without changing the CPU.

### 3. Replace the manual controls with a decoder

Split the byte into `instruction[7:4]` and `instruction[3:0]`. Begin with `LDI`, `SUBI`, and `HLT`. Test those with a straight-line program. Then add `JMP` and `JZ` and run the complete countdown. Finish by adding the other ALU instructions.

Use a combinational `always @*` block and a `case` on the opcode. Set defaults before the case: advance the PC, keep the accumulator, select the ALU result, select ADD, and clear `halted`. Override those defaults for each instruction.

| Instruction group | Decoder overrides |
| --- | --- |
| `LDI` | Write ACC and select the immediate operand at the accumulator MUX. |
| `ADDI`, `SUBI`, `ANDI`, `XORI` | Write ACC and select ALU operation `00`, `01`, `10`, or `11`, respectively. |
| `JMP` | Set the next PC to the operand. |
| `JZ` | Set the next PC to the operand when ACC is zero. |
| `HLT` or a reserved opcode | Set the next PC to the current PC and raise `halted`. |
| `NOP` | Use the defaults. |

Use a separate clocked block to store the values the decoder has selected. Reset has priority. The snippet below assumes `pc` and `acc` are four-bit registers, `next_pc` and `acc_in` are four-bit signals, and `write_acc` is the accumulator’s write enable.

```verilog
always @(posedge clk) begin
    if (reset) begin
        pc  <= 4'd0;
        acc <= 4'd0;
    end else begin
        pc <= next_pc;
        if (write_acc)
            acc <= acc_in;
    end
end
```

The ALU and decoder calculate continuously as their inputs change. The two registers capture their selected values on the same rising edge. In the testbench, sample after that edge rather than at exactly the same simulation time.

### 4. Verify the CPU

- **Reset.** Check that both registers become zero after a rising edge with reset high. Repeat after the CPU has halted.
- **Countdown.** Check both register values at every row in the trace table. Include at least one further clock after the halt.
- **All four ALU operations through the decoder.** Run `LDI 5`, `ADDI 3`, `SUBI 2`, `XORI 3`, `ANDI 6`, `HLT`. The accumulator should visit `5 → 8 → 6 → 5 → 4` and then hold. The ROM bytes are `15 23 32 53 46 F0`.
- **Wraparound.** Check that `LDI 15` followed by `ADDI 1` leaves ACC at zero. Put a `NOP` at address `F` and check that ordinary PC advancement returns to address `0`.

A student has finished this build when they can predict the countdown trace, demonstrate both outcomes of `JZ`, and change the starting value in ROM without editing the decoder. For a gate-level follow-up, trace one instruction through the two registers, the ALU, and the MUXes before replacing any more blocks with gates.
