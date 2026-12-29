# How to Turn Addition into Subtraction

> **Examples and code**
>
> - [1-bit circuit in EveryCircuit](https://everycircuit.com/circuit/5030932880949248)
> - [2-bit adder and subtractor in EveryCircuit](https://everycircuit.com/circuit/4800417825423360)
> - [Python](https://colab.research.google.com/drive/1jMZEyqFlIsL-OwVjd7P5sM2hl0o9yH74?usp=sharing)
> - [Google Sheets](https://docs.google.com/spreadsheets/d/1mCQM4pl0lYZebiyeCi_n_UwoWWVPjFR_2HQnZ7WxiCI/edit?usp=sharing)

In the [shared 2-bit ALU](../chips/shared_alu/README.md), the low selector bit controls the XOR on each B input and the initial carry. At 0, the adder sees B and adds. At 1, it sees the complement of B and an extra 1, so it subtracts. In SUB mode the raw carry-out is 1 when unsigned A ≥ B. Signed overflow is a separate condition.

# Theory

The relationship that lets us turn subtraction into addition is:

`A - B ≡ A + flipped_B + 1 (mod 2^n)`

Here, `flipped_B` is B with each bit flipped:

`flipped_B = 2^n - B - 1`

`n` is the number of bits. For example, `1111` and `0001` are both 4-bit numbers, so `n = 4`.

To calculate the result, take the remainder after dividing the sum by `2^n`:

`(A + flipped_B + 1) mod 2^n` 

This gives the n-bit result of A - B. If A < B, the result wraps around modulo $2^n$; interpret the resulting bits as a two’s-complement number to read the negative difference.


# Example One

```text
A                              =  7        =  0111
B                              =  5        =  0101

2^n = 2^4                      =  16

flipped_B = (2^n - 1) - B
           = 16 - 1 - 5        = 10        =  1010

flipped_B + 1
           = 10 + 1            = 11        =  1011

A + flipped_B + 1
           = 7 + 10 + 1        = 18        = 1 0010
```

The full sum is five bits, but the result is four bits. The modulo calculation shows why the four-bit result is `0010`:

```text
18 mod 16 = 2 = 0010
```

The remainder when 18 is divided by 16 is 2.

# Example Two

```text
A                              =  5        =  0101
B                              =  7        =  0111

2^n = 2^4                      =  16

flipped_B = (2^n - 1) - B
           = 16 - 1 - 7        =  8        =  1000

flipped_B + 1
           = 8 + 1             =  9        =  1001

A + flipped_B + 1
           = 5 + 8 + 1          = 14        =  1110
```

The remainder when 14 is divided by 16 is 14:

```text
14 mod 16 = 14
```

For comparison, `3/2 = 2/2 + 1/2`. One group of 2 has been taken out of 3, leaving 1, so `3 ≡ 1 (mod 2)`.

The calculation gives the four-bit pattern `1110`. Interpreted as a signed two's-complement number, it is:

```text
-1 × 2^3 + 1 × 2^2 + 1 × 2^1 + 0 × 2^0
= -8 + 4 + 2
= -2
```

So `5 - 7 = -2`.


## Example 3:  Signed A and B

```text
A = -2 = 1110
B =  5 = 0101

1110 + 1010 + 1 = 11001
Keep four bits: 1001 = -(2^3) + 1 = -8 + 1 = -7
```



