# From NAND Gates to a 4-Bit ALU in Verilog

*Hypatia Academy · How Computers Work from the Ground Up*

## Where we are going

Build a **4-bit arithmetic logic unit (ALU)** that can add, subtract, AND, and XOR two numbers. First, see how its gates and wires work. Then describe the same circuit in Verilog and write a testbench that checks the results.

The finish line is a demonstration. Each student can predict a result, run the simulation, and explain which part of the Verilog describes the arithmetic, which part selects the result, and how the testbench checks it. An ALU connected to a register is the next build when the class is ready. Both are building blocks of the [4-bit CPU](4_bit_cpu.md) we are working toward.

## How we will work

Take the lessons in order and advance when students can explain the checkpoint. Each lesson can take as many classes as it needs. Start with one bit whenever possible, then widen to four bits. Use the same input values in the truth table, the circuit, and the Verilog so students can follow the same idea through all three.

For any new circuit, predict an output before running it. If the result differs, trace one signal at a time. Have each student explain at least one case, even when students build the circuit in pairs.

| Lesson | Build or investigate | Ready to move on when students can… |
| --- | --- | --- |
| 1. Multiplexer | A 2-to-1 selector with four NAND gates | Explain why changing the unselected input leaves the output alone. |
| 2. Clock | A square wave and a timing diagram | Identify rising and falling edges and mark what a circuit would sample on each rising edge. |
| 3. What’s inside a NAND gate? | A CMOS NAND with four MOSFETs | Trace the connection from the output to the supply or ground for all four input pairs. |
| 4. D flip-flop | One bit of edge-triggered storage | Predict when `Q` follows a sampled value of `D` and when `Q` holds. |
| 5. CPU register | Four flip-flops on a shared clock | Load four bits, change the input, and show that the stored value stays put when load is disabled. |
| 6. 4-bit ALU | An adder–subtractor, two bitwise operations, and a result selector | Trace one result from the operands through the chosen circuit to the output. |
| 7. Verilog and testing | The same ALU in Verilog | Read and change a module, write a check, and explain a passing and a failing simulation. |
| 8. Physical layout | A CMOS NAND schematic beside its layout | Locate an input, the output, and a power connection in both views. |

## 1. Multiplexer

Build the 2-to-1 MUX with one 74HC00 or in a simulator. Make a truth table for `D0`, `D1`, and `S`. When `S = 0` the output follows `D0`. When `S = 1` it follows `D1`. Give students `D0 = 0` and `D1 = 1` to see the selection happen. Then give both inputs the same value and ask what a change to `S` will do.

