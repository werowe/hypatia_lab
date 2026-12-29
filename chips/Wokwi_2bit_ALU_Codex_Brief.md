> **Earlier ALU design.** This material documents the ADD/XOR/AND/OR circuit or its production assets. For the current ADD/SUB/AND/XOR wiring, see the [shared adder-subtractor lesson](shared_alu/README.md).

# Codex brief — Build the complete two-breadboard 2-bit ALU in Wokwi Web

Hypatia Academy — How Computers Work from the Ground Up

Copy the instructions below into Codex, with the `hypatia_lab` repository open. The goal is a completed, runnable **Wokwi Web** circuit that students can open directly in their browsers, not another schematic or a set of manual assembly instructions.

**Primary delivery requirement: a public Wokwi project that runs on the free web plan.** Students must not need a paid subscription, the instructor's license, Visual Studio Code, locally installed tools, a firmware build on their own computer, or a separately hosted simulation service. Prefer anonymous access through a public link; if saving or copying the project requires an account, verify that a free account is sufficient and document that distinction.

## 1. Reference design and non-negotiable requirements

Read these files first:

- [EveryCircuit and Tinkercad 2-bit ALU lesson](everycircuit_tinkercad_2bit_alu.md): authoritative gate assignments, pin tables, physical placement and signal naming.
- [Actual EveryCircuit ALU](https://everycircuit.com/circuit/5352848489578496): visual reference.
- [Simplifying the Adder](simplifying_the_adder.md): Boolean logic and seven-gate adder.
- [Video production brief](Adder_Video_Codex_Brief.md) and [narration](Adder_Video_Narration.md): educational context.

Use exactly the nine-chip, 29-active-gate implementation, not the optional four-chip 74HC153 version and not a further Boolean simplification. Students must be able to follow the same logic across EveryCircuit, Wokwi, Tinkercad and the assembly animation. The 74HC153 was unavailable in the instructor's Tinkercad inventory; this is why the selection section is constructed using individual gates.

Build the complete circuit on two full-size virtual breadboards with visible jumpers, six interactive switches and three LEDs. It must calculate the result using the actual interconnected gate models, not using an Arduino sketch, firmware, or a single software ALU masquerading as nine ICs. A microcontroller may be used **only in a separate test harness** to drive inputs and observe outputs.

## 2. Verify Wokwi Web and free-plan support before implementation

Consult the current official documentation:
- [Diagram file format](https://docs.wokwi.com/diagram-format)
- [Custom Chips API](https://docs.wokwi.com/chips-api/getting-started)
- [Chip definition and pin names](https://docs.wokwi.com/chips-api/chip-json)
- [GPIO API](https://docs.wokwi.com/chips-api/gpio)
- [Wokwi web simulator](https://wokwi.com/)
- [Wokwi plans and pricing](https://wokwi.com/pricing)
- [Web custom-chip example: 74HC08](https://wokwi.com/projects/409752748182687745)
- [VS Code workflow (optional developer tooling only)](https://docs.wokwi.com/vscode/getting-started)

Use the browser-based editor as the primary target. Check the current free-plan capabilities before coding: two breadboards, all needed public-project components, custom chip creation and execution, source-file handling, and any project limits. The example demonstrates a browser-hosted custom chip, but does not prove that the entire nine-chip design is supported on the free plan. Build and test a small public/free-compatible chip and breadboard proof of concept before generating the full circuit. Include the four custom chip definitions and C sources in the web project itself if native parts are missing. Do not rely on paid custom libraries, an instructor-only subscription, private/unlisted projects, paid CI, or a local simulator for the student experience. If necessary use a minimal web-supported starter project, without letting its microcontroller calculate the ALU result. If free-plan compatibility cannot be established, report the exact blocker rather than promising free access or silently changing the circuit.

The instructor may optionally use VS Code and local scripts for development and validation, but those are not student prerequisites.

Inspect the actual supported component types, breadboard pin identifiers, supply/ground representation, custom chip file naming, supported orientation and any simulation configuration requirements. Do not invent part IDs or assume the online editor and local VS Code integration support identical features.

Use native models for the exact ICs if available and pin-compatible. Otherwise implement four reusable Wokwi custom chip types (74HC86, 74HC08, 74HC32, 74HC04) using the supported Chips API; instantiate them nine times. Each must expose the physical 14-pin DIP pinout, including pin 14 VCC and pin 7 GND, and compute each independent gate from its own inputs. Verify pin change handling, initial state, and output updates, and document ideal digital modeling limitations (power, propagation delay, floating inputs, electrical behavior). Prefer a DIP-shaped representation with numbered pins across the center trench. If Wokwi cannot position custom pins exactly on the breadboard, document and use the closest faithful representation with visible pin-to-strip connections; do not silently replace the breadboards or claim physical fidelity that the renderer cannot provide.

## 3. Boolean logic and names — preserve exact casing

A = A1 A0, B = B1 B0. The incoming carry for the low bit is permanently zero, so that bit is a half adder. Bit 1 is a full adder.

```text
s0 = A0 XOR B0                (alias P0)
C1 = A0 AND B0                (alias G0)
P1 = A1 XOR B1
G1 = A1 AND B1
s1 = P1 XOR C1
T1 = P1 AND C1
c2 = G1 OR T1
R0 = A0 OR B0
R1 = A1 OR B1

q0n = NOT Q0
q1n = NOT Q1
D0 = q1n AND q0n
D1 = q1n AND Q0
D2 = Q1 AND q0n
D3 = Q1 AND Q0

L0 = D0 AND s0
L1 = D1 AND s0
L2 = D2 AND C1
L3 = D3 AND R0
Y0 = (L0 OR L1) OR (L2 OR L3)

H0 = D0 AND s1
H1 = D1 AND P1
H2 = D2 AND G1
H3 = D3 AND R1
Y1 = (H0 OR H1) OR (H2 OR H3)
```

Q0 and Q1 are the switch labels; q0 and q1 are their corresponding EveryCircuit wire labels. Y0 and Y1 are output labels; y0 and y1 are corresponding wire labels. P0 and G0 are aliases, not separate signals or duplicated gates. Preserve both low-bit ADD and XOR branches. D0–D3 are one-hot **decoder** outputs, not data inputs. L0–L3 and H0–H3 are teaching labels for intermediate mux terms; use unambiguous additional labels such as L01/L23 and H01/H23 for the OR pairs. Keep c2 as the independent unsigned ADD carry, even during XOR, AND, OR operations.

| Q1 Q0 | Operation | Y1 | Y0 |
|---|---|---|---|
| 00 | ADD | s1 | s0 |
| 01 | XOR | P1 | s0 |
| 10 | AND | G1 | C1 |
| 11 | OR | R1 | R0 |

## 4. Physical arrangement

Use two full-size 63-column breadboards, with clearly labeled calculation and selection stages. Prefer stacked horizontal boards matching the existing lesson illustration. Row e is directly above the center trench; row f is directly below it. Notches face left.

| Board | ID | IC | Function | Columns |
|---|---|---|---|---|
| A | U1 | 74HC86 | XOR and sum | 5–11 |
| A | U2 | 74HC08 | AND and carry | 23–29 |
| A | U3 | 74HC32 | OR and final carry | 41–47 |
| B | U4 | 74HC04 | Selector inversion | 3–9 |
| B | U5 | 74HC08 | Shared decoder | 13–19 |
| B | U6 | 74HC08 | Low-bit AND paths | 23–29 |
| B | U7 | 74HC08 | High-bit AND paths | 33–39 |
| B | U8 | 74HC32 | Low-bit OR tree | 43–49 |
| B | U9 | 74HC32 | High-bit OR tree | 53–59 |

For a notch-left 14-pin DIP starting at column n: pins 1–7 occupy f(n) through f(n+6), and pins 14–8 occupy e(n) through e(n+6). Confirm against the actual renderer; adapt if necessary and document any differences. Use remaining sockets in each five-hole strip for connections, never overlap IC leads or short opposite sides of the trench. Reserve enough space for switches, LEDs and inter-board wires. If a board model has split rails, explicitly bridge the required segments.

Place four SPDT switches on/near A (A0, B0, A1, B1); two on/near B (Q0, Q1). Each switch must select fixed HIGH or LOW (never floating), with left/right orientation and visible labels documented. Use a documented compatible logic supply with shared +5 V and GND; if simulation uses ideal logic levels rather than actual regulated 5 V, say so and keep real assembly instructions accurate. Connect pin 14 to +5 V and pin 7 to ground on all nine chips. Add nine 100 nF decoupling capacitors where supported; if unavailable in the simulator, retain them in the physical BOM and document the limitation. Connect Y0, Y1 and c2 to individual active-high LEDs through 1 kΩ resistors to ground. Do not connect outputs directly together or drive an LED without a resistor.

Inter-board named nets: s0, s1, P1, C1, G1, R0, R1, c2, +5 V and GND. Use orange data/results, purple carry c2, blue selector signals, green decoded D signals, red supply, black ground. Route short orthogonal paths with readable bends and minimal crossings. Label U1–U9, the switches, result LEDs and the signal names; if wire labels are not available in Wokwi, use supported text annotations plus a separate numbered wire legend and pin table. Do not invent unsupported diagram properties.

## 5. Exact pin assignment

Use the current lesson's complete nine-chip checklist as the source of truth. Below is a standalone net-oriented transcription. NC means an unused **output**; every unused input goes to GND. Every chip also has pin 7 = GND and pin 14 = +5 V. Pins listed here as outputs drive their named net; all same-named inputs join that net.

| IC | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U1 74HC86 | A0 | B0 | s0 | A1 | B1 | P1 | s1 | P1 | C1 | NC | GND | GND |
| U2 74HC08 | A0 | B0 | C1 | A1 | B1 | G1 | T1 | P1 | C1 | NC | GND | GND |
| U3 74HC32 | G1 | T1 | c2 | A0 | B0 | R0 | R1 | A1 | B1 | NC | GND | GND |
| U4 74HC04 | Q0 | q0n | Q1 | q1n | GND | NC | NC | GND | NC | GND | NC | GND |
| U5 74HC08 | q1n | q0n | D0 | q1n | Q0 | D1 | D2 | Q1 | q0n | D3 | Q1 | Q0 |
| U6 74HC08 | D0 | s0 | L0 | D1 | s0 | L1 | L2 | D2 | C1 | L3 | D3 | R0 |
| U7 74HC08 | D0 | s1 | H0 | D1 | P1 | H1 | H2 | D2 | G1 | H3 | D3 | R1 |
| U8 74HC32 | L0 | L1 | L01 | L2 | L3 | L23 | Y0 | L01 | L23 | NC | GND | GND |
| U9 74HC32 | H0 | H1 | H01 | H2 | H3 | H23 | Y1 | H01 | H23 | NC | GND | GND |

For quad gates the independent gate tuples (input, input, output) are (1,2,3), (4,5,6), (9,10,8), (12,13,11). For 74HC04 the (input, output) tuples are (1,2), (3,4), (5,6), (9,8), (11,10), (13,12). Check against the linked datasheets in the lesson.

## 6. Generate the project from a single wiring specification

Create a new directory `chips/wokwi_2bit_alu/`. Do not modify the instructional reference file or unrelated repository files.

- `netlist.json`: chip IDs/types, gate functions, pin direction and net mappings, power, switches/LEDs, socket locations, and wire routing/color metadata. Represent aliases explicitly. Give each jumper stable source/destination pin or hole identifiers and a net name.
- `generate_diagram.py`: deterministic script producing the actual Wokwi `diagram.json` from the netlist, including both boards, all components and connections. Validate unique IDs, valid part/pin names, correct socket occupancy, rail connections, no floating inputs and no multiple driven outputs per logic net. Fail loudly on inconsistencies. Do not implement the ALU using firmware in the student version.
- `diagram.json`: full interactive Wokwi Web project diagram, checked into Git rather than only generated on demand. Verify the supported workflow for loading it into the browser editor; do not assume there is a one-click import or an official project-publishing API.
- Custom chip source and definition files, using the supported Wokwi packaging/naming conventions; configuration and build files if necessary. Include any minimal runtime required solely to start the simulator, with no ALU logic.
- `README.md`: put the verified public Wokwi Web project link at the top after publication. Give classroom instructions (open URL, click Start Simulation, toggle the six input switches, observe the three LEDs). Explain whether a free account is required to run, save, copy or edit the project. Provide separate instructor steps to create a public project in the browser, transfer the diagram and all custom chip files using the supported web workflow, save it and obtain its public URL. Optional VS Code development instructions must be separate. Never request the instructor's password.
- `WEB_DEPLOYMENT.md`: record the verified web project creation workflow, source files and their exact editor filenames, free-plan compatibility findings, publishing steps and any limitations. If the instructor must perform the final publish action, provide precise instructions and leave the URL marked pending rather than fabricating one.
- `wiring.csv`: one jumper per row, including board, endpoint pin, actual socket, net, color and stable sequence number; document switched supply and LED connections.
- `test_vectors.csv`, validation script(s), and `test_results.md`: expected and observed results with test method and actual status.
- A readable whole-circuit screenshot (if actually rendered) and close-ups of calculation and selection boards, plus a separate clearly labeled schematic/placement diagram if useful. Store rendered images under the project directory.
- `assembly_steps.json`: ordered steps for Manim showing board placement, sequential IC placement, power, inputs, half adder, full adder, OR operation, inter-board bundle, decoder, each mux AND stage, OR trees, outputs and final tests. Reference the exact same part IDs and jumper IDs as the netlist; preserve final geometry.

The JSON and CSV should be useful for the separate Manim assembly animation without having to reconstruct wiring from a screenshot.

## 7. Test all 64 states

Default switches: A = 11 (3), B = 01 (1), Q1 Q0 = 00.

| Q1 Q0 | Operation | Y1 Y0 | c2 |
|---|---|---|---|
| 00 | ADD | 00 | 1 |
| 01 | XOR | 10 | 1 |
| 10 | AND | 01 | 1 |
| 11 | OR | 11 | 1 |

Test all 16 operand pairs and all four operations (64 cases). The reference expected results must be computed independently of the gate netlist: ADD = (A+B) mod 4, XOR = A ^ B, AND = A & B, OR = A | B; c2 = (A+B >= 4) for all modes. D0–D3 must be one-hot and correspond to the operation, and verify s0, C1, P1, G1, s1, T1, R0, R1, q0n, q1n and all mux terms independently.

Run static electrical connectivity and Boolean netlist tests first. Test each custom chip's gate truth tables, including each physical channel independently. Then, if supported, automate actual Wokwi simulation with a separate test project/harness driving the six inputs and measuring outputs after settling; do not connect its outputs against the manual switches. Use Wokwi's supported test/automation tooling or a manual test matrix when necessary. Do not call a Python-only gate evaluation a Wokwi simulation. Clearly record whether actual Wokwi startup, switch interaction, all 64 live cases, and layout inspection have been performed or are still pending. If the environment lacks browser access, an account or a supported runtime, deliver the project with precise web setup instructions, disclose that limitation, and do not claim tests passed. Paid developer tools may accelerate testing but must not be required for students.

### Free web access acceptance test

After authorized publication, open the public URL in a fresh logged-out/private browser session using the regular Wokwi website. Verify the full diagram and all custom chips are loaded and that the simulation starts. Repeat with an ordinary free account if sign-in is required or to verify copying/editing. Toggle the operand and selector switches and verify all four example operations against the table above, including the independent c2 carry. Confirm there is no subscription prompt, no paid-feature dependency, no desktop installation and no need for the instructor's login. Record what worked anonymously, what required a free account, and any unverified capability in `test_results.md`. A successful paid-account or VS Code test alone is not proof of free student access.

## 8. Acceptance and handoff

Inspect the rendered diagram at normal and zoomed sizes. The student must be able to identify both breadboards, each real DIP pin, all input/output labels, decoder and mux branches, and trace each jumper from its source to its destination. Verify that the implemented circuit contains exactly nine logic packages and 29 active gates (3 XOR, 15 AND, 9 OR, 2 NOT). Keep all unused input pins defined and all unused output pins unconnected.

Deliver the working project files, test report and screenshots, together with the verified public browser URL if an authorized publish has occurred. The primary student workflow must be: open the URL, start the simulation, and toggle switches. Include a short student exercise with A=11 and B=01 and all four selector settings. For instructor setup, include exact browser-editor steps and any optional local generation commands. If Codex cannot publish through an authorized session, give the instructor the files and browser instructions for manual publication, and mark the free-plan public-link checks as pending. Do not mark the web delivery complete until the free web access acceptance test passes. Keep the circuit usable without a microcontroller computing the result. If any simulator limitations prevent exact fidelity, explain them clearly and request a decision before changing the architecture. Do not publish, push, or change existing lesson/video files unless the instructor authorizes those additional actions.

The result should let the instructor open Wokwi Web, turn the six switches, demonstrate the seven-gate adder, select the four ALU operations, and capture the screen for the video. Students should be able to open the same public circuit in their browser without paying, and cross-reference the same names in EveryCircuit and the same pin wiring in Tinkercad.

