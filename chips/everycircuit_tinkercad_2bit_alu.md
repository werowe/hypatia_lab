> **Earlier ALU design.** This material documents the ADD/XOR/AND/OR circuit or its production assets. For the current ADD/SUB/AND/XOR wiring, see the [shared adder-subtractor lesson](shared_alu/README.md).

# Build a 2-bit ALU in EveryCircuit and Tinkercad

*Hypatia Academy — How Computers Work from the Ground Up*

**Reference implementation:** [Open the actual EveryCircuit ALU by @werowe](https://everycircuit.com/circuit/5352848489578496). The Tinkercad build follows the same gate-level architecture and signal names, with 29 gates distributed over nine ICs on two breadboards.

**Try the circuit in your browser.** [Open the complete 2-bit ALU in Wokwi](https://wokwi.com/projects/484675731671668737). Click **Start Simulation** and toggle the six input switches. No sign-in or paid plan is required to run it.

- [Wokwi wiring table](wokwi_2bit_alu/wiring.csv)
- [Wokwi test results](wokwi_2bit_alu/test_results.md)

This practical lesson accompanies [Simplifying the Adder](simplifying_the_adder.md) and the [interactive multiplexer simulator](https://werowe.github.io/walkercodetutorials/multiplexer.html). Build and test a seven-gate adder first, then reuse its internal XOR and AND signals to construct a four-operation ALU.

## Table of contents

- [1. Circuit design](#1-circuit-design)
- [2. EveryCircuit: build the adder](#2-everycircuit-build-the-adder)
- [3. EveryCircuit: add the multiplexers](#3-everycircuit-add-the-multiplexers)
- [4. Tinkercad: components and power](#4-tinkercad-components-and-power)
- [Two-breadboard layout and power](#two-breadboard-layout-and-power)
- [5. Tinkercad: wire the seven-gate adder](#5-tinkercad-wire-the-seven-gate-adder)
- [6. Tinkercad: add the OR operation](#6-tinkercad-add-the-or-operation)
- [7. Tinkercad: build the dual multiplexer from gates](#7-tinkercad-build-the-dual-multiplexer-from-gates)
- [Inter-board wiring: eight signals and two power connections](#inter-board-wiring-eight-signals-and-two-power-connections)
- [Optional: use a 74HC153 on a physical breadboard](#optional-use-a-74hc153-on-a-physical-breadboard)
- [8. Test the completed ALU](#8-test-the-completed-alu)
- [9. Classroom discussion](#9-classroom-discussion)

## 1. Circuit design

Let the unsigned 2-bit operands be A = A1 A0 and B = B1 B0. Bit 0 is the least-significant bit. Because the initial carry-in is permanently zero, the bit-0 adder can be a half adder. Bit 1 still needs a full adder, since C1 can be either zero or one.

| Stage | Signal | Equation |
|---|---|---|
| Bit 0 | P0 = s0 | A0 XOR B0 |
| Bit 0 | G0 = C1 | A0 AND B0 |
| Bit 1 | P1 | A1 XOR B1 |
| Bit 1 | G1 | A1 AND B1 |
| Bit 1 | s1 | P1 XOR C1 |
| Bit 1 | T1 | P1 AND C1 |
| Bit 1 | c2 | G1 OR T1 |

The complete unsigned addition result is c2 s1 s0. Only seven two-input gates are needed: three XOR, three AND, and one OR.

```mermaid
flowchart LR
    subgraph L["Bit 0: half adder"]
        A0["A0"] --> X0["XOR"]
        B0["B0"] --> X0
        A0 --> G0["AND"]
        B0 --> G0
    end
    X0 --> s0["s0 = P0"]
    subgraph H["Bit 1: full adder"]
        A1["A1"] --> P1["XOR"]
        B1["B1"] --> P1
        A1 --> G1["AND"]
        B1 --> G1
        P1 --> X1["XOR"]
        P1 --> T1["AND"]
        G1 --> O1["OR"]
        T1 --> O1
    end
    G0 ==>|"C1 = G0"| X1
    G0 ==>|"C1 = G0"| T1
    X1 --> s1["s1"]
    O1 --> c2["c2"]
    classDef shared fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class X0,G0,P1,G1 shared
    class T1,O1,c2 carry
```

**Figure 1.** Seven-gate adder. The teal gates also calculate the bitwise XOR and AND operations. C1 must fan out to both the second XOR and the second AND in bit 1.

### Why the initial carry-in is zero

The full adder has the output equations:

$$
S_i = (A_i \oplus B_i) \oplus C_i
$$

$$
C_{i+1} = (A_i \land B_i) \lor ((A_i \oplus B_i) \land C_i)
$$

For ordinary addition, C0 = 0. Using the three Boolean identities:

- X XOR 0 = X
- X AND 0 = 0
- X OR 0 = X

we eliminate the outer XOR, carry-propagation AND and final OR in the first stage. The remaining equations are:

$$
S_0=A_0\oplus B_0,\qquad C_1=A_0\land B_0
$$

Do not apply this optimization to a selectable initial carry-in. A shared add/subtract circuit implementing A + NOT B + 1 typically needs C0 = 1 for subtraction.

## 2. EveryCircuit: build the adder

Open [EveryCircuit](https://everycircuit.com/) and use the Muse AI panel. See the [EveryCircuit user manual](https://everycircuit.com/help) for its AI circuit design capabilities.

### Prompt 1 — Seven-gate adder

Copy the entire prompt into Muse AI:

```text
Build a 2-bit unsigned ripple-carry binary adder using exactly seven logic
gates: three XOR gates, three AND gates, and one OR gate.

Use four switches labeled A1, A0, B1, B0 and three output LEDs labeled
c2, s1, s0.

Bit 0 must be a half adder:
s0 = P0 = A0 XOR B0
C1 = G0 = A0 AND B0

Bit 1 must be a full adder:
P1 = A1 XOR B1
G1 = A1 AND B1
s1 = P1 XOR C1
T1 = P1 AND C1
c2 = G1 OR T1

Connect C1 to both the second XOR and second AND of the full adder.

Use defined 0 V and 5 V logic inputs, appropriate LED current-limiting
resistors, and clearly label intermediate signals.

Arrange the schematic from left to right, separating the half adder and
full adder. Do not use a dedicated adder IC. Do not duplicate gates or
add a multiplexer yet.

Set A=11 and B=01 initially; the correct output c2 s1 s0 is 100.
```

Check the AI-generated circuit against Figure 1. In particular, verify that the carry C1 is connected to two gate inputs in the next stage. Save the seven-gate version before asking Muse to modify it.

The expected tests include:

| A | B | c2 s1 s0 | Decimal |
|---|---|---|---:|
| 01 | 01 | 010 | 2 |
| 11 | 01 | 100 | 4 |
| 11 | 11 | 110 | 6 |

## 3. EveryCircuit: add the multiplexers

The next step is to extend the existing adder rather than duplicate its gate network. [Open the finished EveryCircuit example](https://everycircuit.com/circuit/5352848489578496) to compare every signal with the Tinkercad wiring.

### Signal names used in the actual EveryCircuit circuit

| EveryCircuit label | Meaning |
|---|---|
| A0, B0, A1, B1 | Operand switches |
| s0 (also P0) | Low sum bit and low XOR result |
| C1 (also G0) | Carry into bit 1 and low AND result |
| P1, G1 | High XOR and high AND result |
| s1, T1, c2 | High sum, propagated carry term, and final addition carry |
| R0, R1 | Low and high bitwise OR results |
| Q0, Q1 | Selector switches (wire labels q0, q1) |
| q0n, q1n | NOT Q0, NOT Q1 |
| D0, D1, D2, D3 | Decoded one-hot operation selects: ADD, XOR, AND, OR |
| Y0, Y1 (wire labels y0, y1) | Selected low and high output bits |

The expressions elsewhere use conventional mathematical subscripts such as S₀ and C₂. s0 and S₀ are the same signal, as are c2 and C₂. P0 and G0 are explanatory aliases only; they do not require extra gates. D0–D3 are **decoder outputs**, not multiplexer data input names. This is the nomenclature used by Muse in the actual shared circuit.


### Prompt 2 — Extend the adder to a four-operation ALU

With the existing adder open, copy the following prompt into Muse AI:

```text
Extend my existing seven-gate 2-bit adder into a 2-bit arithmetic logic
unit (ALU).

Preserve the existing adder, input switches and intermediate signals.

Support four operations: ADD, XOR, AND and OR.

Reuse s0 (P0) and P1 for XOR and C1 (G0) and G1 for AND. Do not
duplicate these gates. Add only two OR gates, R0 = A0 OR B0 and
R1 = A1 OR B1.

Construct two 4-to-1 multiplexers using AND, OR and NOT gates if
dedicated multiplexer components are unavailable.

Use two shared selector switches Q1 and Q0. The selection mapping must
be 00=ADD, 01=XOR, 10=AND, 11=OR.

Connect s0, s0, C1 and R0 to the first multiplexer (bit 0).
Connect s1, P1, G1 and R1 to the second multiplexer (bit 1).
Name the two inverted selector wires q0n and q1n and the four
shared decoder outputs D0, D1, D2 and D3. Each mux has four
AND gates and three two-input OR gates, exactly as in the original.

Share the selection decoder between both multiplexers. Connect the
multiplexer outputs to LEDs Y1 and Y0. Retain the separate ADD carry-out
LED c2.

Clearly label all signals, organize the circuit from left to right,
and avoid unnecessary crossing wires.

Initialize A=11 and B=01. Verify expected outputs ADD=00 with carry=1,
XOR=10, AND=01 and OR=11.
```

### Sharing the computation

| Selector Q1 Q0 | Operation | Bit 1 | Bit 0 |
|---|---|---|---|
| 00 | ADD | s1 | s0 |
| 01 | XOR | P1 | s0 (P0) |
| 10 | AND | G1 | C1 (G0) |
| 11 | OR | R1 = A1 OR B1 | R0 = A0 OR B0 |

Because s0 = P0, two input channels of the low-bit multiplexer share the same wire.

```mermaid
flowchart LR
    A["A1 A0"] --> L["Shared arithmetic and logic"]
    B["B1 B0"] --> L
    L -->|"s0, s0, C1, R0"| M0["MUX 0: four inputs"]
    L -->|"s1, P1, G1, R1"| M1["MUX 1: four inputs"]
    Q["Q1 Q0: shared selectors"] --> M0
    Q --> M1
    M0 --> Y0["Y0 LED"]
    M1 --> Y1["Y1 LED"]
    L -->|"c2"| C["ADD carry LED"]
    classDef mux fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef logic fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class M0,M1,Q mux
    class L logic
    class C carry
```

**Figure 2.** Both mux channels use the same selector switches. The carry LED is separate and always reports the addition carry, even when another operation is selected.

### Gate-level multiplexer implementation

The same shared decoder drives both muxes. First invert the selectors: **q0n = NOT Q0** and **q1n = NOT Q1**.

- D0 = q1n AND q0n
- D1 = q1n AND Q0
- D2 = Q1 AND q0n
- D3 = Q1 AND Q0

For each bit i:

$$
Y_i=(D_0\land S_i)\lor(D_1\land P_i)\lor(D_2\land G_i)\lor(D_3\land R_i)
$$

Written using the actual EveryCircuit wire labels, the two expressions are:

```text
Y0 = (D0 AND s0) OR (D1 AND s0) OR (D2 AND C1) OR (D3 AND R0)
Y1 = (D0 AND s1) OR (D1 AND P1) OR (D2 AND G1) OR (D3 AND R1)
```

We intentionally keep both s0 branches in the low mux, as Muse does, rather than performing a different algebraic simplification. Exactly one D signal is high for a given stable selector setting. This is the same idea as the 2-to-1 multiplexer, extended to four alternatives. If only two-input OR gates are available, combine the four terms with three OR gates per output.

```mermaid
flowchart LR
    Q["Q1, Q0"] --> DEC["Shared 2-to-4 decoder"]
    DEC --> D0["D0"]
    DEC --> D1["D1"]
    DEC --> D2["D2"]
    DEC --> D3["D3"]
    S["Sum bit"] --> A0["AND"]
    D0 --> A0
    P["XOR bit"] --> A1["AND"]
    D1 --> A1
    G["AND bit"] --> A2["AND"]
    D2 --> A2
    R["OR bit"] --> A3["AND"]
    D3 --> A3
    A0 --> O["OR (four terms)"]
    A1 --> O
    A2 --> O
    A3 --> O
    O --> Y["Selected output bit"]
```

**Figure 3.** A 4-to-1 multiplexer made from individual gates. Repeat the four data paths and OR network for the other bit, while sharing the decoder.

## 4. Tinkercad: components and power

Open [Tinkercad Circuits](https://www.tinkercad.com/circuits). The following wiring also applies to the actual DIP ICs on a real breadboard.

### Components

| Reference | IC | Function | Gates used |
|---|---|---|---:|
| U1 | [74HC86](https://www.ti.com/lit/ds/symlink/sn74hc86.pdf) | Four two-input XOR gates | 3 |
| U2 | [74HC08](https://www.ti.com/lit/ds/symlink/sn74hc08.pdf) | Four two-input AND gates | 3 |
| U3 | [74HC32](https://www.ti.com/lit/ds/symlink/sn74hc32.pdf) | Four two-input OR gates | 1 for adder; 3 for ALU |
| U4 | [74HC04](https://www.ti.com/lit/ds/symlink/sn74hc04.pdf) | Six NOT gates — shared selector inversion | 2 |
| U5 | 74HC08 | Four AND gates — shared selector decoder | 4 |
| U6 | 74HC08 | Four AND gates — select bit 0 | 4 |
| U7 | 74HC08 | Four AND gates — select bit 1 | 4 |
| U8 | 74HC32 | Four OR gates — combine bit 0 | 3 |
| U9 | 74HC32 | Four OR gates — combine bit 1 | 3 |

**Why these extra chips?** The preferred [74HC153](https://www.ti.com/lit/ds/symlink/cd74hc153.pdf) dual 4-to-1 multiplexer was not available in the Tinkercad component inventory when checked by the instructor. Instead, we build its equivalent (with both enable inputs active) from AND, OR and NOT gates. The preferred single-IC wiring is retained below for a physical breadboard. The nine-chip Tinkercad circuit and four-chip physical circuit are alternatives, not parts to combine.

Other components:

- Two full-size breadboards (63-column type) and jumper wires. The first is for calculation, the second is for selection. Use the center channels for the ICs; a larger board is acceptable if needed.
- Regulated 5 V power supply, with common ground.
- Four SPDT slide switches for A1, A0, B1, B0; two additional SPDT switches for Q1 and Q0.
- Three high-efficiency LEDs and three 1 kΩ current-limiting resistors.
- One 100 nF decoupling capacitor per IC (three for the adder, nine for the gate-based ALU, or four for the 74HC153 alternative).

Search the Tinkercad component inventory by chip number. The 74HC04, 74HC08 and 74HC32 are standard gate components used in [Tinkercad logic-gate labs](https://sands-mvcc.github.io/elt102/lab05.html). Do not substitute chips of a different pinout without checking their datasheets.


### Two-breadboard layout and power

Keep the exact same Boolean design as the EveryCircuit reference. Split the circuit physically, not logically: the first breadboard calculates every operation in parallel, and the second chooses the result.

```mermaid
flowchart LR
    subgraph A["BREADBOARD A — CALCULATION"]
        direction TB
        IN["Four operand switches<br/>A0 B0 A1 B1"] --> U1["U1 · 74HC86<br/>XOR / sum"]
        IN --> U2["U2 · 74HC08<br/>AND / carry"]
        IN --> U3["U3 · 74HC32<br/>OR / final carry"]
        U2 -->|"C1"| U1
        U1 -->|"P1"| U2
        U2 -->|"G1, T1"| U3
    end
    subgraph B["BREADBOARD B — SELECTION"]
        direction TB
        Q["Q1 Q0 switches"] --> U4["U4 · 74HC04<br/>q1n, q0n"]
        Q --> U5["U5 · 74HC08<br/>Shared decoder"]
        U4 --> U5
        U5 -->|"D0–D3"| U6["U6 · 74HC08<br/>Low mux ANDs"]
        U5 -->|"D0–D3"| U7["U7 · 74HC08<br/>High mux ANDs"]
        U6 --> U8["U8 · 74HC32<br/>Low mux OR tree"]
        U7 --> U9["U9 · 74HC32<br/>High mux OR tree"]
        U8 --> Y0["Y0 LED"]
        U9 --> Y1["Y1 LED"]
        C["c2 LED"]
    end
    U1 -->|"s0"| U6
    U1 -->|"s1, P1"| U7
    U2 -->|"C1"| U6
    U2 -->|"G1"| U7
    U3 -->|"R0"| U6
    U3 -->|"R1"| U7
    U3 -->|"c2"| C
    classDef compute fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef select fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class U1,U2,U3 compute
    class U4,U5,U6,U7,U8,U9 select
    class C carry
```

**Figure 4A.** Two-board partition matching the EveryCircuit design. Signals between the boards are individual wires; see the eight-signal interconnect table in section 7. Both sets of gates work continuously.

#### Suggested physical placement — two full-size 63-column breadboards

This top-view plan assumes upper socket rows a–e, lower rows f–j, and the center trench between e and f. Orient every DIP horizontally, notch toward the left (pin 1 on the lower-left side). Jumper wires can connect to any other socket in the same five-hole strip as a pin — a–e form one strip and f–j form a separate strip in each numbered column.

```text
 BOARD A — CALCULATION                    one full-size breadboard
 +5V  ==============================================================
 GND  --------------------------------------------------------------
      Operand switches (in free strips, not across the chip legs)
 a–e     [ U1 74HC86 ]       [ U2 74HC08 ]       [ U3 74HC32 ]
 trench   < 5–11 >           < 23–29 >           < 41–47 >
 f–j      1       7           1       7           1       7
          XOR / sum           AND / carry         OR / carry
 +5V  ==============================================================
 GND  --------------------------------------------------------------
           | s0, s1, P1, C1, G1, R0, R1, c2 | plus +5V and GND
           v
 BOARD B — SELECTION                      one full-size breadboard
 +5V  ==============================================================
 GND  --------------------------------------------------------------
          Q1 Q0 switches                         Y0 Y1 c2 LEDs
 a–e  [ U4 ]   [ U5 ]   [ U6 ]   [ U7 ]   [ U8 ]   [ U9 ]
 trench 3–9     13–19    23–29    33–39    43–49    53–59
 f–j   NOT      decoder  AND Y0   AND Y1   OR Y0    OR Y1
 +5V  ==============================================================
 GND  --------------------------------------------------------------
```

**Figure 4B.** Suggested component placement (not to scale). Keep each chip across the trench, with its pins in different upper and lower socket strips. The arrows refer to the labeled jumper bundle, not a direct connection of outputs together. In Tinkercad place the input switches and LEDs in free socket strips or alongside the breadboard as space allows.

When the notch faces left, the pin numbers run as follows:

```text
         upper half (row e)
        14 13 12 11 10  9  8
        +-------------------+
  notch (    14-pin IC      |
        +-------------------+
         1  2  3  4  5  6  7
         lower half (row f)
```

| Board | IC | Function | Pin 1 (lower-left) | Pin 7 | Pin 14 (upper-left) | Pin 8 |
|---|---|---|---|---|---|---|
| A | U1 74HC86 | XOR | f5 | f11 | e5 | e11 |
| A | U2 74HC08 | AND | f23 | f29 | e23 | e29 |
| A | U3 74HC32 | OR | f41 | f47 | e41 | e47 |
| B | U4 74HC04 | NOT | f3 | f9 | e3 | e9 |
| B | U5 74HC08 | Decode D0–D3 | f13 | f19 | e13 | e19 |
| B | U6 74HC08 | Low-bit AND paths | f23 | f29 | e23 | e29 |
| B | U7 74HC08 | High-bit AND paths | f33 | f39 | e33 | e39 |
| B | U8 74HC32 | Low-bit OR tree | f43 | f49 | e43 | e49 |
| B | U9 74HC32 | High-bit OR tree | f53 | f59 | e53 | e59 |

If a chip starts at column n, pin 1 is f(n), pin 7 is f(n+6), pin 14 is e(n), and pin 8 is e(n+6). For a wire to pin 3, for example, use a free lower-half socket in column n+2; never insert two leads into one hole. If using a different breadboard or rotating the chips, follow the IC pin numbers rather than the suggested coordinates.

#### Power both breadboards

```mermaid
flowchart LR
    V["Regulated +5 V"] -->|red| AP["Board A + rail"]
    G["Power supply GND"] -->|black| AN["Board A GND rail"]
    AP -->|"red jumper"| BP["Board B + rail"]
    AN -->|"black jumper"| BN["Board B GND rail"]
    AP -->|"pin 14"| AIC["U1–U3"]
    AN -->|"pin 7"| AIC
    BP -->|"pin 14"| BIC["U4–U9"]
    BN -->|"pin 7"| BIC
    classDef volts fill:#fee2e2,stroke:#b91c1c,color:#7f1d1d
    classDef ground fill:#e2e8f0,stroke:#475569,color:#1e293b
    class V,AP,BP volts
    class G,AN,BN ground
```

**Figure 4C.** One shared 5 V supply and common ground. The two boards must share ground or the logic levels are not defined relative to one another.

1. With simulation stopped (or physical power disconnected), connect the 5 V source to board A's positive and negative rails.
2. Connect A's positive rail to B's positive rail with a red jumper; connect A's ground rail to B's ground rail with a black jumper.
3. On each board link the upper and lower positive rails, then the upper and lower ground rails. If any rail is split halfway across, bridge both halves of that rail separately. Never bridge +5 V to GND.
4. On every IC connect pin 14 to +5 V, pin 7 to GND, and place a 100 nF decoupling capacitor between them as close to that IC as practical.
5. The four operand switches belong to board A; Q0 and Q1 belong to board B. Each switch has one outer terminal at +5 V, the other at GND and its common terminal wired to the named input.
6. Before wiring signals, verify that each IC has 5 V between its power pins. Use the signal colors consistently: red = +5 V, black = GND, blue = Q and qn selectors, green = D0–D3, orange = operation data, purple = c2.

### Common 14-pin gate IC pinout

The 74HC86, 74HC08, and 74HC32 share this pin assignment (top view, notch at the top):

```text
           +-----U-----+
      1A  1|           |14 VCC
      1B  2|           |13 4B
      1Y  3|  74HCxx   |12 4A
      2A  4|           |11 4Y
      2B  5|           |10 3B
      2Y  6|           | 9 3A
     GND  7|           | 8 3Y
           +-----------+
```

**Figure 4.** Common quad-gate DIP-14 pin configuration. A and B are gate inputs; Y is the output. See the manufacturer datasheets in the components table.

| Gate | Input pins | Output pin |
|---|---|---|
| Gate 1 | 1, 2 | 3 |
| Gate 2 | 4, 5 | 6 |
| Gate 3 | 9, 10 | 8 |
| Gate 4 | 12, 13 | 11 |

Place U1, U2 and U3 across the center gap of **breadboard A**. U4–U9 go on breadboard B.

| Connection | All three gate ICs |
|---|---|
| +5 V | Pin 14 |
| GND | Pin 7 |
| 100 nF decoupling capacitor | Between 14 and 7 |

Keep unused CMOS inputs tied to a defined logic level (e.g. GND); leave unused outputs disconnected. If a previously unused gate is needed in the ALU, remove its ground ties before connecting active signals.

### Input switches

For each input use an SPDT switch. Its common terminal connects to the relevant logic input. Its two other terminals connect to +5 V and GND.

```text
   +5 V ----o
             \
              o------ Logic input (common)
   GND -----o

   Switch selects either +5 V or GND
```

**Figure 5.** Defined logic inputs using SPDT switches. No input should be left floating.

## 5. Tinkercad: wire the seven-gate adder

### Step 1 — Wire the half adder (bit 0)

| Signal | Wire to |
|---|---|
| A0 | U1 pin 1 and U2 pin 1 |
| B0 | U1 pin 2 and U2 pin 2 |
| s0 = P0 | U1 pin 3 |
| C1 = G0 | U2 pin 3 |

Test these first two gates before moving on:

| A0 | B0 | C1 | s0 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

### Step 2 — Wire the full adder (bit 1)

Calculate P1 and G1:

| Signal | Wire to |
|---|---|
| A1 | U1 pin 4 and U2 pin 4 |
| B1 | U1 pin 5 and U2 pin 5 |
| P1 | U1 pin 6 |
| G1 | U2 pin 6 |

Combine P1 with the carry C1:

| From | To | Signal |
|---|---|---|
| U1 pin 6 | U1 pin 9 | P1 |
| U2 pin 3 | U1 pin 10 | C1 |
| U1 pin 6 | U2 pin 9 | P1 |
| U2 pin 3 | U2 pin 10 | C1 |

Combine the two carry terms:

| From | To | Signal |
|---|---|---|
| U2 pin 6 | U3 pin 1 | G1 |
| U2 pin 8 | U3 pin 2 | T1 |

The results are s0 on U1 pin 3, s1 on U1 pin 8, and c2 on U3 pin 3.

```mermaid
flowchart LR
    A0["A0"] -->|1| X0["U1 XOR gate 1"]
    B0["B0"] -->|2| X0
    A0 -->|1| G0["U2 AND gate 1"]
    B0 -->|2| G0
    X0 -->|"pin 3"| s0["s0 = P0"]
    A1["A1"] -->|4| P1["U1 XOR gate 2"]
    B1["B1"] -->|5| P1
    A1 -->|4| G1["U2 AND gate 2"]
    B1 -->|5| G1
    P1 -->|"6 to 9"| S["U1 XOR gate 3"]
    G0 -->|"3 to 10: C1"| S
    P1 -->|"6 to 9"| T["U2 AND gate 3"]
    G0 -->|"3 to 10: C1"| T
    G1 -->|"6 to 1"| C["U3 OR gate 1"]
    T -->|"8 to 2"| C
    S -->|"pin 8"| s1["s1"]
    C -->|"pin 3"| c2["c2"]
    classDef shared fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class X0,G0,P1,G1 shared
    class C,T,c2 carry
```

**Figure 6.** The seven-gate circuit including physical gate pin numbers. A label such as "6 to 9" means the source IC's output pin 6 goes to the destination IC's input pin 9.

### Step 3 — Connect the three adder LEDs

| LED | IC output |
|---|---|
| s0 | U1 pin 3 |
| s1 | U1 pin 8 |
| c2 | U3 pin 3 |

```text
   IC output ----[ 1 kΩ ]----|>|---- GND
                            LED
```

Connect the LED anode toward the IC output through the resistor; connect its cathode to GND.

For the seven-gate adder alone, unused inputs are U1 pins 12, 13; U2 pins 12, 13; U3 pins 4, 5, 9, 10, 12, 13. Tie these inputs to GND. Unused output pins need not be connected.

### Step 4 — Test all sixteen operand pairs

Every entry is the expected unsigned three-bit result c2 s1 s0.

| A / B | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| 00 | 000 | 001 | 010 | 011 |
| 01 | 001 | 010 | 011 | 100 |
| 10 | 010 | 011 | 100 | 101 |
| 11 | 011 | 100 | 101 | 110 |

Record your EveryCircuit or Tinkercad video before extending the adder, so students can follow the seven-gate construction separately.

## 6. Tinkercad: add the OR operation

Keep the seven existing gates and use two spare OR gates in U3.

**Important:** remove the ground ties from U3 pins 4, 5, 9 and 10 before connecting the active input signals.

| Signal | Connection |
|---|---|
| A0 | U3 pin 4 |
| B0 | U3 pin 5 |
| R0 = A0 OR B0 | U3 pin 6 |
| A1 | U3 pin 9 |
| B1 | U3 pin 10 |
| R1 = A1 OR B1 | U3 pin 8 |

U3 pins 12 and 13 are still unused and should remain tied to GND; output pin 11 stays unused.

### All operation outputs before the multiplexer

| Operation | High bit (bit 1) | Low bit (bit 0) |
|---|---|---|
| ADD | U1 pin 8 | U1 pin 3 |
| XOR | U1 pin 6 | U1 pin 3 |
| AND | U2 pin 6 | U2 pin 3 |
| OR | U3 pin 8 | U3 pin 6 |


## 7. Tinkercad: build the dual multiplexer from gates

> **Tinkercad alternative:** the preferred 74HC153 dual 4-to-1 multiplexer is not available in the instructor's Tinkercad component inventory. Build its function using the six additional ICs U4–U9. Keep U1–U3 and the original adder/OR wiring from sections 5–6 unchanged. This design deliberately uses separate chips for each stage to make the circuit easier for students to follow.

### Step 1 — Place and power the six additional ICs

Arrange the six new ICs on breadboard B, from left to right, using the placement table in section 4. The three original ICs remain on breadboard A:

```mermaid
flowchart LR
    Q["Q1, Q0 switches"] --> I["U4 · 74HC04<br/>Invert selectors"]
    Q --> D["U5 · 74HC08<br/>Decode selectors"]
    I --> D
    D -->|D0 D1 D2 D3| L["U6 · 74HC08<br/>Bit 0 data gates"]
    D -->|D0 D1 D2 D3| H["U7 · 74HC08<br/>Bit 1 data gates"]
    O["U1–U3<br/>Existing ALU signals"] --> L
    O --> H
    L --> LO["U8 · 74HC32<br/>Combine four terms"]
    H --> HO["U9 · 74HC32<br/>Combine four terms"]
    LO --> Y0["Y0 LED"]
    HO --> Y1["Y1 LED"]
    O --> C["c2 carry LED on board B"]
    classDef decoder fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef select fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class I,D decoder
    class L,H,LO,HO select
    class C carry
```

**Figure 7A.** Physical IC organization for the Tinkercad alternative. U4–U5 are shared by both result bits.

Each of the six new ICs has 14 pins. Use the same quad-gate pinout shown in Figure 4 for U5–U9. The 74HC04 inverter has a different signal pinout, shown below.

| IC | Part | Pin 14 | Pin 7 | Capacitor |
|---|---|---|---|---|
| U4 | 74HC04 | +5 V | GND | 100 nF between 14 and 7 |
| U5 | 74HC08 | +5 V | GND | 100 nF between 14 and 7 |
| U6 | 74HC08 | +5 V | GND | 100 nF between 14 and 7 |
| U7 | 74HC08 | +5 V | GND | 100 nF between 14 and 7 |
| U8 | 74HC32 | +5 V | GND | 100 nF between 14 and 7 |
| U9 | 74HC32 | +5 V | GND | 100 nF between 14 and 7 |

Place each DIP across the center gap, notch pointing the same way. Link all +5 V rails together and all ground rails together, including those of the original adder. Check for split power rails. Stop simulation before rewiring.


### Inter-board wiring: eight signals and two power connections

Once board A passes all sixteen addition tests and its R0/R1 gates are connected, wire the following eight **separate** data/carry signals to board B. Connect the power rails first as shown in Figure 4C.

```mermaid
flowchart LR
    subgraph A["Board A — output pins"]
        direction TB
        S0["U1-3 · s0 (P0)"]
        C1["U2-3 · C1 (G0)"]
        R0["U3-6 · R0"]
        S1["U1-8 · s1"]
        P1["U1-6 · P1"]
        G1["U2-6 · G1"]
        R1["U3-8 · R1"]
        C2["U3-3 · c2"]
    end
    subgraph B["Board B — input pins / LED"]
        direction TB
        L0["U6-2 and U6-5"]
        L2["U6-10"]
        L3["U6-13"]
        H0["U7-2"]
        H1["U7-5"]
        H2["U7-10"]
        H3["U7-13"]
        C["c2 terminal → 1 kΩ → LED → GND"]
    end
    S0 -->|s0| L0
    C1 -->|C1| L2
    R0 -->|R0| L3
    S1 -->|s1| H0
    P1 -->|P1| H1
    G1 -->|G1| H2
    R1 -->|R1| H3
    C2 -->|c2| C
    classDef data fill:#ffedd5,stroke:#c2410c,color:#7c2d12
    classDef carry fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class S0,C1,R0,S1,P1,G1,R1,L0,L2,L3,H0,H1,H2,H3 data
    class C2,C carry
```

**Figure 7B.** The eight signal jumpers crossing between the two breadboards. The low ADD and XOR channels share the s0 wire and its local fan-out; all other signal wires are separate. The c2 wire bypasses the multiplexers.

| Jumper | EveryCircuit signal | From board A | Example free source socket | To board B | Example free destination socket |
|---|---|---|---|---|---|
| 1 | s0 (P0) | U1 pin 3 | j7 | U6 pin 2 | j24 |
| 2 | C1 (G0) | U2 pin 3 | j25 | U6 pin 10 | d27 |
| 3 | R0 | U3 pin 6 | j46 | U6 pin 13 | d24 |
| 4 | s1 | U1 pin 8 | d11 | U7 pin 2 | j34 |
| 5 | P1 | U1 pin 6 | j10 | U7 pin 5 | j37 |
| 6 | G1 | U2 pin 6 | j28 | U7 pin 10 | d37 |
| 7 | R1 | U3 pin 8 | d47 | U7 pin 13 | d34 |
| 8 | c2 | U3 pin 3 | j43 | Free terminal strip for carry indicator | j63 |
| Power | +5 V | Positive rail | Any free + socket | Positive rail | Any free + socket |
| Ground | GND | Ground rail | Any free GND socket | Ground rail | Any free GND socket |

**Local fan-out on board B:** connect U6 pin 2 to U6 pin 5 (e.g. i24 to i27). This is one source feeding two inputs. The row letters above are example spare sockets in the same connected strip as each named pin for the placement in Figure 4B; use other free sockets on those same strips if a wire already occupies the example location.

**Carry LED:** board B's lower-half column 63 is a free terminal strip in this layout. Connect its c2 wire to a 1 kΩ resistor, then the LED anode; connect the LED cathode to board B ground. Do not connect c2 to a data-selection input.

Then complete the decoder and both multiplexers using the following tables. All decoder wiring (Q0, Q1, q0n, q1n, D0–D3), mux terms, and OR trees stay on board B. For each data wire in Steps 4–5, those tables describe the same connection already made by this jumper bundle; do not make a duplicate inter-board wire.

### Step 2 — Invert the two selector bits (U4)

```text
            +-----U-----+
   Q0   1A 1|           |14 VCC (+5 V)
  q0n   1Y 2|           |13 6A (GND)
   Q1   2A 3|  74HC04   |12 6Y (NC)
  q1n   2Y 4|           |11 5A (GND)
        3A 5|           |10 5Y (NC)
        3Y 6|           | 9 4A (GND)
       GND 7|           | 8 4Y (NC)
            +-----------+
      pin 5 = GND; pin 6 = NC
```

**Figure 7C.** U4 top view. A = input, Y = output, NC = no connection; q0n and q1n are the inverted selector signals.

Add two SPDT selector switches, Q1 and Q0, as in Figure 5. The common terminal is the signal; the two end terminals go to +5 V and GND.

| From | To | Signal |
|---|---|---|
| Q0 switch common | U4 pin 1 | Q0 |
| Q1 switch common | U4 pin 3 | Q1 |
| GND | U4 pins 5, 9, 11, 13 | All unused inverter inputs |

The inverted signals are q0n at U4 pin 2 and q1n at U4 pin 4. Leave unused output pins 6, 8, 10, 12 disconnected. Do not connect outputs to GND.

### Step 3 — Decode the selectors (U5)

Use four AND gates in the same 74HC08. The four outputs D0–D3 are shared by both multiplexer channels.

| Gate | Input A: source → U5 pin | Input B: source → U5 pin | U5 output | Meaning |
|---|---|---|---|---|
| 1 | U4 pin 4 (q1n) → 1 | U4 pin 2 (q0n) → 2 | pin 3 = D0 | ADD |
| 2 | U4 pin 4 (q1n) → 4 | Q0 switch → 5 | pin 6 = D1 | XOR |
| 3 | Q1 switch → 9 | U4 pin 2 (q0n) → 10 | pin 8 = D2 | AND |
| 4 | Q1 switch → 12 | Q0 switch → 13 | pin 11 = D3 | OR |

```mermaid
flowchart LR
    Q0["Q0 switch"] -->|U4 pin 1| N0["NOT"]
    Q1["Q1 switch"] -->|U4 pin 3| N1["NOT"]
    N0 -->|U4 pin 2| B0["q0n"]
    N1 -->|U4 pin 4| B1["q1n"]
    B1 -->|U5 pin 1| A0["AND gate 1"]
    B0 -->|U5 pin 2| A0
    B1 -->|U5 pin 4| A1["AND gate 2"]
    Q0 -->|U5 pin 5| A1
    Q1 -->|U5 pin 9| A2["AND gate 3"]
    B0 -->|U5 pin 10| A2
    Q1 -->|U5 pin 12| A3["AND gate 4"]
    Q0 -->|U5 pin 13| A3
    A0 -->|U5 pin 3| D0["D0 · ADD"]
    A1 -->|U5 pin 6| D1["D1 · XOR"]
    A2 -->|U5 pin 8| D2["D2 · AND"]
    A3 -->|U5 pin 11| D3["D3 · OR"]
```

**Figure 7D.** Shared 2-to-4 selector decoder. All four outputs are generated at once, but exactly one is HIGH at a stable selector setting.

Test this stage before continuing. Use a logic probe, or temporarily connect an LED through a 1 kΩ resistor to each output (remove temporary indicators when done).

| Q1 | Q0 | D0 (U5-3) | D1 (U5-6) | D2 (U5-8) | D3 (U5-11) |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 |

### Step 4 — Wire the low-bit multiplexer data gates (U6)

Each AND gate passes one result bit only when its matching operation is selected.

| Operation | Decoder wire → U6 input pin | Data wire → U6 input pin | Output term |
|---|---|---|---|
| ADD | U5 pin 3 (D0) → 1 | U1 pin 3 (s0) → 2 | U6 pin 3 = L0 |
| XOR | U5 pin 6 (D1) → 4 | U1 pin 3 (s0/P0) → 5 | U6 pin 6 = L1 |
| AND | U5 pin 8 (D2) → 9 | U2 pin 3 (C1/G0) → 10 | U6 pin 8 = L2 |
| OR | U5 pin 11 (D3) → 12 | U3 pin 6 (R0) → 13 | U6 pin 11 = L3 |

Both U6 pins 2 and 5 connect to U1 pin 3: s0 and P0 are the same signal. Do not create a second XOR gate.

### Step 5 — Wire the high-bit multiplexer data gates (U7)

| Operation | Decoder wire → U7 input pin | Data wire → U7 input pin | Output term |
|---|---|---|---|
| ADD | U5 pin 3 (D0) → 1 | U1 pin 8 (s1) → 2 | U7 pin 3 = H0 |
| XOR | U5 pin 6 (D1) → 4 | U1 pin 6 (P1) → 5 | U7 pin 6 = H1 |
| AND | U5 pin 8 (D2) → 9 | U2 pin 6 (G1) → 10 | U7 pin 8 = H2 |
| OR | U5 pin 11 (D3) → 12 | U3 pin 8 (R1) → 13 | U7 pin 11 = H3 |

Each U5 output now fans out to two inputs: one on U6 and one on U7. The outputs of U6 and U7 must never be directly joined.

### Step 6 — Combine the four terms with OR gates (U8 and U9)

A four-input OR is implemented as three two-input OR gates. The first two OR gates combine pairs of terms; the third combines those results.

| IC / gate | Source → input pin A | Source → input pin B | Output |
|---|---|---|---|
| U8 gate 1 | U6 pin 3 (L0) → 1 | U6 pin 6 (L1) → 2 | U8 pin 3 |
| U8 gate 2 | U6 pin 8 (L2) → 4 | U6 pin 11 (L3) → 5 | U8 pin 6 |
| U8 gate 3 | U8 pin 3 → 9 | U8 pin 6 → 10 | **U8 pin 8 = Y0** |
| U9 gate 1 | U7 pin 3 (H0) → 1 | U7 pin 6 (H1) → 2 | U9 pin 3 |
| U9 gate 2 | U7 pin 8 (H2) → 4 | U7 pin 11 (H3) → 5 | U9 pin 6 |
| U9 gate 3 | U9 pin 3 → 9 | U9 pin 6 → 10 | **U9 pin 8 = Y1** |

Tie pins 12 and 13 of both U8 and U9 to GND. Leave their unused output pin 11 disconnected.

```mermaid
flowchart LR
    D0["U5-3 · D0"] -->|U6-1| A0["AND"]
    D1["U5-6 · D1"] -->|U6-4| A1["AND"]
    D2["U5-8 · D2"] -->|U6-9| A2["AND"]
    D3["U5-11 · D3"] -->|U6-12| A3["AND"]
    P["U1-3 · s0 = P0"] -->|U6-2| A0
    P -->|U6-5| A1
    G["U2-3 · C1 (G0)"] -->|U6-10| A2
    R["U3-6 · R0"] -->|U6-13| A3
    A0 -->|"U6-3 → U8-1"| O0["OR 1"]
    A1 -->|"U6-6 → U8-2"| O0
    A2 -->|"U6-8 → U8-4"| O1["OR 2"]
    A3 -->|"U6-11 → U8-5"| O1
    O0 -->|"U8-3 → U8-9"| O2["OR 3"]
    O1 -->|"U8-6 → U8-10"| O2
    O2 -->|"U8-8"| Y["Y0"]
    classDef gate fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    class A0,A1,A2,A3,O0,O1,O2 gate
```

**Figure 8A.** Complete low-bit channel, labeled with actual chip and pin numbers.

```mermaid
flowchart LR
    D0["U5-3 · D0"] -->|U7-1| A0["AND"]
    D1["U5-6 · D1"] -->|U7-4| A1["AND"]
    D2["U5-8 · D2"] -->|U7-9| A2["AND"]
    D3["U5-11 · D3"] -->|U7-12| A3["AND"]
    S["U1-8 · s1"] -->|U7-2| A0
    P["U1-6 · P1"] -->|U7-5| A1
    G["U2-6 · G1"] -->|U7-10| A2
    R["U3-8 · R1"] -->|U7-13| A3
    A0 -->|"U7-3 → U9-1"| O0["OR 1"]
    A1 -->|"U7-6 → U9-2"| O0
    A2 -->|"U7-8 → U9-4"| O1["OR 2"]
    A3 -->|"U7-11 → U9-5"| O1
    O0 -->|"U9-3 → U9-9"| O2["OR 3"]
    O1 -->|"U9-6 → U9-10"| O2
    O2 -->|"U9-8"| Y["Y1"]
    classDef gate fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    class A0,A1,A2,A3,O0,O1,O2 gate
```

**Figure 8B.** Complete high-bit channel. The same decoded selector wires feed the corresponding low- and high-bit gates.

### Step 7 — Move the output LEDs

Disconnect the s0 and s1 indicator resistors from board A (keep the operation signal wires connected to U6/U7). Place all three final LEDs on board B; move the carry LED there too, maintaining its separate c2 signal from U3 pin 3 via the inter-board jumper.

| LED label | Connection |
|---|---|
| Y0 | U8 pin 8 → 1 kΩ resistor → LED anode; cathode to GND |
| Y1 | U9 pin 8 → 1 kΩ resistor → LED anode; cathode to GND |
| ADD carry c2 | U3 pin 3 → board B c2 terminal strip → 1 kΩ resistor → LED anode; cathode to board B GND |

Carry c2 remains the addition carry for all selector settings, just as in the original lesson.

### Complete nine-chip pin-by-pin checklist

Every pin is accounted for below. The column heading is the physical pin number. A chip-pin reference such as U1-3 means connect to pin 3 of U1; named output signals are sources for other wires. NC means leave the output unconnected. The 100 nF capacitors go between pins 14 and 7 of every chip.

| IC | 1 | 2 | 3 | 4 | 5 | 6 | 7 (GND) |
|---|---|---|---|---|---|---|---|
| U1 74HC86 | A0 | B0 | s0/P0 out | A1 | B1 | P1 out | GND |
| U2 74HC08 | A0 | B0 | C1/G0 out | A1 | B1 | G1 out | GND |
| U3 74HC32 | U2-6 | U2-8 | c2 out | A0 | B0 | R0 out | GND |
| U4 74HC04 | Q0 | q0n out | Q1 | q1n out | GND | NC | GND |
| U5 74HC08 | U4-4 | U4-2 | D0 out | U4-4 | Q0 | D1 out | GND |
| U6 74HC08 | U5-3 | U1-3 | L0 out | U5-6 | U1-3 | L1 out | GND |
| U7 74HC08 | U5-3 | U1-8 | H0 out | U5-6 | U1-6 | H1 out | GND |
| U8 74HC32 | U6-3 | U6-6 | pair 0 out | U6-8 | U6-11 | pair 1 out | GND |
| U9 74HC32 | U7-3 | U7-6 | pair 0 out | U7-8 | U7-11 | pair 1 out | GND |

| IC | 8 | 9 | 10 | 11 | 12 | 13 | 14 (VCC) |
|---|---|---|---|---|---|---|---|
| U1 74HC86 | s1 out | U1-6 | U2-3 | NC | GND | GND | +5 V |
| U2 74HC08 | T1 out | U1-6 | U2-3 | NC | GND | GND | +5 V |
| U3 74HC32 | R1 out | A1 | B1 | NC | GND | GND | +5 V |
| U4 74HC04 | NC | GND | NC | GND | NC | GND | +5 V |
| U5 74HC08 | D2 out | Q1 | U4-2 | D3 out | Q1 | Q0 | +5 V |
| U6 74HC08 | L2 out | U5-8 | U2-3 | L3 out | U5-11 | U3-6 | +5 V |
| U7 74HC08 | H2 out | U5-8 | U2-6 | H3 out | U5-11 | U3-8 | +5 V |
| U8 74HC32 | Y0 out | U8-3 | U8-6 | NC | GND | GND | +5 V |
| U9 74HC32 | Y1 out | U9-3 | U9-6 | NC | GND | GND | +5 V |

For wiring clarity, use red for +5 V, black for GND, blue for selector signals, green for decoded outputs, orange for data/result wires and purple for c2. Label each chip in Tinkercad before connecting it.

### Step 8 — Test the gate-based multiplexer

Start with A = 11 and B = 01. At each selector setting, check (1) the four decoded D outputs, (2) the four selected terms for each bit and (3) the two final LEDs. For example, with Q1 Q0 = 10, only D2 is HIGH; U6-8 is 1 (C1/G0), U7-8 is 0 (G1), and the OR trees give Y1 Y0 = 01.

If a result is wrong, first check the shared decoder, then the matching AND output, then the OR tree. Complete all 64 cases from section 8 before recording.

## Optional: use a 74HC153 on a physical breadboard

**Alternative build only:** If you have the actual 74HC153 IC, use the original U1–U3 circuit and one 74HC153 as U4. Do not install U4–U9 from the gate-based design above. The integrated version is preferred when the component is available.

The 74HC153 contains **two 4-to-1 multiplexers** with common selector inputs A and B. Use one channel for each result bit. The IC input names A and B mean selectors here; they are not the two operands of our ALU.

See the [Texas Instruments 74HC153 data sheet](https://www.ti.com/lit/ds/symlink/cd74hc153.pdf), particularly pin configuration and device functional modes.

### 74HC153 pinout — top view

```text
           +-----U-----+
     /1G  1|           |16 VCC
       B  2|           |15 /2G
     1C3  3|  74HC153  |14 A
     1C2  4|           |13 2C3
     1C1  5|           |12 2C2
     1C0  6|           |11 2C1
      1Y  7|           |10 2C0
     GND  8|           | 9 2Y
           +-----------+
```

**Figure 7E.** DIP-16 pin configuration. /1G and /2G are independent active-low enables. A (pin 14) is the low selector bit; B (pin 2) is the high selector bit.

### Step 1 — Power and enable

| U4 pin | Connect to | Purpose |
|---|---|---|
| 16 | +5 V | VCC |
| 8 | GND | Ground |
| 1 | GND | Enable multiplexer 1 (active-low) |
| 15 | GND | Enable multiplexer 2 (active-low) |

Place a 100 nF decoupling capacitor between pins 16 and 8.

### Step 2 — Select operation

Connect two additional SPDT switches just as in Figure 5.

| Switch | U4 pin | IC selector |
|---|---|---|
| Q0 | 14 | A (LSB) |
| Q1 | 2 | B (MSB) |

| Q1 | Q0 | Selected channel | Operation |
|---|---|---|---|
| 0 | 0 | C0 | ADD |
| 0 | 1 | C1 | XOR |
| 1 | 0 | C2 | AND |
| 1 | 1 | C3 | OR |

Here C0–C3 name the IC's data input channels, not arithmetic carry signals. The arithmetic carry output is c2.

### Step 3 — Wire multiplexer 1 (bit 0)

| Operation | Source | U4 pin | Data input |
|---|---|---|---|
| ADD | U1 pin 3 (s0) | 6 | 1C0 |
| XOR | U1 pin 3 (s0/P0) | 5 | 1C1 |
| AND | U2 pin 3 (C1/G0) | 4 | 1C2 |
| OR | U3 pin 6 (R0) | 3 | 1C3 |

Output **Y0 = U4 pin 7**.

The low-bit ADD and XOR channels share exactly the same wire, because s0 = P0. Connect the source to both pins 6 and 5.

### Step 4 — Wire multiplexer 2 (bit 1)

| Operation | Source | U4 pin | Data input |
|---|---|---|---|
| ADD | U1 pin 8 (s1) | 10 | 2C0 |
| XOR | U1 pin 6 (P1) | 11 | 2C1 |
| AND | U2 pin 6 (G1) | 12 | 2C2 |
| OR | U3 pin 8 (R1) | 13 | 2C3 |

Output **Y1 = U4 pin 9**.

```mermaid
flowchart LR
    s0["U1 pin 3: s0 = P0"] -->|"pin 6: ADD"| M0["U4 MUX 1 — bit 0"]
    s0 -->|"pin 5: XOR"| M0
    G0["U2 pin 3: C1 (G0)"] -->|"pin 4: AND"| M0
    R0["U3 pin 6: R0"] -->|"pin 3: OR"| M0
    s1["U1 pin 8: s1"] -->|"pin 10: ADD"| M1["U4 MUX 2 — bit 1"]
    P1["U1 pin 6: P1"] -->|"pin 11: XOR"| M1
    G1["U2 pin 6: G1"] -->|"pin 12: AND"| M1
    R1["U3 pin 8: R1"] -->|"pin 13: OR"| M1
    Q0["Q0: U4 pin 14"] --> M0
    Q0 --> M1
    Q1["Q1: U4 pin 2"] --> M0
    Q1 --> M1
    M0 -->|"pin 7"| Y0["Y0"]
    M1 -->|"pin 9"| Y1["Y1"]
    c2["U3 pin 3: c2"] --> LED["Separate ADD carry LED"]
    classDef mux fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef shared fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class M0,M1,Q0,Q1 mux
    class s0,G0,P1,G1 shared
    class c2,LED carry
```

**Figure 8C.** Complete physical connections from operation outputs to the dual multiplexer. The enable and power connections are specified separately above.

### Step 5 — Move the output LEDs

Disconnect the s0 and s1 indicator LEDs from the adder, then reconnect through their existing current-limiting resistors to the selected ALU outputs.

| LED | Connection |
|---|---|
| Y0 | U4 pin 7 through 1 kΩ resistor |
| Y1 | U4 pin 9 through 1 kΩ resistor |
| ADD carry c2 | U3 pin 3 through 1 kΩ resistor (unchanged) |

The two bits Y1 Y0 are the selected result rather than exclusively the sum. The separate ADD carry LED still indicates the adder's carry even if XOR, AND, or OR is selected. If an operation-specific carry flag is required, gate c2 with an ADD-selected signal.

### Complete wiring checklist

This summary lists every active input and the defined state of unused inputs on all four ICs. It is suitable for checking against a breadboard before starting simulation.

| IC | Pins | Connected signal |
|---|---|---|
| U1 74HC86 | 1, 2 | A0, B0 |
| U1 | 4, 5 | A1, B1 |
| U1 | 9, 10 | P1 (U1-6), C1 (U2-3) |
| U1 | 12, 13 | GND |
| U1 | 14, 7 | +5 V, GND |
| U2 74HC08 | 1, 2 | A0, B0 |
| U2 | 4, 5 | A1, B1 |
| U2 | 9, 10 | P1 (U1-6), C1 (U2-3) |
| U2 | 12, 13 | GND |
| U2 | 14, 7 | +5 V, GND |
| U3 74HC32 | 1, 2 | G1 (U2-6), T1 (U2-8) |
| U3 | 4, 5 | A0, B0 |
| U3 | 9, 10 | A1, B1 |
| U3 | 12, 13 | GND |
| U3 | 14, 7 | +5 V, GND |
| U4 74HC153 | 1, 15, 8 | GND |
| U4 | 16 | +5 V |
| U4 | 2, 14 | Q1, Q0 |
| U4 | 6, 5 | s0/P0 (both from U1-3) |
| U4 | 4 | G0 (U2-3) |
| U4 | 3 | R0 (U3-6) |
| U4 | 10 | s1 (U1-8) |
| U4 | 11 | P1 (U1-6) |
| U4 | 12 | G1 (U2-6) |
| U4 | 13 | R1 (U3-8) |

All output pins used as sources are listed above in their respective wiring tables. Unused outputs U1-11, U2-11, U3-11 remain disconnected. Connect one 100 nF capacitor across each IC's power pins.

## 8. Test the completed ALU

Set A = 11 (3) and B = 01 (1). Leave these operands unchanged and change only Q1 and Q0.

| Q1 Q0 | Operation | Result Y1 Y0 | Separate ADD carry c2 |
|---|---|---|---|
| 00 | ADD | 00 | 1 |
| 01 | XOR | 10 | 1 |
| 10 | AND | 01 | 1 |
| 11 | OR | 11 | 1 |

ADD has produced 100 (4), which needs three bits. The two-bit output is 00, with the separate carry LED on.

```mermaid
flowchart LR
    subgraph Input["Fixed operands A=11, B=01"]
        ADD["ADD = 00; carry = 1"]
        XOR["XOR = 10"]
        AND["AND = 01"]
        OR["OR = 11"]
    end
    ADD -->|"00"| M["Two-bit result selector"]
    XOR -->|"01"| M
    AND -->|"10"| M
    OR -->|"11"| M
    Q["Q1 Q0 = 10"] --> M
    M ==>|"AND selected"| Y["Y1 Y0 = 01"]
    ADD -->|"Carry = 1"| C["ADD carry LED"]
    classDef selected fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    class AND,Y,Q selected
```

**Figure 9.** Example selection: Q1 Q0 = 10 chooses bitwise AND while the arithmetic result is still calculated in parallel.

For a thorough test, try all 16 input pairs at each of the four selector settings (64 cases). Compare Y1 Y0 with the relevant operation using the following expected formulas:

| Operation | Expected unsigned output (decimal) |
|---|---|
| ADD | (A + B) modulo 4 |
| XOR | A bitwise XOR B |
| AND | A bitwise AND B |
| OR | A bitwise OR B |

c2 equals 1 exactly when A + B is 4 or greater. It is an unsigned addition carry, not automatically a signed overflow flag or a carry from bitwise operations.

## 9. Classroom discussion

The adder needs only seven arithmetic gates, compared with ten for two standard full adders. The OR operation adds two gates. We reuse the XOR and AND results already inside the adder. The gate-based Tinkercad version reveals the additional logic hidden inside the preferred 74HC153.

| Resource | Tinkercad gate version | Physical 74HC153 version |
|---|---:|---:|
| Arithmetic gates | 7 | 7 |
| Extra bitwise OR gates | 2 | 2 |
| Shared mux decoder NOT gates | 2 | Internal |
| Shared mux decoder AND gates | 4 | Internal |
| Mux data-path AND gates | 8 | Internal |
| Mux OR gates | 6 | Internal |
| 4-to-1 multiplexer channels | 2 | 2 |
| IC packages | 9 | 4 |

The gate-based design uses 20 additional gates for its multiplexer stage (29 active gates total) and illustrates the same selection behavior as the integrated circuit with both active-low enables grounded. Nine packages are the minimum for this exact gate arrangement with the specified 74HC86, 74HC08, 74HC32 and 74HC04: 3 XOR, 15 AND, 9 OR and 2 NOT gates. We keep the original EveryCircuit architecture rather than further simplifying it into a different ALU. Breadboard A holds the calculation stage and breadboard B holds the selection stage.

Ask students:

1. Why can the least-significant adder be a half adder?
2. Which three gates did we eliminate?
3. Why do the ADD and XOR channels share the low-bit signal?
4. Why does the second stage still require a full adder?
5. Do the operation results stop being calculated when their multiplexer channel is not selected?
6. Why would a variable initial carry-in change our design?

### Verification notes

The wiring and selector table follow the manufacturer's datasheets. The expected cases follow the seven-gate Boolean model. The gate-based alternative has been checked programmatically for all 64 operand and selector combinations, including the decoder and carry, using the listed gate pin mappings, and the actual shared EveryCircuit schematic has been visually compared with this architecture. The two-breadboard Tinkercad layout and its physical wiring have not yet been simulated or physically built. The instructor reports that the 74HC153 is unavailable in Tinkercad; other component availability can vary. The two-board layout is a suggested physical placement, not a new Boolean simplification. Inspect the AI-generated schematic, compare its connections with the diagrams, and run all test cases before using it as a classroom demonstration.

