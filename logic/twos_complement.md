# How to Turn Addition into Subtraction

> **Examples and code**
>
> - [1-bit circuit in EveryCircuit](https://everycircuit.com/circuit/5030932880949248)
> - [2-bit adder and subtractor in EveryCircuit](https://everycircuit.com/circuit/4800417825423360)
> - [Python](https://colab.research.google.com/drive/1jMZEyqFlIsL-OwVjd7P5sM2hl0o9yH74?usp=sharing)
> - [Google Sheets](https://docs.google.com/spreadsheets/d/1mCQM4pl0lYZebiyeCi_n_UwoWWVPjFR_2HQnZ7WxiCI/edit?usp=sharing)

An adder normally calculates $A+B$. With a small change to its inputs, the same adder can calculate $A-B$.

The key is to replace subtraction with addition. To subtract $B$, flip every bit of $B$ and add 1. Flipping the bits gives the **one's complement** of $B$. Flipping the bits and adding 1 gives the **two's complement** of $B$, which represents $-B$.

For an $n$-bit circuit:

$$
-B \equiv \overline{B}+1 \pmod{2^n}
$$

So subtraction becomes:

$$
A-B \equiv A+\overline{B}+1 \pmod{2^n}
$$

## What does “modulo $2^n$” mean?

Divide $A-B$ by $2^n$ and take the remainder. For an $n$-bit result, the remainder is between $0$ and $2^n-1$.

For example, with four bits, $2^n=2^4=16$. For $0-1=-1$:

$$
-1=(-1)\times16+15
$$

The remainder is 15. In four-bit binary, 15 is `1111`.

This is also what the circuit does: it keeps the lowest four result bits and discards any carry beyond them.

As an unsigned number, `1111` is 15. As a four-bit two's-complement number, `1111` represents $-1$.

## Table of Contents

- [1. Flipping the Bits](#1-flipping-the-bits)
- [2. Why Flipping and Adding 1 Gives the Negative](#2-why-flipping-and-adding-1-gives-the-negative)
- [3. How the Adder Subtracts](#3-how-the-adder-subtracts)
- [4. What the Carry-Out Tells Us](#4-what-the-carry-out-tells-us)
- [5. One Circuit for Addition and Subtraction](#5-one-circuit-for-addition-and-subtraction)
- [6. Connecting the Mode Switch](#6-connecting-the-mode-switch)
- [7. Building an 8-Bit Adder-Subtractor](#7-building-an-8-bit-adder-subtractor)

## 1. Flipping the Bits

To flip a bit, change `0` to `1` or `1` to `0`.

For one bit $b_i$, the flipped bit is:

$$
\overline{b_i}=1-b_i
$$

For example, flipping each bit of `0101` gives `1010`:

```text
B                  0101
Flip every bit     1010
```

For an $n$-bit number, the unsigned value of the flipped bits is:

$$
\overline{B}=2^n-1-B
$$

For example, with four bits, $B=5$ is `0101`. Its flipped bits are `1010`, which is 10:

$$
\overline{B}=15-5=10
$$

## 2. Why Flipping and Adding 1 Gives the Negative

The two's complement of $B$ is made by flipping its bits and adding 1:

$$
\overline{B}+1=(2^n-1-B)+1=2^n-B
$$

In an $n$-bit circuit, the result is taken modulo $2^n$. Therefore, this bit pattern represents $-B$:

$$
-B \equiv \overline{B}+1 \pmod{2^n}
$$

For example, with four bits, $B=5$:

```text
B                  0101
Flip every bit     1010
Add 1              1011
```

`1011` is 11 as an unsigned number. As a four-bit two's-complement number, it represents $-5$.

In four-bit two's complement, the bit weights are:

```text
−8, 4, 2, 1
```

So:

$$
1011_2=-8+2+1=-5
$$

The leftmost bit has a negative weight; it is not simply a sign flag.

## 3. How the Adder Subtracts

The adder subtracts by adding the two's complement of $B$:

$$
A-B \equiv A+\overline{B}+1 \pmod{2^n}
$$

The circuit supplies the `+1` by setting the carry-in of the least significant full adder to 1.

For example, calculate $7-5$ using four bits:

```text
    0111   A
  + 1010   flipped B
  + 0001   carry-in
  ------
  1 0010   carry-out and four-bit result
```

The carry beyond the four result bits is discarded. The four-bit answer is `0010`, which is 2.

Only the least significant full adder gets the initial carry-in of 1. Each later full adder gets its carry-in from the preceding full adder.

## 4. What the Carry-Out Tells Us

![Carry digit in the circuit](../images/carry_digit.png)

For unsigned subtraction using two's-complement addition:

- `#CARY = 1` means no borrow was needed ($A \ge B$).
- `#CARY = 0` means a borrow was needed ($A < B$).

The circuit calculates:

$$
A+\overline{B}+1
$$

For the one-bit case $A=1$, $B=0$, and carry-in $C=1$:

$$
1+\overline{0}+1=1+1+1=11_2
$$

The sum bit is 1 and the carry-out is 1. No borrow was needed.

For $A=0$, $B=1$, and carry-in $C=1$:

$$
0+\overline{1}+1=0+0+1=01_2
$$

The sum bit is 1 and the carry-out is 0. A borrow was needed.

So, in this subtractor, the carry-out is the **inverse of the borrow**: carry-out 1 means no borrow, and carry-out 0 means a borrow occurred.

## 5. One Circuit for Addition and Subtraction

An XOR gate can either pass a bit through or flip it, depending on its other input.

Let `m` be the operation mode:

- `m = 0`: addition
- `m = 1`: subtraction

| `b` | `m` | `b XOR m` |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 1 | 0 |

When `m = 0`, `b XOR m` equals `b`. When `m = 1`, it flips `b`.

Thus, an XOR gate controlled by `m` conditionally flips each bit of $B$.

## 6. Connecting the Mode Switch

Connect the mode switch `m` to:

1. One input of each XOR gate on the $B$ bits.
2. The carry-in of the least significant full adder.

The circuit calculates:

$$
A+(B\oplus m)+m
$$

Here, XOR is applied separately to each bit of $B$.

### Addition: `m = 0`

The XOR gates pass $B$ through, and the carry-in is 0:

$$
A+(B\oplus0)+0=A+B
$$

### Subtraction: `m = 1`

The XOR gates flip every bit of $B$, and the carry-in is 1:

$$
A+(B\oplus1)+1=A+\overline{B}+1
$$

Therefore:

$$
A+(B\oplus1)+1 \equiv A-B \pmod{2^n}
$$

## 7. Building an 8-Bit Adder-Subtractor

An 8-bit adder-subtractor needs:

- 8 full adders
- 8 XOR gates, one for each bit of $B$
- 1 mode switch

Connect the mode switch to all eight XOR gates and to the carry-in of the least significant full adder:

- Set `m = 0` to add.
- Set `m = 1` to subtract.

This circuit is called a **binary adder-subtractor**. It is a basic part of the arithmetic logic unit (ALU) inside a CPU.
