# How to Turn Addition into Subtraction

> **Examples and code**
>
> - [1-bit circuit in EveryCircuit](https://everycircuit.com/circuit/5030932880949248)
> - [2-bit adder and subtractor in EveryCircuit](https://everycircuit.com/circuit/4800417825423360)
> - [Python](https://colab.research.google.com/drive/1jMZEyqFlIsL-OwVjd7P5sM2hl0o9yH74?usp=sharing)
> - [Google Sheets](https://docs.google.com/spreadsheets/d/1mCQM4pl0lYZebiyeCi_n_UwoWWVPjFR_2HQnZ7WxiCI/edit?usp=sharing)



## Table of Contents

- [1. Flipping the Bits](#1-flipping-the-bits)
- [2. Why Flipping and Adding 1 Gives the Negative](#2-why-flipping-and-adding-1-gives-the-negative)
- [3. How the Adder Subtracts](#3-how-the-adder-subtracts)
- [4. What the Carry-Out Tells Us](#4-what-the-carry-out-tells-us)
- [5. One Circuit for Addition and Subtraction](#5-one-circuit-for-addition-and-subtraction)
- [6. Connecting the Mode Switch](#6-connecting-the-mode-switch)
- [7. Building an 8-Bit Adder-Subtractor](#7-building-an-8-bit-adder-subtractor)
  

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

> **Justification**
>
> Another way to think of this is this equation $-B \equiv \overline{B}+1 \pmod{2^n}$ justified through away the higher order digit.
>
> For example is we have 1111 - 0000 + 1 that is 11111, 5 ones.  That number is obviously divisible by $2^4$ = 16.  The equation $-B \equiv \overline{B}+1 \pmod{2^n}$ tells us that 

## What does modulo $2^n$ mean?

$$
A-B \equiv A+\overline{B}+1 \pmod{2^n}
$$

The formula says the two expressions have the same remainder when divided by $2^n$.

Here $\overline{B}$ means flip every bit of B, and $\pmod{2^n}$ means take the remainder after dividing by $2^n$. 

For four bits, n=4, so the modulus is $2^4=16$. With A=0 and B=1, the left side is -1; the right side is $0+1110_2+1=15$. Both leave remainder 15 when divided by 16.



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
 

For an n-bit number, there are 2^n possible bit patterns.

If B is an unsigned number, flipping all its bits gives:

    flipped_B = (2^n - 1) - B

Adding 1 gives:

    flipped_B + 1 = 2^n - B

So the flipped bits plus 1 make a bit pattern that represents -B in n-bit two's complement. The circuit keeps only n bits, so any carry beyond those bits is discarded.

> **A note on when A - B is signed**
> 
>If it seems like we are using some trick saying that B is unsigned but A - B is signed notice this.  When A >= B, the result is nonnegative, so its bit pattern has the same value whether you call it unsigned or signed. When B > A, the result is negative, so you need the signed two’s-complement interpretation to describe it as negative.

### Example: Find -5 using four bits

There are 2^4 = 16 possible four-bit patterns.

    B                  0101 = 5
    Flip every bit     1010 = 10
    Add 1              1011 = 11

As an unsigned number, 1011 is 11. As a four-bit two's-complement number, it represents -5, because:

    -8 + 3 = -5

### Example: 5 - 3 using four bits

    A = 5 = 0101
    B = 3 = 0011

Flip the bits of B:

    0011 becomes 1100

The pattern 1100 is 12 as an unsigned number. Add 1:

    1100 + 1 = 1101

The pattern 1101 is 13 as an unsigned number. As a four-bit two's-complement number, it represents -3, because:

    -1*2^3 + 1*2^2 + 0*2^2 + 1*2^0 = -16 + 12 + 0 + 1 = -3

Now add A and the bit pattern for -3:

      0101   (5)
    + 1101   (13 unsigned; represents -3 as signed)
    ------
    1 0010   (18 unsigned)

Keep only the four result bits and discard the carry beyond them:

    0010 = 2

Therefore, 5 - 3 = 2.

 

### See, here's the proof that $-3 \equiv \overline{3}+1 \pmod{2^4}$:


A remainder is what's left after taking away a whole-number multiple of 16.

For $-3$:

$$
-3=(-1\times16)+13
$$

The quotient is $-1$ (-16/16) and the remainder is 13. which is in the four-bit range from 0 to 15. So -3 has the same four-bit pattern as 13: 1101. Interpreted as a four-bit two’s-complement number, 1101 means-3.

That shows that this makes sense:  $-3 \equiv \overline{3}+1 \pmod{2^4}$.  That being an example of the general rule:  $-B \equiv \overline{B}+1 \pmod{2^n}$.  

 .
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
The carry_out only tells us whether B > A.  For subtraction we can ignore it.  C_out = 1 tells you $A\ge B$. So if you only want the subtraction result bits, you can ignore C_out. It’s useful when you also want to compare the inputs or detect unsigned underflow.
**Underflow** here means the unsigned subtraction would be negative.

For example, $3-5=-2$. Unsigned numbers can’t represent -2, so a 4-bit circuit wraps the result to 1110 (14). The circuit’s C_out = 0 tells you that this wraparound happened because A<B.

> For addition, if C_out = 1 the means addition overflowed.  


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
