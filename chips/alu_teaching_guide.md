# Teaching the 2-Bit ALU

Use the complete [EveryCircuit ALU](https://everycircuit.com/circuit/5352848489578496) as the central teaching illustration, zooming into individual sections to explain the Boolean logic and circuit simplification.

## Teaching Sequence

| Section | Teaching objective |
|---|---|
| Low-bit half adder | Explain why an initial carry of zero eliminates three gates. |
| High-bit full adder | Explain carry propagation. |
| Shared XOR and AND gates | Show how arithmetic and logical operations reuse existing circuitry. |
| Two additional OR gates | Complete the four possible operations. |
| Selector decoder | Explain how two selection bits activate exactly one of four paths. |
| Two multiplexers | Explain how the correct result reaches the output. |
| Complete ALU | Demonstrate ADD, XOR, AND and OR by changing only the selector switches. |

## Teaching Tools

- **Manim:** Animate the step-by-step Boolean algebra proofs and illustrate how simplification eliminates unnecessary logic gates.
- **EveryCircuit:** Demonstrate that the Boolean equations work and trace individual signals through the logic gates.
- **Wokwi:** Demonstrate the breadboard and integrated-circuit implementation of the same Boolean logic.
- **Tinkercad:** Provide a reference for physical component placement and pin-by-pin wiring.

## The Central Teaching Message

An ALU does not need four completely separate circuits. It can reuse intermediate calculations and select the desired result with multiplexers.

Boolean simplification reduces the number of logic gates required, while multiplexers allow us to select different operations without physically changing the circuit.

These are fundamental principles of computer engineering and provide a natural transition from individual logic gates to a 4-bit ALU and eventually a 4-bit CPU.


# Teaching the 2-Bit ALU

Use the complete [EveryCircuit ALU](https://everycircuit.com/circuit/5352848489578496) as the central teaching illustration, zooming into individual sections to explain the Boolean logic and circuit simplification.

## Boolean Notation

| Symbol | Operation |
|---|---|
| $\land$ | AND |
| $\lor$ | OR |
| $\oplus$ | XOR |
| $\overline{X}$ | NOT X |

Throughout this lesson, we use the same signal names as the EveryCircuit implementation.

## 1. Low-Bit Half Adder

The least significant bit does not receive a carry from a previous column. Therefore, its initial carry-in is permanently zero.

The equations for a standard full adder are:

$$
s0 = (A0 \oplus B0) \oplus Cin
$$

$$
C1 = (A0 \land B0) \lor ((A0 \oplus B0) \land Cin)
$$

Substitute zero for `Cin`:

$$
s0 = (A0 \oplus B0) \oplus 0
$$

Using the Boolean identity $X \oplus 0 = X$:

$$
\boxed{s0 = A0 \oplus B0}
$$

Now simplify the carry equation:

$$
C1 = (A0 \land B0) \lor ((A0 \oplus B0) \land 0)
$$

Using the identity $X \land 0 = 0$:

$$
C1 = (A0 \land B0) \lor 0
$$

Using the identity $X \lor 0 = X$:

$$
\boxed{C1 = A0 \land B0}
$$

We have reduced a five-gate full adder to a two-gate half adder.

| Signal | Meaning |
|---|---|
| `s0` | Low sum bit |
| `C1` | Carry into the next bit |

**Teaching objective:** Explain how knowing that an input is permanently zero allows us to eliminate three logic gates.

## 2. High-Bit Full Adder

Unlike the first bit, the second bit must process the carry `C1` produced by the half adder.

First, calculate the propagate and generate signals:

$$
P1 = A1 \oplus B1
$$

$$
G1 = A1 \land B1
$$

Calculate the high sum bit:

$$
s1 = P1 \oplus C1
$$

Calculate the propagated carry:

$$
T1 = P1 \land C1
$$

Combine the two possible sources of a carry:

$$
c2 = G1 \lor T1
$$

| Signal | Meaning |
|---|---|
| `P1` | XOR of the high operand bits |
| `G1` | AND of the high operand bits |
| `s1` | High sum bit |
| `T1` | Carry propagated from the previous bit |
| `c2` | Final addition carry-out |

The complete two-bit addition result is the three-bit number `c2 s1 s0`.

**Teaching objective:** Explain how the carry travels from one binary column to the next.

## 3. Shared XOR and AND Gates

An important observation is that the adder already calculates the XOR and AND operations needed by the ALU.

### XOR operation

$$
P0 = s0 = A0 \oplus B0
$$

$$
P1 = A1 \oplus B1
$$

### AND operation

$$
G0 = C1 = A0 \land B0
$$

$$
G1 = A1 \land B1
$$

The names `P0` and `G0` are explanatory aliases for the existing EveryCircuit signals `s0` and `C1`. They do not represent additional gates.

| Operation | High bit | Low bit |
|---|---|---|
| ADD | `s1` | `s0` |
| XOR | `P1` | `s0` |
| AND | `G1` | `C1` |

We do not need to construct separate XOR and AND circuits because their results already exist inside the adder.

**Teaching objective:** Explain how an ALU can reuse intermediate calculations rather than duplicate hardware.

## 4. Two Additional OR Gates

The adder does not already calculate the bitwise OR operation. Therefore, we add two OR gates:

$$
R0 = A0 \lor B0
$$

$$
R1 = A1 \lor B1
$$

The ALU now calculates all four operations simultaneously.

| Operation | High bit | Low bit |
|---|---|---|
| ADD | `s1` | `s0` |
| XOR | `P1` | `s0` |
| AND | `G1` | `C1` |
| OR | `R1` | `R0` |

The calculation stage requires only nine logic gates: seven for the adder and two additional OR gates.

**Teaching objective:** Show how a seven-gate adder can be extended to calculate four different operations with only two additional gates.

## 5. Selector Decoder

The switches `Q1` and `Q0` determine which operation the ALU should output. Their corresponding wire labels in EveryCircuit are `q1` and `q0`.

First, invert the selector signals:

$$
q0n = \overline{Q0}
$$

$$
q1n = \overline{Q1}
$$

Next, construct four AND expressions:

$$
D0 = q1n \land q0n
$$

$$
D1 = q1n \land Q0
$$

$$
D2 = Q1 \land q0n
$$

$$
D3 = Q1 \land Q0
$$

### Decoder Truth Table

| Q1 | Q0 | D0 | D1 | D2 | D3 | Operation |
|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0 | 0 | ADD |
| 0 | 1 | 0 | 1 | 0 | 0 | XOR |
| 1 | 0 | 0 | 0 | 1 | 0 | AND |
| 1 | 1 | 0 | 0 | 0 | 1 | OR |

Exactly one decoder output is HIGH for any stable combination of selector inputs. This is called **one-hot encoding**.

**Teaching objective:** Explain how two binary selector bits activate exactly one of four possible signal paths.

## 6. The Two Multiplexers

Because the ALU produces a two-bit result, we need two 4-to-1 multiplexers: one for each output bit.

Both multiplexers share the same decoder signals `D0`, `D1`, `D2` and `D3`.

### Low-Bit Multiplexer

$$
L0 = D0 \land s0
$$

$$
L1 = D1 \land s0
$$

$$
L2 = D2 \land C1
$$

$$
L3 = D3 \land R0
$$

Combine the four terms:

$$
\boxed{Y0 = (L0 \lor L1) \lor (L2 \lor L3)}
$$

The complete expression is:

$$
Y0 = (D0 \land s0) \lor (D1 \land s0) \lor (D2 \land C1) \lor (D3 \land R0)
$$

Notice that both ADD and XOR use `s0`.

Although we could simplify these two branches further using Boolean algebra, we deliberately retain both branches to match the EveryCircuit implementation.

### High-Bit Multiplexer

$$
H0 = D0 \land s1
$$

$$
H1 = D1 \land P1
$$

$$
H2 = D2 \land G1
$$

$$
H3 = D3 \land R1
$$

Combine the four terms:

$$
\boxed{Y1 = (H0 \lor H1) \lor (H2 \lor H3)}
$$

The complete expression is:

$$
Y1 = (D0 \land s1) \lor (D1 \land P1) \lor (D2 \land G1) \lor (D3 \land R1)
$$

The intermediate labels `L0`–`L3` and `H0`–`H3` identify the individual multiplexer AND-gate outputs for teaching and wiring purposes.

The final output signals are `Y0` and `Y1`, corresponding to the EveryCircuit wire labels `y0` and `y1`.

**Teaching objective:** Explain how AND gates allow the selected data to pass while OR gates combine the paths into a single output for each bit.

## 7. Demonstrate the Complete ALU

Set the operand inputs to:

```text
A1 = 1
A0 = 1

B1 = 0
B0 = 1
```

In binary:

```text
A = 11 (3)
B = 01 (1)
```

The calculation stage produces:

| Signal | Equation | Value |
|---|---|---|
| `s0` | `1 XOR 1` | 0 |
| `C1` | `1 AND 1` | 1 |
| `P1` | `1 XOR 0` | 1 |
| `G1` | `1 AND 0` | 0 |
| `s1` | `1 XOR 1` | 0 |
| `T1` | `1 AND 1` | 1 |
| `c2` | `0 OR 1` | 1 |
| `R0` | `1 OR 1` | 1 |
| `R1` | `1 OR 0` | 1 |

Leave the operand switches unchanged and vary only the selector switches.

| Q1 | Q0 | Operation | Y1 Y0 | Addition carry `c2` |
|---|---|---|---|---|
| 0 | 0 | ADD | 00 | 1 |
| 0 | 1 | XOR | 10 | 1 |
| 1 | 0 | AND | 01 | 1 |
| 1 | 1 | OR | 11 | 1 |

The addition result is `100`, which is decimal 4. Since the ALU has only two result bits, its output is `00` with a separate carry-out of `1`.

The carry signal `c2` always reports the addition carry, even when a different operation is selected.

**Teaching objective:** Demonstrate that all four operations are calculated simultaneously, and that changing the selector switches changes only which result appears at the output.

## 8. Count the Logic Gates

| Circuit section | XOR | AND | OR | NOT | Total |
|---|---:|---:|---:|---:|---:|
| Half adder | 1 | 1 | 0 | 0 | 2 |
| Full adder | 2 | 2 | 1 | 0 | 5 |
| Additional bitwise OR | 0 | 0 | 2 | 0 | 2 |
| Shared selector decoder | 0 | 4 | 0 | 2 | 6 |
| Low-bit multiplexer | 0 | 4 | 3 | 0 | 7 |
| High-bit multiplexer | 0 | 4 | 3 | 0 | 7 |
| **Total** | **3** | **15** | **9** | **2** | **29** |

The complete ALU uses 29 active logic gates, distributed across nine integrated circuits.

## Teaching Tools

- **Manim:** Animate the step-by-step Boolean algebra proofs and illustrate how simplification eliminates unnecessary logic gates.
- **EveryCircuit:** Demonstrate that the Boolean equations work and trace individual signals through the logic gates.
- **Wokwi:** Demonstrate the breadboard and integrated-circuit implementation of the same Boolean logic.
- **Tinkercad:** Provide a reference for physical component placement and pin-by-pin wiring.

## Supporting Material

- [Simplifying the Adder](simplifying_the_adder.md)
- [EveryCircuit ALU simulation](https://everycircuit.com/circuit/5352848489578496)
- [EveryCircuit and Tinkercad Wiring Instructions](everycircuit_tinkercad_2bit_alu.md)
- [Wokwi Codex Specification](Wokwi_2bit_ALU_Codex_Brief.md)
- [Video Production Specification](Adder_Video_Codex_Brief.md)
- [Video Narration](Adder_Video_Narration.md)

## The Central Teaching Message

An ALU does not need four completely separate circuits. It can reuse intermediate calculations and select the desired result with multiplexers.

Boolean simplification reduces the number of logic gates required, while multiplexers allow us to select different operations without physically changing the circuit.

These are fundamental principles of computer engineering and provide a natural transition from individual logic gates to a 4-bit ALU and eventually a 4-bit CPU.
