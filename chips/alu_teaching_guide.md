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
