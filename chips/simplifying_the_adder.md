
# How a Multiplexer Works

*From Four NAND Gates to an ALU*


## Table of Contents

- [How a Multiplexer Works](#how-a-multiplexer-works)
  - [What a multiplexer does](#what-a-multiplexer-does)
  - [Why the logic works](#why-the-logic-works)
  - [Building it with one 74HC00](#building-it-with-one-74hc00)
    - [Wiring the SN74HC00N](#wiring-the-sn74hc00n)
    - [Testing the circuit](#testing-the-circuit)
  - [Where it fits in the ALU](#where-it-fits-in-the-alu)
- [Build a compact 2-bit ALU: simplifying the adder](#build-a-compact-2-bit-alu-simplifying-the-adder)
  - [1. Why the first full adder can be a half adder](#1-why-the-first-full-adder-can-be-a-half-adder)
    - [Gate count](#gate-count)
  - [2. Build the actual seven-gate circuit](#2-build-the-actual-seven-gate-circuit)
    - [Example: 3 + 1](#example-3--1)
  - [3. Reuse logic already inside the adder](#3-reuse-logic-already-inside-the-adder)
  - [4. EveryCircuit](#4-everycircuit)
  - [5. Tinkercad and a real breadboard](#5-tinkercad-and-a-real-breadboard)
  - [6. Logisim Evolution: moving toward a CPU](#6-logisim-evolution-moving-toward-a-cpu)
    - [Classroom exercise](#classroom-exercise)
    - 


## What a multiplexer does

A multiplexer (MUX) is a digital selector. A 2-to-1 multiplexer has:

- Two data inputs: `D0` and `D1`
- One select input: `S`
- One output: `Y`

When `S = 0`, `Y` follows `D0`. When `S = 1`, `Y` follows `D1`.

| Select (S) | Output (Y) |
|------------|------------|
| 0          | D0         |
| 1          | D1         |

The select bit tells the circuit **which input to read**; it doesn't tell the output whether to be 0 or 1.

For example, if `D0 = 0` and `D1 = 1`, changing `S` changes the output. But if both inputs are 1, the output stays 1 whichever input you select.

## Why the logic works

$$
Y = (D_0 \land \overline{S}) \lor (D_1 \land S)
$$

Think of the two AND operations as two paths.

- When `S = 0`, NOT S is 1, so the first AND passes D0 and the second AND gives 0. The OR therefore gives D0.
- When `S = 1`, the first AND gives 0, the second passes D1, and the OR gives D1.

In either case, the unselected input has no effect on the output.

## Building it with one 74HC00

A 74HC00 has four two-input NAND gates, exactly enough to build this circuit:

| Gate | Expression | Purpose |
|------|------------|---------|
| 1 | `N = NAND(S, S)` | Inverts S |
| 2 | `P = NAND(D0, N)` | Inverts the first path |
| 3 | `Q = NAND(D1, S)` | Inverts the second path |
| 4 | `Y = NAND(P, Q)` | Combines the two paths |

Tying both inputs together makes the first NAND act as NOT, so:

$$
N = \overline{S}
$$

By De Morgan's law, NANDing the two inverted paths gives the OR of the original paths.

### Wiring the SN74HC00N

On the 14-pin SN74HC00N, make the following connections:

| Signal | Pin(s) |
|--------|--------|
| S | 1, 2, 10 |
| D0 | 4 |
| D1 | 9 |
| Y (output) | 11 |
| +5 V | 14 |
| Ground | 7 |

Connect the following jumper wires:

| From pin | To pin |
|----------|--------|
| 3 | 5 |
| 6 | 12 |
| 8 | 13 |

- Connect a 100 nF decoupling capacitor between pins 14 and 7, near the chip.
- Give each switch input a definite high or low; don't leave it floating.
- Use a logic probe or a high-efficiency LED with a 1 kΩ series resistor from pin 11 to ground.

See the [Texas Instruments SN74HC00 datasheet](https://www.ti.com/lit/ds/symlink/sn74hc00.pdf#page=3) for the pinout.

### Testing the circuit

1. Set `D0 = 0`, `D1 = 1` and `S = 0`.
2. The LED should be off.
3. Flip D1. The LED should remain off.
4. Return D1 to 1.
5. Set `S = 1`.
6. The LED should now light and follow D1 when you flip it.

## Where it fits in the ALU

Our adder/subtractor shows how one circuit can add or subtract by changing the inputs to the adder.

The MUX does a different job: **it chooses which result gets through.**

Imagine feeding the same two 4-bit operands, `0001` and `0010`, to both an adder and a bitwise AND circuit.

| Operation | Operand A | Operand B | Result |
|-----------|-----------|-----------|--------|
| ADD | `0001` | `0010` | `0011` |
| AND | `0001` | `0010` | `0000` |

Put one 2-to-1 MUX on each of the four output bits and wire all four to the same select signal.

| Select (S) | Operation | ALU output |
|------------|-----------|------------|
| 0 | ADD | `0011` |
| 1 | AND | `0000` |

When `S = 0`, all four ADD result bits are sent to the output.

When `S = 1`, all four AND result bits are sent to the output.

**The MUX doesn't do the math. It selects the answer the rest of the CPU sees.**

# Build a compact 2-bit ALU: simplifying the adder

*Hypatia Academy · How Computers Work from the Ground Up*

Start with the [interactive multiplexer simulator](https://werowe.github.io/walkercodetutorials/multiplexer.html). It shows a 2-bit arithmetic logic unit (ALU) in which operations compute in parallel and the multiplexer selects the result. Our goal is to reproduce the idea in EveryCircuit and Tinkercad without unnecessary gates or wires.

## 1. Why the first full adder can be a half adder

Write the two unsigned input numbers as $A=A_1A_0$ and $B=B_1B_0$. Bit 0 is the least-significant bit (LSB). Ordinary addition begins at bit 0; there is no previous column to produce a carry, so $C_0=0$.

For a general full adder at bit $i$, define:

$$P_i=A_i\oplus B_i$$

$$G_i=A_i\land B_i$$

$$S_i=P_i\oplus C_i$$

$$C_{i+1}=G_i\lor(P_i\land C_i)$$

The symbol $\oplus$ means XOR, $\land$ means AND, and $\lor$ means OR. $P_i$ is the **propagate** signal and $G_i$ is the **generate** signal.

Substitute the known constant $C_0=0$ into both output equations:

$$
\begin{aligned}
S_0 &= (A_0\oplus B_0)\oplus 0\\
    &= A_0\oplus B_0
\end{aligned}
$$

$$
\begin{aligned}
C_1 &= (A_0\land B_0)\lor((A_0\oplus B_0)\land 0)\\
    &= (A_0\land B_0)\lor 0\\
    &= A_0\land B_0
\end{aligned}
$$

We used three Boolean identities: $X\oplus0=X$, $X\land0=0$, and $X\lor0=X$.

These simplified equations are exactly the equations of a **half adder**. There is only one XOR gate and one AND gate. We have eliminated the other XOR, AND and OR gates of the standard full-adder implementation.

The second stage still needs a full adder because $C_1$ can be either 0 or 1.

```mermaid
flowchart LR
    A0["A₀"] --> HA["Half adder<br/>2 gates"]
    B0["B₀"] --> HA
    A1["A₁"] --> FA["Full adder<br/>5 gates"]
    B1["B₁"] --> FA
    HA ==>|"C₁"| FA
    HA --> S0["Sum₀"]
    FA --> S1["Sum₁"]
    FA ==>|"C₂"| OUT["Carry-out"]
    classDef adder fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef signal fill:#fef3c7,stroke:#b45309,color:#78350f
    class HA,FA adder
    class OUT signal
```

**Figure 1.** One half adder followed by one full adder. The carry travels from the LSB to the next bit.

### Gate count

| Design | XOR | AND | OR | Total |
|---|---:|---:|---:|---:|
| Two standard full adders | 4 | 4 | 2 | 10 |
| One half adder + one full adder | 3 | 3 | 1 | 7 |
| Gates eliminated | 1 | 1 | 1 | 3 |

This is a **30% reduction in arithmetic gates**, counting each two-input XOR, AND and OR as one gate. Input switches, displays, multiplexer gates and physical IC packages are not included.

For an $n$-bit ripple-carry adder with no external carry-in, use one half adder and $n-1$ full adders. The same counting convention gives $2+5(n-1)=5n-3$ gates instead of $5n$. A 4-bit ordinary adder therefore needs 17 rather than 20 gates.

**Important:** this optimization assumes the initial carry-in is permanently zero. For an adder that also performs two's-complement subtraction using $A+\overline B+1$, or receives a carry from another word, retain a full adder at bit 0 (unless you derive a different equivalent optimized circuit).

## 2. Build the actual seven-gate circuit

```mermaid
flowchart LR
    subgraph L["Bit 0 (half adder)"]
      A0["A₀"] --> X0["XOR"]
      B0["B₀"] --> X0
      A0 --> G0["AND"]
      B0 --> G0
    end
    X0 --> S0["Sum₀ = P₀"]
    subgraph H["Bit 1 (full adder)"]
      A1["A₁"] --> P1["XOR"]
      B1["B₁"] --> P1
      A1 --> G1["AND"]
      B1 --> G1
      P1 --> X1["XOR"]
      P1 --> T["AND"]
      G1 --> O["OR"]
      T --> O
    end
    G0 ==>|"C₁"| X1
    G0 ==>|"C₁"| T
    X1 --> S1["Sum₁"]
    O --> C2["C₂"]
    classDef primary fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class X0,G0,P1,G1 primary
    class T,O,C2 carry
```

**Figure 2.** All seven gates and their connections. The teal XOR and AND gates already compute the bitwise logic operations as well.

$$S_1=(A_1\oplus B_1)\oplus C_1$$

$$C_2=(A_1\land B_1)\lor((A_1\oplus B_1)\land C_1)$$

The unsigned arithmetic result has three bits: $C_2S_1S_0$. The 2-bit ALU output is $S_1S_0$ when ADD is selected, and the extra bit $C_2$ indicates unsigned carry. It is not necessarily signed overflow.

### Example: 3 + 1

$A=11_2$ and $B=01_2$.

- Bit 0: $1\oplus1=0$ and $1\land1=1$. So $S_0=0$, $C_1=1$.
- Bit 1: $1\oplus0=1$, then $1\oplus C_1=0$. So $S_1=0$ and $C_2=1$.
- Result: $100_2=4$. The two output LEDs show 00 and the carry LED shows 1.

Here are all 16 expected results, including the carry bit, for testing the circuit:

| A / B | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| 00 | 000 | 001 | 010 | 011 |
| 01 | 001 | 010 | 011 | 100 |
| 10 | 010 | 011 | 100 | 101 |
| 11 | 011 | 100 | 101 | 110 |

The seven-gate Boolean equations were checked against ordinary integer addition for all 16 input pairs. These are expected gate-level results, not tests of a physical breadboard or a Tinkercad project.

## 3. Reuse logic already inside the adder

Instead of adding another pair of XOR gates and another pair of AND gates for the ALU, use the existing intermediate wires:

| Operation | Bit 1 | Bit 0 |
|---|---|---|
| ADD | $S_1$ | $S_0$ |
| XOR | $P_1$ | $P_0$ |
| AND | $G_1$ | $G_0$ |
| OR (if used as the fourth operation) | $A_1\lor B_1$ | $A_0\lor B_0$ |

In particular, $S_0=P_0$ for addition, so the low-bit ADD and XOR inputs of the multiplexer can receive the same wire. $G_0=C_1$ is also the low-bit AND result. If your fourth operation is OR, you can implement it with two additional OR gates, or use $A_i\lor B_i=P_i\lor G_i$. If your fourth operation is subtraction, do not treat it as OR; implement the appropriate subtractor or design an add/subtract unit separately.

Two 4-to-1 multiplexers (one per output bit) use the same two selector switches. Each routes one of four input bits to its output.

```mermaid
flowchart LR
    A["Two-bit A"] --> LOGIC["Shared arithmetic / logic gates"]
    B["Two-bit B"] --> LOGIC
    LOGIC -->|"Sum[1:0]"| M["Two 4-to-1 MUXes<br/>common selectors"]
    LOGIC -->|"AND[1:0]"| M
    LOGIC -->|"XOR[1:0]"| M
    LOGIC -->|"Fourth operation[1:0]"| M
    SELECT["S₁, S₀ selection switches"] --> M
    M --> Y["Y₁, Y₀ output LEDs"]
    LOGIC -->|"ADD carry C₂"| LED["Separate carry LED"]
    classDef c fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    class LOGIC,M c
```

**Figure 3.** Share computation before selection. The mux selects the result; it does not calculate the arithmetic. In this block diagram S₁ and S₀ at the selector mean selection switches, not sum bits. Connect the carry LED directly to see addition's carry continuously, or qualify it with ADD-selected if you want an operation-specific flag. Label it accordingly.

## 4. EveryCircuit

- Use four logic toggles for A₁, A₀, B₁ and B₀.
- Assemble the seven gates exactly as shown in Figure 2.
- Run the 3 + 1 example before connecting the multiplexer.
- Route the intermediate XOR and AND outputs to the mux inputs rather than duplicating gates.
- Use two more toggles for operation selection and two LEDs for the selected output. Add a separate LED for the carry.
- Build the mux from AND, OR and NOT gates if a dedicated mux is unavailable.

EveryCircuit's [component manual](https://everycircuit.com/help) lists ordinary logic gates but does not list a built-in binary adder or multiplexer. The gate-level approach is therefore useful for teaching. I have not verified support for custom hierarchical IC blocks.

## 5. Tinkercad and a real breadboard

For the seven-gate adder use three standard DIP ICs, provided the simulator supports them:

| IC | Functions per package | Gates used |
|---|---|---:|
| 74HC86 | Four two-input XOR gates | 3 |
| 74HC08 | Four two-input AND gates | 3 |
| 74HC32 | Four two-input OR gates | 1 |

If OR is another ALU operation, two remaining OR gates can calculate it. Tie unused CMOS inputs to a defined logic level, never leave them floating. Use appropriate supply and ground connections and series resistors for LEDs. Real hardware should have local supply decoupling (typically 100 nF per IC).

An even more compact alternative is to use these dedicated ICs:

| IC | Purpose |
|---|---|
| [74HC283](https://media.digikey.com/pdf/Data%20Sheets/NXP%20PDFs/74HC283.pdf) | Four-bit binary adder. For two-bit addition, set the two higher operand bits and carry-in to zero. Read the two low sum bits and the third sum bit as the two-bit carry. Do **not** use the chip's four-bit COUT for this purpose; it stays zero for two-bit numbers. |
| [74HC153](https://www.nexperia.com/products/analog-logic-ics/i-o-expansion-logic/digital-multiplexers/series/74hc153-74hct153.html) | Two four-input multiplexers in one package, with common select inputs. Tie both active-low enables low. |

These are real IC functions verified from datasheets; availability in the Tinkercad component library has not been confirmed. The dedicated adder does not expose its internal bitwise XOR and AND results, so those operations need separate logic if using that IC.

## 6. Logisim Evolution: moving toward a CPU

[Logisim Evolution](https://github.com/logisim-evolution/logisim-evolution) is free and open source. It supports reusable subcircuits, making it a useful complement to EveryCircuit and Tinkercad.

```mermaid
flowchart TD
    G["Individual gates"] --> H["Half adder and full adder"]
    H --> A["2-bit or 4-bit adder subcircuit"]
    G --> M["Multiplexer subcircuit"]
    A --> ALU["ALU"]
    M --> ALU
    ALU --> CPU["CPU datapath"]
    R["Register / control"] --> CPU
```

**Figure 4.** Build and test a small circuit once, then use it as a block at the next level of abstraction. Students can open each block to examine its gates.

### Classroom exercise

1. Draw the full-adder equations and simplify them by substituting $C_0=0$.
2. Build the seven-gate adder. Verify the 16 cases above.
3. Identify the existing XOR and AND outputs inside the adder.
4. Connect these and the sum outputs to the appropriate mux channels.
5. Check every selector setting against the expected operation.
6. Explain why the half-adder optimization would not directly work for an add/subtract circuit with a selectable carry-in.

The important lesson is not just saving space: engineers use known Boolean constants, share common signals, and compose verified blocks to reduce circuit complexity.
