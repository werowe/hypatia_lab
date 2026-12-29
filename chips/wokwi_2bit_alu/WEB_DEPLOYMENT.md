> **Earlier ALU design.** This material documents the ADD/XOR/AND/OR circuit or its production assets. For the current ADD/SUB/AND/XOR wiring, see the [shared adder-subtractor lesson](../shared_alu/README.md).

# Wokwi Web deployment

## The tested editor workflow

1. Open a [Blank Diagram Project](https://wokwi.com/projects/new/blank).
2. In Simulation, choose **Add a new part → Custom Chip**. Enter each of these names in turn and select **C**. Use **Create Chip** to generate its paired tabs.
3. Replace each tab’s text with its identically named file from this directory. Keep the names lowercase.

| Name to enter | Definition tab | C tab |
|---|---|---|
| 74hc04 | 74hc04.chip.json | 74hc04.chip.c |
| 74hc08 | 74hc08.chip.json | 74hc08.chip.c |
| 74hc32 | 74hc32.chip.json | 74hc32.chip.c |
| 74hc86 | 74hc86.chip.json | 74hc86.chip.c |

4. Open **diagram.json**, select all, and paste in this project’s [diagram.json](diagram.json). This replaces the four placeholders that the editor added with all nine wired chip instances, the two full-size boards, and the switches and indicators. The tested route uses text paste in the web editor.
5. Under the diagram’s menu choose **Fit**. Start Simulation and check the four cases in the README. Blank Diagram Project needs no firmware files.
6. After publication is authorized, sign in with the instructor’s Wokwi account. Use **Save** for the public project, then use **Share** to copy its public project link. If the editor offers a visibility choice, choose **Public**. Confirm that the resulting link opens the saved project in a fresh logged-out browser. The blank template URL opens a new editor.
7. In that separate session, start the simulation and repeat all four selector examples. If the site requires signing in, use an ordinary Community account to check whether running, copying and editing work. Record the results before distributing the link.

The [earlier nine-chip ALU design](https://wokwi.com/projects/484675731671668737) passed the logged-out run and four-operation verification. The original public save also succeeded while signed out.

The logged-out editor let us create all four C custom chip pairs, paste the complete circuit, run it, and interact with its six switches without a plan prompt. Community advertises public projects and simulations. Community-account copying and editing remain untested. [Plans](https://wokwi.com/pricing) · [Custom chip editor instructions](https://docs.wokwi.com/chips-api/getting-started)

## Physical representation and simulator limits

- All chips have physical DIP pin order, pin 14 VCC and pin 7 GND. Wokwi renders its generic rotated custom breakout graphic with a wider pin span than the breadboard trench. Packages are shown over their assigned seven columns, with **explicit visible leads** from package contacts to the intended e/f sockets. The connected strips and pin references are in the wiring table.
- The eight inter-board data and carry jumpers retain the lesson’s exact terminal holes. Wokwi rail holes have independent numbering. The generator maps the used rail holes and bridges the left/right and upper/lower segments.
- The VCC and GND symbols establish ideal logic levels. Chip inputs and power are watched for changes. The model forces outputs LOW if power is absent and does not model HC electrical thresholds, analogue current, supply impedance, floating behavior, propagation delay, or CMOS output behavior in an unpowered physical device.
- The 1 kΩ series resistors are present for all three active-high LEDs. Nine local 100 nF capacitors remain in the physical BOM and assembly data. A suitable ceramic-capacitor model was not verified in the web editor, so decoupling is not simulated.
- The switch orientation is left HIGH, right LOW. Bounce is disabled for stable demonstrations. The gate model and socket graph leave all unused inputs at ground and unused outputs open.

[Diagram format](https://docs.wokwi.com/diagram-format) · [Pin definitions](https://docs.wokwi.com/chips-api/chip-json) · [GPIO API](https://docs.wokwi.com/chips-api/gpio) · [SPDT switch pinout](https://docs.wokwi.com/parts/wokwi-slide-switch)
