# How to Turn Addition into Subtraction

> **Example circuits and code**
>
> - [1-bit circuit in EveryCircuit](https://everycircuit.com/circuit/5030932880949248)
> - [2-bit adder and subtractor in EveryCircuit](https://everycircuit.com/circuit/4800417825423360)
> - [Python](https://colab.research.google.com/drive/1jMZEyqFlIsL-OwVjd7P5sM2hl0o9yH74?usp=sharing)
> - [Google Sheets](https://docs.google.com/spreadsheets/d/1mCQM4pl0lYZebiyeCi_n_UwoWWVPjFR_2HQnZ7WxiCI/edit?usp=sharing)

An adder calculates $A+B$. With a small change to its inputs, the same adder can calculate $A-B$.

The key is to represent $-B$ using **two's complement**. For an $n$-bit number, that means inverting every bit of $B$ and adding 1:

$$
-B \equiv \overline{B}+1 \pmod{2^n}
$$

The adder can then calculate subtraction as:

$$
A-B \equiv A+\overline{B}+1 \pmod{2^n}
$$

The notation “modulo $2^n$” means that the result keeps only its lowest $n$ bits. Any carry beyond those bits is discarded.

## Table of Contents

- [1. What Does It Mean to Invert the Bits?](#1-what-does-it-mean-to-invert-the-bits)
- [2. Why Does Inverting and Adding 1 Give the Negative?](#2-why-does-inverting-and-adding-1-give-the-negative)
- [3. How Does the Adder Subtract?](#3-how-does-the-adder-subtract)
- [4. What Does the Carry-Out Tell Us?](#4-what-does-the-carry-out-tell-us)
- [5. How Can One Circuit Add and Subtract?](#5-how-can-one-circuit-add-and-subtract)
- [6. How Is the Mode Switch Connected?](#6-how-is-the-mode-switch-connected)
- [7. Building an 8-Bit Adder-Subtractor](#7-building-an-8-bit-adder-subtractor)

## 1. What Does It Mean to Invert the Bits?

To invert a bit, change `0` to `1` or `1` to `0`.

For a single bit $b_i$, the inverted bit is:

$$
\overline{b_i}=1-b_i
$$

That works because a bit can only be 0 or 1:

- If $b_i=0$, then $1-b_i=1$.
- If $b_i=1$, then $1-b_i=0$.

Inverting every bit of a binary number gives its **one's complement**.

For example, with 4 bits:

```text
B                  0101
Invert every bit   1010
```

The one's complement of a whole number is not generally $-B-1$. For an $n$-bit number, its value is:

$$
\overline{B}=2^n-1-B
$$

For example, if $B=5$ in 4 bits, then:

$$
\overline{B}=15-5=10
$$

That matches the bits: `0101` becomes `1010`, which is 10.

## 2. Why Does Inverting and Adding 1 Give the Negative?

To get the two's complement of $B$, invert its bits and add 1:

$$
\overline{B}+1=(2^n-1-B)+1=2^n-B
$$

In an $n$-bit result, values that differ by $2^n$ have the same lowest $n$ bits. So $2^n-B$ has the same $n$-bit pattern as $-B$:

$$
-B \equiv \overline{B}+1 \pmod{2^n}
$$

For example, using 4 bits, let $B=5$:

```text
B                  0101
Invert every bit   1010
Add 1              1011
```

`1011` is 11 as an unsigned number. In 4-bit two's complement, it represents $-5$.

The leading bit in two's complement is not simply a sign flag. For 4-bit two's complement, the bit weights are:

```text
−8, 4, 2, 1
```

So:

$$
1011_2=-8+2+1=-5
$$

## 3. How Does the Adder Subtract?

An adder subtracts by adding the two's complement of $B$:

$$
A-B \equiv A+\overline{B}+1 \pmod{2^n}
$$

The `+1` can be supplied by setting the carry-in of the least significant full adder to 1.

For example, calculate $7-5$ using 4 bits:

```text
A                  0111
B                  0101
Invert B           1010
Add 1 to inverted B 1011
Add A              0111
                   ----
                   0010   (discard the carry-out)
```

The result is `0010`, which is 2.

For a multi-bit adder, only the least significant full adder gets the initial carry-in of 1. Each later full adder gets its carry-in from the preceding full adder.

## 4. What Does the Carry-Out Tell Us?

![Carry digit in the circuit](../images/carry_digit.png)

In unsigned subtraction using two's-complement addition:

- `#CARY = 1` means no borrow was needed ($A \ge B$).
- `#CARY = 0` means a borrow was needed ($A < B$).

The circuit calculates:

$$
A+\overline{B}+1
$$

For the 1-bit case $A=1$, $B=0$, and carry-in $C=1$:

$$
1+\overline{0}+1=1+1+1=11_2
$$

The sum bit is 1 and the carry-out is 1. So `#CSUM = 1` and `#CARY = 1`: no borrow was needed.

For $A=0$, $B=1$, and carry-in $C=1$:

$$
0+\overline{1}+1=0+0+1=01_2
$$

The sum bit is 1 and the carry-out is 0. So `#CSUM = 1` and `#CARY = 0`: a borrow was needed.

In this subtractor, the carry-out acts as an **inverted borrow flag**: 1 means no borrow; 0 means a borrow occurred.

## 5. How Can One Circuit Add and Subtract?

A NOT gate always inverts its input. An XOR gate can invert the input only when its other input is 1.

Let `m` be the operation mode:

- `m = 0`: addition
- `m = 1`: subtraction

The XOR truth table is:

| `b` | `m` | `b XOR m` |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 1 | 0 |

When `m = 0`, the XOR output is the same as `b`. When `m = 1`, the XOR output is the inverse of `b`.

So an XOR gate controlled by `m` acts as a **conditional inverter**.

## 6. How Is the Mode Switch Connected?

Connect the mode switch `m` to:

1. One input of every XOR gate on the `B` bits.
2. The carry-in of the least significant full adder.

The circuit then calculates:

$$
A+(B\oplus m)+m
$$

Here, the XOR operation is applied separately to each bit of $B$.

### Addition: `m = 0`

The XOR gates leave $B$ unchanged, and the carry-in is 0:

$$
A+(B\oplus 0)+0=A+B
$$

### Subtraction: `m = 1`

The XOR gates invert every bit of $B$, and the carry-in is 1:

$$
A+(B\oplus 1)+1=A+\overline{B}+1
$$

Therefore:

$$
A+(B\oplus 1)+1 \equiv A-B \pmod{2^n}
$$

## 7. Building an 8-Bit Adder-Subtractor

An 8-bit adder-subtractor needs:

- 8 full adders.
- 8 XOR gates, one for each bit of $B$.
- 1 mode switch.

Connect the mode switch to all eight XOR gates and to the carry-in of the least significant full adder:

- Set `m = 0` to add.
- Set `m = 1` to subtract.

This circuit is called a **binary adder-subtractor**. It is a basic building block of the arithmetic logic unit (ALU) inside a CPU.
