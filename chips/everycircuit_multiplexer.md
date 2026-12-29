> **Earlier ALU design.** This material documents the ADD/XOR/AND/OR circuit or its production assets. For the current ADD/SUB/AND/XOR wiring, see the [shared adder-subtractor lesson](shared_alu/README.md).

@Muse - This circuit extends the 7-gate 2-bit ripple-carry adder into a 2-bit ALU supporting **ADD**, **XOR**, **AND**, and **OR**.

https://everycircuit.com/circuit/5352848489578496

## Architecture

- **Reused Adder & Logic Signals:**
  - Bit 0 reuses #s0 ($A_0 \oplus B_0$) for both ADD sum and XOR, and #C1 ($A_0 \cdot B_0$) for both carry-out and AND. One new OR gate computes #R0 ($A_0 + B_0$).
  - Bit 1 reuses #P1 ($A_1 \oplus B_1$) for XOR and #G1 ($A_1 \cdot B_1$) for AND, alongside #s1 and #c2 for ADD. One new OR gate computes #R1 ($A_1 + B_1$).
- **Shared 2-to-4 Decoder:** Two NOT gates (#q1n, #q0n) and four AND gates decode #Q1 and #Q0 into one-hot select lines #D0 (00 = ADD), #D1 (01 = XOR), #D2 (10 = AND), and #D3 (11 = OR).
- **4-to-1 Multiplexers:** Two 4-to-1 multiplexers (each built from four AND gates and three OR gates) route the selected operation to output LEDs #Y1 and #Y0, while #C2 continuously displays the ADD carry-out.

## Verification ($A = 11_2$, $B = 01_2$)

| #Q1 | #Q0 | Operation | #Y1 | #Y0 | #C2 |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | ADD | 0 | 0 | 1 |
| 0 | 1 | XOR | 1 | 0 | 1 |
| 1 | 0 | AND | 0 | 1 | 1 |
| 1 | 1 | OR | 1 | 1 | 1 |