Use the four-NAND build already prepared for class. Label the intermediate wires and check all eight input combinations. Once the one-bit selector works, draw four copies with a shared select line. That is how the ALU will select an entire four-bit result. [How a Multiplexer Works](https://docs.google.com/document/d/1cd-dLOhC04s5vTNeEj0s4kj4XcSihrGIxwEZMwD5aks/edit#heading=h.c6efneg9rln6)

## 2. Clock

Show a slow square wave on the simulator or the logic analyzer. Label the rising edge, falling edge, and period. Draw a second line for a data signal that changes between clock edges. Have students circle the value of the data at each rising edge. Keep changes to the data away from the edge in these first exercises.

Use the timing diagram again in the flip-flop lesson. The distinction between an edge and the entire time the clock is high will matter there. [Wavelength, circuit size, and clock speed](../electronics/wavelength_clock_speed.md)

## 3. What’s inside a NAND gate?

Start with the familiar NAND symbol and truth table. Show a CMOS inverter first so students can see how the PMOS connects the output to the supply for a low input and how the NMOS connects it to ground for a high input. Then build or simulate a two-input CMOS NAND with **two PMOS in parallel** above the output and **two NMOS in series** below it.

Give students a copy of the transistor schematic. For each of the four input combinations, have them mark the conducting transistors, trace the path from the output to the supply or ground, and predict the output. Use the truth table to check their predictions against the behavior of one gate in the 74HC00. This single activity is both *What’s Inside a NAND Gate?* and *Build a CMOS NAND Gate*. [CMOS NAND schematic, MIT OpenCourseWare, slide 17](https://ocw.mit.edu/courses/6-884-complex-digital-systems-spring-2005/5db68ba6abd100ecc232604ccfeb9f46_l03_cmos_gates.pdf#page=17)

## 4. D flip-flop

Bring back the SR latch so students can recall how a circuit holds one bit. Introduce a D latch as a circuit that follows its data while enabled. Then simulate a rising-edge-triggered D flip-flop. Draw `clk`, `D`, and `Q`. Change `D` twice while the clock is high and again while it is low. Check which value appears at `Q` after the next rising edge.

Begin with a flip-flop block so the class can focus on the timing. If students want to see how to build it from gates, show two latches enabled in opposite clock phases. Tell students the initial value is unspecified in this exercise until the first capture. [NAND-gate lab](../lectures/74hc00.md)

## 5. CPU register

Place four D flip-flops side by side and connect them to the same clock. Give each bit a MUX that chooses between new input data and its own stored output. All four MUXes share one `load` signal. With `load = 1` the next rising edge captures the new word. With `load = 0` the next rising edge captures the same word again, so the register keeps its value.

Load `0101`, then change the input to `0011` and keep `load` low through a rising edge. Ask what the outputs should be. Raise `load` before the next rising edge and check when `0011` appears. Introduce reset once students can trace load and hold. Use a synchronous reset that clears the word at the next rising edge and takes priority over load. [Where registers appear in the Arduino](../registers/REGISTERS.md)

## 6. Build a 4-bit ALU

Reuse the four-bit ripple-carry adder. For subtraction, flip each bit of `B` and set the lowest carry-in to `1`, giving `A + ~B + 1`. Build bitwise AND and XOR in parallel. First use a MUX to pick between an arithmetic result and one logic result. Then add the full operation selector.

For the [shared 2-bit build](shared_alu/README.md), the low selector bit controls the XOR on every B input and drives the initial carry. Both arithmetic MUX inputs receive the same adder output.

Use two 4-bit inputs `A` and `B`, a 2-bit input `op`, and a 4-bit output `Y`. The high bit of `op` selects the arithmetic or logic path. In the arithmetic path, the low bit selects addition or subtraction. In the logic path, it selects AND or XOR. The ALU is combinational. Its output changes as the inputs change, after propagation delay in hardware.

| `op` | Operation | 4-bit result |
| --- | --- | --- |
| `00` | ADD | Low four bits of `A + B` |
| `01` | SUB | Low four bits of `A - B` |
| `10` | AND | `A & B`, bit by bit |
| `11` | XOR | `A ^ B`, bit by bit |

A result of `1110` is unsigned `14` or signed two’s-complement `−2`. Choose the interpretation before reading it as a decimal number. The same four output wires carry the bits in either case. Four-bit signed results can represent `−8` through `+7`. Teach flags after the four operations work. For an optional extension, `Z` says the result is zero. A later lesson can explore carry out, unsigned borrow, and signed overflow separately. [Four-bit ripple-carry adder](../logic/boolean_logic/03_arithmetic/lesson_07.md) · [Subtraction using two’s complement](../logic/twos_complement.md)

## 7. Write and test it in Verilog

Begin this lesson by rebuilding the familiar MUX in code. If students ask about Verilog during the first MUX lesson, show the `assign` line then and save the complete simulation for this stage. Use plain Verilog and introduce each construct with a circuit students can trace.

| Verilog idea | Circuit students already know | Student task |
| --- | --- | --- |
| `module`, inputs, outputs, and `wire` | MUX | Identify every port on the schematic and find the corresponding name in the code. |
| `assign` and `s ? d1 : d0` | 2-to-1 MUX | Predict the output for both selections. Change the two data inputs independently. |
| `[3:0]`, `4'b0101`, and bitwise operators | Four parallel logic gates | Write a four-bit AND or XOR and check it by hand. |
| Module instances and named connections | Full adder and ripple-carry chain | Connect one stage’s carry out to the next stage’s carry in. |
| `always @*` and `case`, or a chain of MUX assignments | 4-bit ALU | Assign a result for each operation and make sure the combinational output is assigned on every path. |
| `always @(posedge clk)` and `<=` | Register | Revisit the timing diagram when adding the register to the ALU. |
| `initial`, `#1`, and comparisons | Testbench | Set input values, let the simulation update, compare with the expected result, and print a useful error. |

### First complete simulation

The design goes in `mux2.v`.

```verilog
module mux2 (
    input  wire d0,
    input  wire d1,
    input  wire s,
    output wire y
);
    assign y = s ? d1 : d0;
endmodule
```

The testbench goes in `mux2_tb.v`. Its loop tries all eight combinations. The expected result comes directly from the selection rule in the truth table.

```verilog
`timescale 1ns/1ps

module mux2_tb;
    reg d0, d1, s;
    wire y;
    reg expected;
    integer i, errors;

    mux2 dut (.d0(d0), .d1(d1), .s(s), .y(y));

    initial begin
        errors = 0;
        for (i = 0; i < 8; i = i + 1) begin
            {s, d1, d0} = i[2:0];
            expected = d0;
            if (s == 1'b1)
                expected = d1;

            #1;
            if (y !== expected) begin
                errors = errors + 1;
                $display("FAIL s=%b d0=%b d1=%b y=%b expected=%b",
                         s, d0, d1, y, expected);
            end
        end

        if (errors == 0)
            $display("PASS: all 8 MUX input combinations");
        else
            $display("FAIL: %0d combinations", errors);
        $finish;
    end
endmodule
```

Edit the files in VS Code with the Verilog extension. With Icarus Verilog installed, run the following in the folder containing both files. On a Mac with Homebrew, the installation command is `brew install icarus-verilog`. [VS Code Verilog extension](https://marketplace.visualstudio.com/items?itemName=mshr-h.veriloghdl) · [Icarus Verilog installation](https://formulae.brew.sh/formula/icarus-verilog) · [Icarus simulation guide](https://steveicarus.github.io/iverilog/usage/getting_started.html)

```bash
iverilog -g2005 -s mux2_tb -o mux2_sim mux2.v mux2_tb.v
vvp mux2_sim
```

Students can also put the module in the Design pane and the testbench in the Testbench pane of EDA Playground. Running code there requires signing in. [EDA Playground](https://www.edaplayground.com/)

After the test passes, swap `d0` and `d1` in the module’s `assign` line and rerun it. Ask which inputs exposed the mistake and why the others still passed. Restore the correct circuit before widening it to four bits.

### Finish the capstone

Write `alu4.v` and `alu4_tb.v`. Start with the cases below. Choose expected results before running the code. A student can reuse the arithmetic circuit built in class or first express its behavior using Verilog operators and then trace how the ripple-carry version produces the same result.

| Operation | `A` | `B` | Expected `Y` | What it checks |
| --- | --- | --- | --- | --- |
| ADD | `0101` | `0011` | `1000` | Carry propagates through several bits. |
| ADD | `1111` | `0001` | `0000` | A fifth bit is outside the four-bit result. |
| SUB | `0101` | `0011` | `0010` | The ordinary difference is positive. |
| SUB | `0011` | `0101` | `1110` | The result represents `−2` in signed two’s complement. |
| SUB | `0101` | `0101` | `0000` | Equal operands give zero. |
| AND | `1100` | `1010` | `1000` | Only a pair of ones gives a one. |
| XOR | `1100` | `1010` | `0110` | Different input bits give a one. |

For a deeper test, try all 1,024 combinations of `A`, `B`, and `op`. Compute the expected values independently. For example, compare the structural adder–subtractor with the low four bits of arithmetic in the testbench. Keep the handwritten cases so students can explain particular results without relying on the simulator.

The capstone is complete when students can show a gate diagram or block diagram, explain their Verilog, pass the testbench checks, and deliberately change one operation to see a check catch it. If the class wants more time on fundamentals, use the same demonstration for a four-bit ADD/SUB unit in Verilog and add the logic operations after the arithmetic and tests make sense.

## 8. Look at a physical layout

Reopen the four-transistor NAND schematic. Put it beside a CMOS NAND layout and identify the same inputs `A` and `B`, output `Y`, and supply connections in both drawings. Find where the gates cross active regions and where metal and contacts make connections. The schematic shows which components connect. The layout adds the geometry and layers used to build those connections on silicon. [MIT OpenCourseWare, CMOS Gates, NAND layout](https://ocw.mit.edu/courses/6-884-complex-digital-systems-spring-2005/5db68ba6abd100ecc232604ccfeb9f46_l03_cmos_gates.pdf#page=19)

## If the class is ready to go further

- **Store the ALU result.** Connect `Y` to the register’s data input. Show that `Y` changes when the operands or operation change and that `Q` updates only on a rising edge with load enabled. Verify reset, load, and hold in a testbench.
- **Build an accumulator.** Feed `Q` back to input `A` of the ALU. After reset, add `0011` and capture `0011`. Then add `0010` and capture `0101`. Students can now trace how a computation uses a previous result.
- **Begin a CPU.** Add a program counter, a small instruction ROM, and a decoder to drive the ALU operation and register load signals. Trace one instruction on paper before building the control circuit.
- **Explore fabrication.** Look at a synthesized gate netlist and a tool-generated layout. If a later project calls for manufacturing, explore a shared fabrication run. [Tiny Tapeout workshops](https://tinytapeout.com/workshops/)
