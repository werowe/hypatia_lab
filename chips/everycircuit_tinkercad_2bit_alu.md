# Build a 2-bit ALU in EveryCircuit and Tinkercad

*Hypatia Academy — How Computers Work from the Ground Up*

This practical lesson accompanies [Simplifying the Adder](simplifying_the_adder.md) and the [interactive multiplexer simulator](https://werowe.github.io/walkercodetutorials/multiplexer.html). Build and test a seven-gate adder first, then reuse its internal XOR and AND signals to construct a four-operation ALU.

## Table of contents

- [1. Circuit design](#1-circuit-design)
- [2. EveryCircuit: build the adder](#2-everycircuit-build-the-adder)
- [3. EveryCircuit: add the multiplexers](#3-everycircuit-add-the-multiplexers)
- [4. Tinkercad: components and power](#4-tinkercad-components-and-power)
- [5. Tinkercad: wire the seven-gate adder](#5-tinkercad-wire-the-seven-gate-adder)
- [6. Tinkercad: add the OR operation](#6-tinkercad-add-the-or-operation)
- [7. Tinkercad: wire the 74HC153 dual multiplexer](#7-tinkercad-wire-the-74hc153-dual-multiplexer)
- [8. Test the completed ALU](#8-test-the-completed-alu)
- [9. Classroom discussion](#9-classroom-discussion)

## 1. Circuit design

Let the unsigned 2-bit operands be A = A1 A0 and B = B1 B0. Bit 0 is the least-significant bit. Because the initial carry-in is permanently zero, the bit-0 adder can be a half adder. Bit 1 still needs a full adder, since C1 can be either zero or one.

| Stage | Signal | Equation |
|---|---|---|
| Bit 0 | P0 = S0 | A0 XOR B0 |
| Bit 0 | G0 = C1 | A0 AND B0 |
| Bit 1 | P1 | A1 XOR B1 |
| Bit 1 | G1 | A1 AND B1 |
| Bit 1 | S1 | P1 XOR C1 |
| Bit 1 | T1 | P1 AND C1 |
| Bit 1 | C2 | G1 OR T1 |

The complete unsigned addition result is C2 S1 S0. Only seven two-input gates are needed: three XOR, three AND, and one OR.

```mermaid
flowchart LR
    subgraph L["Bit 0: half adder"]
        A0["A0"] --> X0["XOR"]
        B0["B0"] --> X0
        A0 --> G0["AND"]
        B0 --> G0
    end
    X0 --> S0["S0 = P0"]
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
    X1 --> S1["S1"]
    O1 --> C2["C2"]
    classDef shared fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class X0,G0,P1,G1 shared
    class T1,O1,C2 carry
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
C2, S1, S0.

Bit 0 must be a half adder:
S0 = P0 = A0 XOR B0
C1 = G0 = A0 AND B0

Bit 1 must be a full adder:
P1 = A1 XOR B1
G1 = A1 AND B1
S1 = P1 XOR C1
T1 = P1 AND C1
C2 = G1 OR T1

Connect C1 to both the second XOR and second AND of the full adder.

Use defined 0 V and 5 V logic inputs, appropriate LED current-limiting
resistors, and clearly label intermediate signals.

Arrange the schematic from left to right, separating the half adder and
full adder. Do not use a dedicated adder IC. Do not duplicate gates or
add a multiplexer yet.

Set A=11 and B=01 initially; the correct output C2 S1 S0 is 100.
```

Check the AI-generated circuit against Figure 1. In particular, verify that the carry C1 is connected to two gate inputs in the next stage. Save the seven-gate version before asking Muse to modify it.

The expected tests include:

| A | B | C2 S1 S0 | Decimal |
|---|---|---|---:|
| 01 | 01 | 010 | 2 |
| 11 | 01 | 100 | 4 |
| 11 | 11 | 110 | 6 |

## 3. EveryCircuit: add the multiplexers

The next step is to extend the existing adder rather than duplicate its gate network.

### Prompt 2 — Extend the adder to a four-operation ALU

With the existing adder open, copy the following prompt into Muse AI:

```text
Extend my existing seven-gate 2-bit adder into a 2-bit arithmetic logic
unit (ALU).

Preserve the existing adder, input switches and intermediate signals.

Support four operations: ADD, XOR, AND and OR.

Reuse P0 and P1 for XOR and G0 and G1 for AND. Do not duplicate these
gates. Add only two OR gates to calculate A0 OR B0 and A1 OR B1.

Construct two 4-to-1 multiplexers using AND, OR and NOT gates if
dedicated multiplexer components are unavailable.

Use two shared selector switches Q1 and Q0. The selection mapping must
be 00=ADD, 01=XOR, 10=AND, 11=OR.

Connect S0, P0, G0 and the low-bit OR result to the first multiplexer.
Connect S1, P1, G1 and the high-bit OR result to the second multiplexer.

Share the selection decoder between both multiplexers. Connect the
multiplexer outputs to LEDs Y1 and Y0. Retain the separate ADD carry-out
LED C2.

Clearly label all signals, organize the circuit from left to right,
and avoid unnecessary crossing wires.

Initialize A=11 and B=01. Verify expected outputs ADD=00 with carry=1,
XOR=10, AND=01 and OR=11.
```

### Sharing the computation

| Selector Q1 Q0 | Operation | Bit 1 | Bit 0 |
|---|---|---|---|
| 00 | ADD | S1 | S0 |
| 01 | XOR | P1 | P0 |
| 10 | AND | G1 | G0 |
| 11 | OR | OR1 = A1 OR B1 | OR0 = A0 OR B0 |

Because S0 = P0, two input channels of the low-bit multiplexer share the same wire.

```mermaid
flowchart LR
    A["A1 A0"] --> L["Shared arithmetic and logic"]
    B["B1 B0"] --> L
    L -->|"S0, P0, G0, OR0"| M0["MUX 0: four inputs"]
    L -->|"S1, P1, G1, OR1"| M1["MUX 1: four inputs"]
    Q["Q1 Q0: shared selectors"] --> M0
    Q --> M1
    M0 --> Y0["Y0 LED"]
    M1 --> Y1["Y1 LED"]
    L -->|"C2"| C["ADD carry LED"]
    classDef mux fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef logic fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class M0,M1,Q mux
    class L logic
    class C carry
```

**Figure 2.** Both mux channels use the same selector switches. The carry LED is separate and always reports the addition carry, even when another operation is selected.

### Gate-level multiplexer implementation

If building the muxes from individual gates, share the four decoded selector signals:

- E0 = NOT Q1 AND NOT Q0
- E1 = NOT Q1 AND Q0
- E2 = Q1 AND NOT Q0
- E3 = Q1 AND Q0

For each bit i:

$$
Y_i=(E_0\land S_i)\lor(E_1\land P_i)\lor(E_2\land G_i)\lor(E_3\land OR_i)
$$

Exactly one E signal is high for a given selector setting. This is the same idea as the 2-to-1 multiplexer, extended to four alternatives. If only two-input OR gates are available, combine the four terms with three OR gates per output.

```mermaid
flowchart LR
    Q["Q1, Q0"] --> DEC["Shared 2-to-4 decoder"]
    DEC --> E0["E0"]
    DEC --> E1["E1"]
    DEC --> E2["E2"]
    DEC --> E3["E3"]
    S["Sum bit"] --> A0["AND"]
    E0 --> A0
    P["XOR bit"] --> A1["AND"]
    E1 --> A1
    G["AND bit"] --> A2["AND"]
    E2 --> A2
    R["OR bit"] --> A3["AND"]
    E3 --> A3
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
| U4 | [74HC153](https://www.ti.com/lit/ds/symlink/sn74hc153.pdf) | Dual 4-to-1 multiplexer | Both channels |

Other components:

- Breadboard and jumper wires.
- Regulated 5 V power supply, with common ground.
- Four SPDT slide switches for A1, A0, B1, B0; two additional SPDT switches for Q1 and Q0.
- Three high-efficiency LEDs and three 1 kΩ current-limiting resistors.
- One 100 nF decoupling capacitor per IC (three for the adder, four for the full ALU).

Check the Tinkercad component inventory before building. Availability of these exact ICs in Tinkercad is not confirmed. If an IC is unavailable, build its function from available discrete logic gates, or use the pinout for a real breadboard. Do not substitute chips of a different pinout without checking their datasheets.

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

Place U1, U2 and U3 across the center gap of the breadboard.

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
| S0 = P0 | U1 pin 3 |
| C1 = G0 | U2 pin 3 |

Test these first two gates before moving on:

| A0 | B0 | C1 | S0 |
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

The results are S0 on U1 pin 3, S1 on U1 pin 8, and C2 on U3 pin 3.

```mermaid
flowchart LR
    A0["A0"] -->|1| X0["U1 XOR gate 1"]
    B0["B0"] -->|2| X0
    A0 -->|1| G0["U2 AND gate 1"]
    B0 -->|2| G0
    X0 -->|"pin 3"| S0["S0 = P0"]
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
    S -->|"pin 8"| S1["S1"]
    C -->|"pin 3"| C2["C2"]
    classDef shared fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class X0,G0,P1,G1 shared
    class C,T,C2 carry
```

**Figure 6.** The seven-gate circuit including physical gate pin numbers. A label such as "6 to 9" means the source IC's output pin 6 goes to the destination IC's input pin 9.

### Step 3 — Connect the three adder LEDs

| LED | IC output |
|---|---|
| S0 | U1 pin 3 |
| S1 | U1 pin 8 |
| C2 | U3 pin 3 |

```text
   IC output ----[ 1 kΩ ]----|>|---- GND
                            LED
```

Connect the LED anode toward the IC output through the resistor; connect its cathode to GND.

For the seven-gate adder alone, unused inputs are U1 pins 12, 13; U2 pins 12, 13; U3 pins 4, 5, 9, 10, 12, 13. Tie these inputs to GND. Unused output pins need not be connected.

### Step 4 — Test all sixteen operand pairs

Every entry is the expected unsigned three-bit result C2 S1 S0.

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
| OR0 = A0 OR B0 | U3 pin 6 |
| A1 | U3 pin 9 |
| B1 | U3 pin 10 |
| OR1 = A1 OR B1 | U3 pin 8 |

U3 pins 12 and 13 are still unused and should remain tied to GND; output pin 11 stays unused.

### All operation outputs before the multiplexer

| Operation | High bit (bit 1) | Low bit (bit 0) |
|---|---|---|
| ADD | U1 pin 8 | U1 pin 3 |
| XOR | U1 pin 6 | U1 pin 3 |
| AND | U2 pin 6 | U2 pin 3 |
| OR | U3 pin 8 | U3 pin 6 |

## 7. Tinkercad: wire the 74HC153 dual multiplexer

The 74HC153 contains **two 4-to-1 multiplexers** with common selector inputs A and B. Use one channel for each result bit. The IC input names A and B mean selectors here; they are not the two operands of our ALU.

See the [Texas Instruments 74HC153 data sheet](https://www.ti.com/lit/ds/symlink/sn74hc153.pdf), particularly pin configuration and device functional modes.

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

**Figure 7.** DIP-16 pin configuration. /1G and /2G are independent active-low enables. A (pin 14) is the low selector bit; B (pin 2) is the high selector bit.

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

Here C0–C3 name the IC's data input channels, not arithmetic carry signals.

### Step 3 — Wire multiplexer 1 (bit 0)

| Operation | Source | U4 pin | Data input |
|---|---|---|---|
| ADD | U1 pin 3 (S0) | 6 | 1C0 |
| XOR | U1 pin 3 (P0) | 5 | 1C1 |
| AND | U2 pin 3 (G0) | 4 | 1C2 |
| OR | U3 pin 6 (OR0) | 3 | 1C3 |

Output **Y0 = U4 pin 7**.

The low-bit ADD and XOR channels share exactly the same wire, because S0 = P0. Connect the source to both pins 6 and 5.

### Step 4 — Wire multiplexer 2 (bit 1)

| Operation | Source | U4 pin | Data input |
|---|---|---|---|
| ADD | U1 pin 8 (S1) | 10 | 2C0 |
| XOR | U1 pin 6 (P1) | 11 | 2C1 |
| AND | U2 pin 6 (G1) | 12 | 2C2 |
| OR | U3 pin 8 (OR1) | 13 | 2C3 |

Output **Y1 = U4 pin 9**.

```mermaid
flowchart LR
    S0["U1 pin 3: S0 = P0"] -->|"pin 6: ADD"| M0["U4 MUX 1 — bit 0"]
    S0 -->|"pin 5: XOR"| M0
    G0["U2 pin 3: G0"] -->|"pin 4: AND"| M0
    OR0["U3 pin 6: OR0"] -->|"pin 3: OR"| M0
    S1["U1 pin 8: S1"] -->|"pin 10: ADD"| M1["U4 MUX 2 — bit 1"]
    P1["U1 pin 6: P1"] -->|"pin 11: XOR"| M1
    G1["U2 pin 6: G1"] -->|"pin 12: AND"| M1
    OR1["U3 pin 8: OR1"] -->|"pin 13: OR"| M1
    Q0["Q0: U4 pin 14"] --> M0
    Q0 --> M1
    Q1["Q1: U4 pin 2"] --> M0
    Q1 --> M1
    M0 -->|"pin 7"| Y0["Y0"]
    M1 -->|"pin 9"| Y1["Y1"]
    C2["U3 pin 3: C2"] --> LED["Separate ADD carry LED"]
    classDef mux fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef shared fill:#ccfbf1,stroke:#0f766e,color:#134e4a
    classDef carry fill:#fef3c7,stroke:#b45309,color:#78350f
    class M0,M1,Q0,Q1 mux
    class S0,G0,P1,G1 shared
    class C2,LED carry
```

**Figure 8.** Complete physical connections from operation outputs to the dual multiplexer. The enable and power connections are specified separately above.

### Step 5 — Move the output LEDs

Disconnect the S0 and S1 indicator LEDs from the adder, then reconnect through their existing current-limiting resistors to the selected ALU outputs.

| LED | Connection |
|---|---|
| Y0 | U4 pin 7 through 1 kΩ resistor |
| Y1 | U4 pin 9 through 1 kΩ resistor |
| ADD carry C2 | U3 pin 3 through 1 kΩ resistor (unchanged) |

The two bits Y1 Y0 are the selected result rather than exclusively the sum. The separate ADD carry LED still indicates the adder's carry even if XOR, AND, or OR is selected. If an operation-specific carry flag is required, gate C2 with an ADD-selected signal.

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
| U4 | 6, 5 | S0/P0 (both from U1-3) |
| U4 | 4 | G0 (U2-3) |
| U4 | 3 | OR0 (U3-6) |
| U4 | 10 | S1 (U1-8) |
| U4 | 11 | P1 (U1-6) |
| U4 | 12 | G1 (U2-6) |
| U4 | 13 | OR1 (U3-8) |

All output pins used as sources are listed above in their respective wiring tables. Unused outputs U1-11, U2-11, U3-11 remain disconnected. Connect one 100 nF capacitor across each IC's power pins.

## 8. Test the completed ALU

Set A = 11 (3) and B = 01 (1). Leave these operands unchanged and change only Q1 and Q0.

| Q1 Q0 | Operation | Result Y1 Y0 | Separate ADD carry C2 |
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

C2 equals 1 exactly when A + B is 4 or greater. It is an unsigned addition carry, not automatically a signed overflow flag or a carry from bitwise operations.

## 9. Classroom discussion

The adder needs only seven arithmetic gates, compared with ten for two standard full adders. The OR operation adds two gates, and the 74HC153 provides the two mux channels. We reuse the XOR and AND results already inside the adder.

| Resource | Count |
|---|---:|
| Arithmetic gates | 7 |
| Extra OR gates | 2 |
| 4-to-1 multiplexer channels | 2 |
| IC packages | 4 |

The fourth IC contains the multiplexer logic; its internal gates are not included in the nine arithmetic/logic gate symbols.

Ask students:

1. Why can the least-significant adder be a half adder?
2. Which three gates did we eliminate?
3. Why do the ADD and XOR channels share the low-bit signal?
4. Why does the second stage still require a full adder?
5. Do the operation results stop being calculated when their multiplexer channel is not selected?
6. Why would a variable initial carry-in change our design?

### Verification notes

The wiring and selector table follow the manufacturer's datasheets. The expected cases follow the seven-gate Boolean model. These instructions have not been tested in EveryCircuit or Tinkercad, and exact simulator component availability is unverified. Inspect the AI-generated schematic, compare its connections with the diagrams, and run all test cases before using it as a classroom demonstration.

