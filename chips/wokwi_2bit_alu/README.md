> **Earlier ALU design.** This material documents the ADD/XOR/AND/OR circuit or its production assets. For the current ADD/SUB/AND/XOR wiring, see the [shared adder-subtractor lesson](../shared_alu/README.md).

# Hypatia Academy · Two-breadboard Wokwi ALU

**[Open the public Wokwi project](https://wokwi.com/projects/484675731671668737).** Students can open it, start the simulation, and toggle switches without signing in or paying. See [test results](test_results.md) and [web deployment](WEB_DEPLOYMENT.md).

## Classroom exercise

Start the simulation. Each slide switch is **1 on the left** and **0 on the right**. A1 and A0 form operand A, B1 and B0 form operand B, and Q1 and Q0 select the operation. Read Y1 before Y0. The independent c2 LED always reports the unsigned addition carry.

Keep A = 11 and B = 01. Predict the two output LEDs at each selector setting, then check whether c2 changes.

| Q1 Q0 | Operation | Y1 Y0 | c2 |
|---|---|---|---|
| 00 | ADD | 00 | 1 |
| 01 | XOR | 10 | 1 |
| 10 | AND | 01 | 1 |
| 11 | OR | 11 | 1 |

Board A calculates the adder and other operation results. Board B shares D0–D3 between the two mux channels. GPIO on the nine independent gate packages produces the outputs. The web project contains no microcontroller or sketch.

## Wire legend

Red is supply, black is ground, orange is operation data and results, purple is c2, blue is Q and inverted Q, and green is D0–D3. Use [the complete jumper table](wiring.csv) and these exact inter-board signal references.

| Signal | Board A source | Board B destination |
|---|---|---|
| s0 | U1 pin 3, j7 | U6 pin 2, j24 |
| C1 | U2 pin 3, j25 | U6 pin 10, d27 |
| R0 | U3 pin 6, j46 | U6 pin 13, d24 |
| s1 | U1 pin 8, d11 | U7 pin 2, j34 |
| P1 | U1 pin 6, j10 | U7 pin 5, j37 |
| G1 | U2 pin 6, j28 | U7 pin 10, d37 |
| R1 | U3 pin 8, d47 | U7 pin 13, d34 |
| c2 | U3 pin 3, j43 | carry terminal j63 |

Board B i24 → i27 is the local s0 branch to both low-bit inputs. The ground and positive rails bridge separately.

![Actual Wokwi overview](screenshots/overview.jpg)

[Calculation board close-up](screenshots/calculation.jpg) · [Selection board close-up](screenshots/selection.jpg)

## Instructor and maintainer files

The [web deployment instructions](WEB_DEPLOYMENT.md) specify the exact browser files and steps. For optional local development, run these from this directory. The host checks need Python 3 and a C compiler. Students only need a browser after a public project is saved and verified.

    python3 generate_chips.py
    python3 generate_diagram.py
    python3 validate.py

[Netlist](netlist.json) · [Generated diagram](diagram.json) · [Assembly steps](assembly_steps.json) · [Host test vectors](test_vectors.csv) · [Live web observations](web_observations.csv)
