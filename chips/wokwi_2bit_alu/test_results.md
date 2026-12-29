> **Earlier ALU design.** This material documents the ADD/XOR/AND/OR circuit or its production assets. For the current ADD/SUB/AND/XOR wiring, see the [shared adder-subtractor lesson](../shared_alu/README.md).

# Verification report

| Check | Result | Method |
|---|---|---|
| Nine specified packages and 29 active gates | Passed | Gate list and generated physical graph |
| Connected socket strips and rail segments, one lead per hole, open unused outputs | Passed | Independent graph checks on generated Wokwi diagram |
| Every chip channel in all input states | Passed | Compiled all four C models against a host GPIO mock, including unused channels |
| All 64 states and internal signals | Passed | Executed the actual C chips connected by the host GPIO mock and compared against independent arithmetic and bitwise formulas |
| Anonymous breadboard/custom-chip proof | Passed | Started the reference 74HC08 in the signed-out editor, wired it through two full-size breadboards, and observed 1 AND 1 → 1 in the browser |
| Full web startup and all 64 stable output cases | Passed in unsaved blank project | Compiled the four C types and toggled the six switches in a signed-out Wokwi Web session. Read the rendered Y1, Y0, and c2 LED indicators after settling. The Gray-code sweep visited all 64 distinct states. |
| Layout inspection | Passed with virtual DIP compromise | Inspected the rendered circuit and both board sections. The green Wokwi breakouts are wider than the textbook DIP over the trench. Their contacts are explicitly connected to the specified e/f sockets. |
| Saved public link and anonymous open-and-run | Passed | Opened the [earlier nine-chip ALU design](https://wokwi.com/projects/484675731671668737) in a new signed-out tab, checked all four chip source pairs, started the simulation, and verified ADD 00, XOR 10, AND 01, OR 11 for A=11 and B=01. c2 stayed high. No login or payment prompt appeared. |
| Community-account copy/edit | Not tested | Saving the original public project succeeded while signed out. Copy/edit under a Community account was outside this acceptance check. |
| Live EveryCircuit comparison | Pending | The shared example was inaccessible to the research tool. The instructor’s supplied lesson and netlist provided the authoritative pin and socket mappings. |

[Live Wokwi observations](web_observations.csv) record visible output values. [Host observations](test_vectors.csv) separately record internal and output values from the GPIO mock. The host tests do not represent live Wokwi readings of the intermediate signals.
