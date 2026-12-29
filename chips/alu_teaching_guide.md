# Teaching the 2-Bit ALU

Open the [public four-chip Wokwi project](https://wokwi.com/projects/484752111020633089) or the [interactive simulator](multiplexer.html) and follow the [four-chip breadboard wiring](shared_alu/README.md).

1. Set S₁ S₀ to **00 (ADD)**. The B XOR gates pass B through and C₀ is 0. Toggle A and B to trace C₁ between the two full-adder stages.
2. Select **01 (SUB)**. The same XOR gates invert B and C₀ becomes 1. The shared adder computes A + ~B + 1 and the result wraps modulo 4.
3. Select **10 (AND)** or **11 (XOR)**. Trace the low-bit and high-bit gates separately. These gates use the original A and B bits.
4. Trace both Y outputs through the dual MUX. The two arithmetic input positions share the same arithmetic bus. C₂ bypasses the MUX. In ADD it gives unsigned carry. In SUB, 1 means no borrow. During a logic operation, C₂ reflects the arithmetic path in the background.

For A = 00 and B = 01, predict SUB → 11 and XOR → 01. Read 11 as −1 in 2-bit two’s complement. Use the [two’s complement lesson](../logic/twos_complement.md) to discuss signed range, then scale up using the [4-bit roadmap](digital_chip_design_roadmap.md).
