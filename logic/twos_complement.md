# How to Turn Addition into Subtraction

> **Example Circuits and Code**
>  
> - [1 bit everycircuit](https://everycircuit.com/circuit/5030932880949248)
> - [2 bit adder and subtractor everycircuit](https://everycircuit.com/circuit/4800417825423360) 
> - [Python](https://colab.research.google.com/drive/1jMZEyqFlIsL-OwVjd7P5sM2hl0o9yH74?usp=sharing)
> - [Google Sheets](https://docs.google.com/spreadsheets/d/1mCQM4pl0lYZebiyeCi_n_UwoWWVPjFR_2HQnZ7WxiCI/edit?usp=sharing)


## Table of Contents

- [1. Invert the Bits of b](#1-invert-the-bits-of-b)
- [2. What About the Carry Digit?](#2-what-about-the-carry-digit)
- [3. What Change Do We Make to the Circuit?](#3-what-change-do-we-make-to-the-circuit)
- [3. Understanding the Carry Digit in a Circuit](#3understanding-the-carry-digit-in-a-circuit)
- [4. How Can We Perform Both Addition and Subtraction?](#4-how-can-we-perform-both-addition-and-subtraction)
- [5. Connect the Mode Switch to the Carry-In](#5-connect-the-mode-switch-to-the-carry-in)
- [6. Building an Arithmetic Logic Unit (ALU)](#6-building-an-arithmetic-logic-unit-alu)
  

The adder circuit already calculates `a + b`. To perform subtraction, we need to make it calculate `a + (-b)`.

## Two's Complement Defined

*In 8-bit signed binary, the bit pattern `11111111` means different values depending on the representation.*

### Sign-magnitude

The first bit is the sign (`1` means negative). The remaining seven bits give the magnitude:

`1 | 1111111`

`1111111₂ = 127`, so `11111111` represents **−127**.

### Two’s complement

In two’s complement, the leftmost bit has a negative weight. The bit weights are:

`−128, 64, 32, 16, 8, 4, 2, 1`

So:

`11111111₂ = −128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = −1`

In 8-bit two’s complement, **−127** is `10000001`:

```text
  01111111   127
  10000000   invert the bits
+        1   add 1
----------
  10000001   −127


## 1. Invert the Bits of b

The idea is simple. We flip each bit of `b` to its opposite value.

- If it is 1, we change it to 0.
- If it is 0, we change it to 1.

For an individual bit, we can express this as:

$$
\overline{b_i}=1-b_i
$$

Inverting every bit of a binary number produces its **one's complement**.

As we have already proved, in two's complement arithmetic:

$$
\overline{b}=-b-1
$$

Therefore, to calculate the negative of a binary number, we invert all its bits and add 1.

$$
-b=\overline{b}+1
$$

This is called the **two's complement**.

## 2. What About the Carry Digit?

Can we use the carry-in so that the existing full-adder circuit works without modifying its internal logic?

Yes. Set the initial carry-in to 1.

The circuit now computes:

$$
a+\overline{b}+1
$$

Since:

$$
\overline{b}=-b-1
$$

Substitute:

$$
a+(-b-1)+1
$$

The two 1s cancel:

$$
=a-b
$$

Therefore:

$$
\boxed{a+\overline{b}+1=a-b}
$$

We discard the final carry-out when interpreting the result as a fixed-width binary number.

For a multi-bit adder, we set the carry-in to 1 only on the least significant bit. All subsequent full adders receive their carry-in from the preceding full adder.

### Why does flipping a bit give \(1-b\)?

A bit can be only 0 or 1. Flipping it gives:

- If \(b=0\), then \(1-b=1\).
- If \(b=1\), then \(1-b=0\).

So the flipped bit is \(1-b\).

For an entire \(n\)-bit number, flipping every bit gives its one's complement:

$$
\overline{b}=2^n-1-b
$$

The circuit adds the complemented bits and the initial carry-in:

$$
a+\overline{b}+1
$$

Substitute the expression for the one's complement:

$$
a+(2^n-1-b)+1
$$

Rearrange:

$$
=a-b+2^n
$$

The \(2^n\) is the value of the carry-out beyond the \(n\) result bits. We discard that final carry-out when interpreting the result as an \(n\)-bit number. The remaining bits represent:

$$
\boxed{a-b}
$$

For a multi-bit adder, we set the carry-in to 1 only on the least significant bit. All subsequent full adders receive their carry-in from the preceding full adder.

## Proof of b_ = 1 - b is the same as b_ = -b - 1

For a single bit `b`, its complement is:

$\overline{b}=1-b$

Two’s-complement subtraction uses:

$a-b=a+\overline{b}+1$

Substitute $\overline{b}=1-b$:

$a+(1-b)+1$

The line $\overline{b}=-b-1$ is incorrect. In fact, for a single bit:

$1-b \ne -b-1$

For an `n`-bit number, the complement is:

$\overline{b}=2^n-1-b$

So:

$a+\overline{b}+1
= a+(2^n-1-b)+1
= a-b+2^n$

In an `n`-bit adder, the extra $2^n$ becomes the carry out beyond the highest bit. Discarding that carry leaves the `n`-bit result for $a-b$.

## 3. What Change Do We Make to the Circuit?

We simply put a NOT gate (inverter) on each input bit of `b` before it enters the full adder.

The existing full adder circuit does not need to be modified internally.

## 3.Understanding the Carry Digit in a Circuit
![](../images/carry_digit.png)

In two’s-complement subtraction, the carry digit means:

- `#CARY = 0` means a borrow was needed (A < B).
- `#CARY = 1` means no borrow was needed (A >= B).

Your circuit is a full adder performing \(A-B\) by computing $A+\overline{B}+C$, where `#BBAR` inverts `#B` and `#C` is set to 1:

$$
A+\overline{B}+1
$$

## How `#CARY` behaves

- **(A >= B) — no borrow needed:** Adding $A+\overline{B}+1$ produces a carry-out, so `#CARY = 1`. For example, with the current switch settings (`#A = 1`, `#B = 0`, `#C = 1`), the adder computes:

  $$
  1+1+1=11
  $$

  This gives `#CSUM = 1` and `#CARY = 1`.

- **\(A < B\) — borrow needed:** When `#A = 0` and `#B = 1` (with `#C = 1`), the adder computes:

  $$
  0+0+1=01 
  $$

  This gives `#CSUM = 1` and `#CARY = 0`.

So in this subtractor, `#CARY` acts as an **inverted borrow flag**: 1 means no borrow, and 0 means a borrow occurred.

## 4. How Can We Perform Both Addition and Subtraction?

Instead of using a NOT gate, we can use an XOR gate.

The XOR gate has two inputs:

- `b` — the input bit.
- `m` — the operating mode.

The mode determines which operation the circuit performs:

- `m = 0`: Addition
- `m = 1`: Subtraction

Consider the XOR truth table:

| b | m | b XOR m |
|---|---|---------|
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 1 | 0 |

Notice that when `m = 0`, the XOR gate passes `b` unchanged.

When `m = 1`, the XOR gate inverts `b`.

In other words, the XOR gate acts as a **conditional inverter**.

## 5. Connect the Mode Switch to the Carry-In

We also connect the mode switch `m` to the initial carry-in.

The circuit now performs the following operation, where XOR is applied to every bit of `b`:

$$
a+(b\oplus m)+m
$$

### Addition (m = 0)

The bits of `b` remain unchanged, and the initial carry-in is 0.

$$
a+b+0=a+b
$$

### Subtraction (m = 1)

The bits of `b` are inverted, and the initial carry-in is 1.

$$
a+\overline{b}+1=a-b
$$

## 6. Building an Arithmetic Logic Unit (ALU)

We only need one mode switch, regardless of the number of full adders in our circuit.

For example, to build an 8-bit adder-subtractor, we need:

- 8 full adders.
- 8 additional XOR gates.
- 1 mode switch.

The mode switch is connected to all eight additional XOR gates and to the carry-in of the least significant full adder.

We can now perform both addition and subtraction using the same circuit without changing any wiring.

This circuit is called a **binary adder-subtractor** and is one of the fundamental building blocks of an **Arithmetic Logic Unit (ALU)** inside a CPU.
