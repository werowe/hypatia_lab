# Four-chip 2-bit ALU

[Run the public four-chip Wokwi ALU](https://wokwi.com/projects/484752111020633089) · [Interactive simulator](../multiplexer.html) · [Wokwi diagram](diagram.json) · [Jumper table](wiring.csv) · [64 test vectors](test_vectors.csv)

| S₁ S₀ | Operation | 74HC153 input per bit |
|---|---|---|
| 00 | ADD | C0, shared arithmetic result |
| 01 | SUB | C1, shared arithmetic result |
| 10 | AND | C2, bitwise AND |
| 11 | XOR | C3, bitwise XOR |

U1 (74HC86) conditions each B bit with S₀ and computes the two independent bitwise XOR results. U2 (74HC08) computes the two bitwise AND results. Tie unused inputs LOW and leave their outputs open.

U3 (74HC283) receives the two A bits, conditioned B bits, and S₀ at its initial carry input. Ground the four upper operand inputs. The third sum output (pin 13, S3) then equals the carry out of the second bit. Leave the fourth sum and package-wide carry open.

U4 (74HC153) selects Y₀ and Y₁ together. Ground both active-low enables. Wire each arithmetic result to both corresponding arithmetic data pins. Switch S₁ connects to selector B, and S₀ to selector A.

The purple C₂ line bypasses U4. ADD uses it as unsigned carry. SUB reads 1 as no unsigned borrow and 0 as borrow. For logic selections the LED shows the arithmetic circuit's background carry, with S₀ still controlling that circuit.

The breadboard uses a 5 V supply, six SPDT inputs, and three LEDs with 1 kΩ series resistors. Add one 100 nF bypass capacitor across each IC's supply for a physical build.

## Run in Wokwi

Create a Blank Diagram project. Add four C custom chips named 74hc86, 74hc08, 74hc283, and 74hc153. Paste each corresponding chip definition and C file into its tab, then paste [diagram.json](diagram.json) into the diagram tab. Fit the diagram and start the simulation. The [public four-chip project](https://wokwi.com/projects/484752111020633089) opens and runs without signing in. The [earlier nine-chip ALU design](https://wokwi.com/projects/484675731671668737) uses a different selector map.

The Wokwi chip drawings sit above the board and connect to their assigned sockets by explicit leads. This avoids automatic contacts between the custom-chip graphics and the breadboard. The jumper endpoints and electrical connections match the wiring table.

With A = 11 and B = 01, predict the four Y values in selector order. They are **00, 10, 01, 10**. To distinguish SUB from XOR, use A = 00 and B = 01. SUB gives **11** with C₂ = 0, and XOR gives **01**. With A = 01 and B = 01, ADD gives **10**, tracing a carry from the low bit to the high bit.

Run **python3 build.py** with a C compiler to regenerate the diagram, wiring, and vectors. The verifier checks connected breadboard strips, compiles the actual Wokwi chip models against a host GPIO mock, and checks all 64 stable input combinations against independent formulas.
