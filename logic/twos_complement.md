# How to Turn Addition into Subtraction

> **Examples and code**
>
> - [1-bit circuit in EveryCircuit](https://everycircuit.com/circuit/5030932880949248)
> - [2-bit adder and subtractor in EveryCircuit](https://everycircuit.com/circuit/4800417825423360)
> - [Python](https://colab.research.google.com/drive/1jMZEyqFlIsL-OwVjd7P5sM2hl0o9yH74?usp=sharing)
> - [Google Sheets](https://docs.google.com/spreadsheets/d/1mCQM4pl0lYZebiyeCi_n_UwoWWVPjFR_2HQnZ7WxiCI/edit?usp=sharing)


This is the theory:

A - B ≡ A - flipped_B + 1 mod (2^n)

The flipped B_ is B_ = 2^n - B - 1 

n means how many digits are in the number.  For example four bits like 1111 or 0001 are n=4 bits.

To turn addition into subtraction we can use (per the theorem)

(A - flipped_B + 1) % 2^n

This means take (A - flipped_B + 1) and take the remainder.  The theorem above shows that equals A - B.

# Example One

```text
         A                      =    7                  =   0111
         B                      =    5                  =   0101
2^n=2^4                         =   16

flipped_B = (2^n - 1) - B       =  16 - 1  - 5 = 10     =   1010

flipped B + 1                    = 10 + 1 = 11           =   1011

A + flipped B + 1                     =  7 + 10 + 1 = 18  =  10010     (notice we have 5 bits now)
A + flipped B +1 % mod(2^4)           =   18 % 16 = 2    =    0010
A - B ≡ A - flipped_B + 1 mod (2^n)
```

# Example Two
```text
         A                      =    5                  =   0101
         B                      =    7                  =   0111
2^n=2^4                         =   16

flipped_B = (2^n - 1) - B       =  16 - 1  - 7 = 8     =     1000

flipped B + 1                    = 8 + 1 = 9           =     1001

A + flipped B + 1                     =  5 + 8 + 1      =       14 
A + flipped B +1 % mod(2^4)           =   14 % 16 = 2    =    0010
A - B ≡ A - flipped_B + 1 mod (2^n)

Now, when B > A then A - B < 0.  In that case the final results is a signed integer.  It must be signed so that it can be shown as negative.  In this case is goes not matter at the highest order digital in 0010 is the 0 on the left.  But consider the next example.
```

# Example Three
```text
         A                      =    1                  =   0001
         B                      =    8                  =   1000

2^n=2^4                         =   16

flipped_B = (2^n - 1) - B       =  16 - 1  - 8 = 7     =     0111

flipped B + 1                    = 7 + 1 = 0           =     1000

A + flipped B + 1                     =  1 + 7 + 1      =       9  = 1001
A + flipped B +1 % mod(2^4)           =   9 % 16 = 7    =     0111

Since B > 2 this is 0*2^4 + -2*2^3 + 1*2^2 + 1*2^1 = -8 + 4 + 6 =  -2.


```
