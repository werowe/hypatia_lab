> **Earlier ALU design.** This material documents the ADD/XOR/AND/OR circuit or its production assets. For the current ADD/SUB/AND/XOR wiring, see the [shared adder-subtractor lesson](shared_alu/README.md).

# Why a 2-bit ALU needs only seven adder gates
Hypatia Academy | Walker Rowe | Five-minute recording script
Read the text only. Leave short pauses during the Boolean transformations. Timings are visual cue windows and may be adjusted after recording.

## Scene 01 — Why simplify? (00:00–00:25)

We are building a small arithmetic logic unit, or ALU. We want it to add two binary numbers and perform logical operations. But if we build every operation separately, our circuit quickly becomes complicated. Today we will simplify the adder from ten gates to seven. The interesting part is that we can prove why those three gates are unnecessary using Boolean algebra.

## Scene 02 — Anatomy of a full adder (00:25–00:55)

A full adder adds three bits: A, B, and an incoming carry. First we XOR A and B to obtain P, called propagate. We AND them to obtain G, called generate. Then we combine P with the carry to produce the sum and the outgoing carry. But ordinary addition begins at the rightmost column. There is no earlier column to send a carry into it. So C zero is always zero.

## Scene 03 — The detailed Boolean proof (00:55–02:25)

Let's prove this, rather than take it on faith. In the first column, we know that the carry-in is zero.

Start with the sum equation. Normally the sum is P XOR carry-in. P itself is A XOR B. Now substitute zero for the carry. What happens when we XOR anything with zero? Zero XOR zero is zero. One XOR zero is one. The original value passes through unchanged.

So we do not need that second XOR gate. Our sum is simply A zero XOR B zero.

Now look at the outgoing carry. We have two ways to produce a carry: generate one directly, or propagate an incoming one. The second AND gate combines P with the carry-in. Anything AND zero is zero. That entire branch is now zero.

We are left with A AND B, OR zero. Anything OR zero equals itself. So the OR gate is unnecessary too. We can connect the original AND gate directly to the carry output.

Look at what remains: one XOR gate for the sum, and one AND gate for the carry. This is a half adder. We removed three gates without changing the result. But the next column might receive a carry of one. So that column still needs a full adder.

## Scene 04 — Build and trace the seven-gate circuit (02:25–03:10)

Now we connect our half adder to the full adder for the second column. Two gates here, five gates there: seven gates altogether.

Let's add three and one. In binary, that's one-one plus zero-one. The first column adds one and one, producing a sum of zero and a carry of one. In the second column, one XOR zero is one. XOR that with the incoming carry, and the sum becomes zero. The carry is propagated out of that column. Our three result bits are one-zero-zero, which is four. The two-bit output is zero-zero; the separate carry tells us the result did not fit in two bits.

## Scene 05 — EveryCircuit demonstration placeholder (03:10–03:45)

Here is the circuit I want to build in EveryCircuit. Four switches provide the two binary numbers, and three LEDs show the result, including the carry. First, one plus one is two. Next, three plus one is four. Finally, three plus three is six. Try to predict the LEDs before I change the switches. If the results agree with the arithmetic, we can move on to connecting the multiplexer.

## Scene 06 — Tinkercad/breadboard assembly (03:45–04:30)

On the calculation board, three chips produce addition and the bitwise results. We reuse the adder’s XOR and AND signals, then add two OR gates. Eight separate signal wires link the boards, including the independent addition carry.

The selection board uses six more chips. Two switches feed one shared decoder. Its four outputs control two multiplexers made from AND and OR gates. In this Tinkercad design, the full assembly uses twenty-nine active gates across nine chips. The companion construction video shows every pin and jumper.

## Scene 07 — Multiplexer and recap (04:30–05:00)

The multiplexer selects an operation's result. Arithmetic and logic run in parallel. Two selector switches choose which pair of bits passes through.

We removed three gates because the first carry-in is always zero. But two's-complement subtraction may require a carry-in of one in the same adder. So simplify the logic only when the conditions allow it.

