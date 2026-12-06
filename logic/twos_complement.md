# How to Turn Addition into Subtraction

> **Examples and code**
>
> - [1-bit circuit in EveryCircuit](https://everycircuit.com/circuit/5030932880949248)
> - [2-bit adder and subtractor in EveryCircuit](https://everycircuit.com/circuit/4800417825423360)
> - [Python](https://colab.research.google.com/drive/1jMZEyqFlIsL-OwVjd7P5sM2hl0o9yH74?usp=sharing)
> - [Google Sheets](https://docs.google.com/spreadsheets/d/1mCQM4pl0lYZebiyeCi_n_UwoWWVPjFR_2HQnZ7WxiCI/edit?usp=sharing)

# Theory

This is the theory:

A - B ≡ A + flipped_B + 1 mod (2^n)

The flipped B_ is B_ = 2^n - B - 1 

n means how many digits are in the number.  For example four bits like 1111 or 0001 are n=4 bits.

To turn addition into subtraction we can use (per the theorem)

(A - flipped_B + 1) % 2^n

This means take (A - flipped_B + 1) and take the remainder.  The theorem above shows that equals A - B.

# Rules
In subtraction here, the numbers A and B are unsigned and the result is signed.  An unsigned number is one where the higher order digit is the sign. 1 is negative and 0 is positive.  So 1001 = -7 because it is -2^4 + 0 + 0 + 1 = -8 + 1 =- 7.  

# Example One

```text
         A                      =    7                  =   0111
         B                      =    5                  =   0101

2^n=2^4                         =   16

flipped_B = (2^n - 1) - B       =  16 - 1  - 5 = 10     =   1010

flipped B + 1                    = 10 + 1 = 11           =   1011

A + flipped B + 1                     =  7 + 10 + 1 = 18  = 1 0010     (notice we have 5 bits now)

Now. you could just do as a C compiler would do if you try to fit a 5 bit number into 5 bits.  It would chop it off.  Or
you could do as some other instructions might say just copy off the out-of-bound overflow digit.

But it was want to understand why it works, calculation this:
A + flipped B +1 % mod(2^4)           =   18 % 16 = 2    =    0010

That follows the theory.  It says that the remained of 18 when divided by 16 is 2.

 
```

# Example Two
```text
         A                      =    5                  =   0101
         B                      =    7                  =   0111

2^n=2^4                         =   16

flipped_B = (2^n - 1) - B       =  16 - 1  - 7 = 8     =     1000

flipped B + 1                    = 8 + 1 = 9           =     1001

A + flipped B + 1                     =  5 + 8 + 1      =       14 
A + flipped B +1 % mod(2^4)           =   14 % 16 = 14    =    1110

Now, here the remained of 14 when divided by 16 is 14.  In other words, 14 is not a multiple of 16. Like look at 3/2 = 2/1 + 1/2.  Here the remainer is 1.  So 3 ≡ 1 mod 2. 

The answer is -2*3 + 2*2 + 2*1 + 0 = -8 + 6 = -2
  
```

 
 
