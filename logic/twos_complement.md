# Two’s Complement: Representing Negative Numbers

## 1. How to represent $-b$

To form the two’s-complement representation of the negative of a positive number $b$:

1. Flip every bit of $b$. This is the **one’s complement**.
2. Add 1 to the flipped pattern.

**Example:** Represent $-5$ using 8 bits.

```text
00000101   +5
11111010   Flip every bit: one’s complement
11111011   Add 1: two’s complement
```

The final bit pattern `11111011` represents $-5$ in 8-bit two’s complement.

## 2. One’s complement is not $-b$ by itself

One’s complement alone gives

$$
\overline{b}=(2^n-1)-b
$$

For a positive $b$ in the range of an $n$-bit signed integer, that flipped pattern is interpreted as $-b-1$ in two’s-complement arithmetic. Adding 1 changes it to $-b$.

For $b=5$ in 8 bits, `11111010` is the one’s complement. Read as an 8-bit two’s-complement number, it is $-6$. After adding 1, `11111011` represents $-5$.

Thus, two’s complement produces $-b$ by taking the one’s complement of $b$ and adding 1. The one’s complement step alone does not multiply $b$ by $-1$.

## 3. Why ordinary addition works

A computer can add a positive number and a negative number using the same binary adder. For example, $5+(-5)$:

```text
    00000101   +5
  + 11111011   -5
  ----------
  1 00000000
```

Keep the 8 bits on the right and discard the carry beyond the 8-bit width. The result is `00000000`, or 0.

## 4. Converting a full adder into a subtractor

Since

$$
a-b=a+\overline{b}+1
$$

in fixed-width arithmetic, put a NOT gate on input $b$ before it enters both the XOR and AND gates of the first half adder.

The intermediate outputs are then:

$$
d=a\oplus\overline{b}
$$

$$
e=a\cdot\overline{b}
$$

where, for each individual bit $b$,

$$
\overline{b}=1-b
$$

This gives the addition of $a$ and the one’s complement of $b$. The only thing missing is the addition of 1 to produce the two’s complement.

The full adder already has a third input, the carry-in $c$. Use this input to add 1.

To convert a full adder into a subtractor:

- Invert $b$ before it enters the first XOR and AND gates.
- Set the initial carry-in $c=1$.

The circuit now computes:

$$
a+\overline{b}+1=a-b
$$

When extending this to an 8-bit subtractor, set $c=1$ **only on the least significant bit**. The remaining full adders receive their carry-in from the preceding full adder.

## 5. Building an adder-subtractor

**Design challenge:** Can you introduce a single toggle switch that makes the same circuit perform either addition or subtraction without physically changing any wiring?

Think about which logic gate could act as a conditional inverter.

Use an XOR gate instead of the NOT gate. Introduce a new input $m$, which selects the operating mode:

- $m=0$: addition.
- $m=1$: subtraction.

The XOR gate has exactly the property we need:

| $b$ | $m$ | $b\oplus m$ |
| :---: | :---: | :---: |
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 1 | 0 |

When $m=0$, it passes $b$ unchanged. When $m=1$, it inverts $b$.

## 6. Signed integers

In signed binary integers using two’s complement, the most significant bit (MSB) indicates the sign:

- **0** — positive or zero.
- **1** — negative.

For example, using 8-bit signed integers:

| Binary | Decimal |
| :---: | ---: |
| `00000000` | 0 |
| `00000001` | 1 |
| `00000101` | 5 |
| `01111111` | 127 |
| `10000000` | -128 |
| `11111011` | -5 |
| `11111111` | -1 |

However, the most significant bit is not simply a sign flag. It has a **negative positional weight**.

In an unsigned 8-bit integer, the positional weights are:

$$
128,\;64,\;32,\;16,\;8,\;4,\;2,\;1
$$

In a signed 8-bit integer using two’s complement, they are:

$$
\boxed{-128},\;64,\;32,\;16,\;8,\;4,\;2,\;1
$$

For example, `11111011` represents:

$$
-128+64+32+16+8+0+2+1=-5
$$

The range of an $n$-bit signed integer is therefore:

$$
\boxed{-2^{n-1}\;\text{ to }\;2^{n-1}-1}
$$

This is what allows a full adder circuit to perform arithmetic with both positive and negative integers without any additional hardware for the sign itself.
