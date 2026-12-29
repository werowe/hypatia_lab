> **Earlier ALU design.** This material documents the ADD/XOR/AND/OR circuit or its production assets. For the current ADD/SUB/AND/XOR wiring, see the [shared adder-subtractor lesson](shared_alu/README.md).

# Codex production brief: Why a 2-bit ALU needs only seven adder gates

**Project:** Hypatia Academy — How Computers Work from the Ground Up  
**Audience:** Students aged 12–17 who already know basic Boolean algebra and logic gates.  
**Instructor and narrator:** Walker Rowe  
**Source:** [Simplifying the adder](https://github.com/werowe/hypatia_lab/blob/main/chips/simplifying_the_adder.md), reviewed on 28 December 2026 (blob b8af566c6e6224aace381c2fb36bf4a4b73b5890). Use the section “Build a compact 2-bit ALU: simplifying the adder” as the primary lesson, with the multiplexer section as context.

## 1. Task for Codex

Build a complete, editable, five-minute **silent visual rough cut** using Python and Manim Community Edition. This is a working teaching video, not just a slideshow or a storyboard. The instructor will use it to learn the material, rehearse the narration, and eventually replace or supplement some animated footage with recordings from EveryCircuit and Tinkercad.

Create the seven scenes specified below, render them individually, concatenate them in order, and provide editable source and a scene manifest. The detailed explanation and visual proof of why the first full adder reduces to a half adder is the central teaching objective. Do not abbreviate that proof to a single equation or skip straight to a finished diagram.

The audience should leave knowing:

1. Why the rightmost (least-significant) column has no incoming carry in ordinary addition.
2. How three Boolean identities simplify the full-adder equations.
3. Exactly which three gates can disappear and which two must remain.
4. Why bit 1 still requires a full adder.
5. How the seven-gate circuit produces all three bits of an unsigned result.
6. How shared XOR/AND signals can feed a multiplexer rather than duplicating gates.
7. Why this optimization does not apply directly to a selectable carry-in or a shared two's-complement add/subtract unit.

### Technical requirements

- Output: 3840 × 2160, 30 fps, 16:9, total duration 300 seconds (9,000 frames), silent. A 1920 × 1080 preview is desirable before producing the 4K master.
- Use Manim vector geometry for gates, wires, ports, binary digits, equations, signal highlighting, arithmetic columns and truth tables. Use MathTex for mathematics and Text for plain English.
- Hypatia design: dark navy/charcoal background, teal for shared XOR/AND logic, amber for carry signals, white for labels, green for asserted logic, muted gray for inactive wires. Always show numerical 0/1 labels, not just colors. Distinguish highlighted signal paths from asserted electrical values.
- Use a consistent gate convention: proper XOR symbol (extra curved input line), AND and OR symbols, left-to-right signal flow, distinct junction dots at connections, no dots where wires merely cross. Label inputs at every stage and make signal direction obvious.
- Reserve a small bottom-safe area for future English subtitles. Make equations large and legible at 1080p and on a phone; do not cram full equations, diagrams and captions onto one frame. Avoid tiny pin labels. Keep visual pacing slow during the proof so a student can read each transformation.
- Use progressive construction, TransformMatchingTex (where suitable), intentional pauses, and animated moving highlights rather than constant motion. Show one operation at a time; no unnecessary decorative animation.
- No stock footage, music, AI speech, simulated human presenter, or copyrighted visuals. Produce silent video for Walker's own microphone recording. Do not fake the look of a simulator: clearly label the two replaceable schematic sections as “Circuit demonstration” in the scene manifest; visual footage itself should be clean and usable.
- Preserve distinct scene clips with stable filenames for replacement in DaVinci Resolve. Each clip must have exact duration and frame count, identical video settings, and a clean beginning/end. Use cut-compatible transitions; if additional handles are generated, place them in separate files, not within the timed master.
- Do not require external circuit software to produce this initial rough cut. Do not claim to have built or tested real EveryCircuit or Tinkercad projects.
- Use selector names Q1/Q0 (or SEL1/SEL0), not S1/S0, because S1/S0 are the sum bits.
- Give the teacher enough explanatory on-screen text to reconstruct the logic independently even while the video is muted.

## 2. Timing and filenames

| Time | Duration | Clip | Main idea |
|---|---:|---|---|
| 00:00–00:25 | 25 s | 01_why_simplify.mp4 | Motivation: avoid a huge circuit |
| 00:25–00:55 | 30 s | 02_full_adder_anatomy.mp4 | Carry-in, propagate, generate |
| 00:55–02:25 | 90 s | 03_boolean_proof.mp4 | Full-adder to half-adder derivation |
| 02:25–03:10 | 45 s | 04_seven_gate_circuit.mp4 | Build the 2-bit circuit and trace 3 + 1 |
| 03:10–03:45 | 35 s | 05_everycircuit_placeholder.mp4 | Replaceable demonstration of switches and results |
| 03:45–04:30 | 45 s | 06_tinkercad_placeholder.mp4 | Replaceable breadboard/chip demonstration and gate reuse |
| 04:30–05:00 | 30 s | 07_mux_and_recap.mp4 | Select ADD, XOR, AND, OR; limitations |
| **Total** | **300 s** | **adder_rough_cut.mp4** | |

## 3. Scene-by-scene implementation, with exact narration

Use the narration passages verbatim as the baseline recording script. They are paced for an instructor speaking deliberately, with short pauses for transformations. The narration is NOT to be synthesized. Stage directions are not spoken.

### Scene 01 — Why simplify? (00:00–00:25)

**Manim**

- Begin with two 2-bit operands and the goal: ADD, XOR, AND, OR selected by a multiplexer. Draw a simple conceptual block diagram, not a fully wired ALU.
- Zoom in on the addition block. Reveal two ordinary full adders, then ten simple gate icons grouped into two groups of five.
- Highlight the group at bit 0. Title: “Can we remove three gates?”
- Show the comparison “10 → 7 arithmetic gates” and “30% fewer arithmetic gates.” Keep the comparison separate from MUX gate count.

**Narration**

> We are building a small arithmetic logic unit, or ALU. We want it to add two binary numbers and perform logical operations. But if we build every operation separately, our circuit quickly becomes complicated. Today we will simplify the adder from ten gates to seven. The interesting part is that we can prove why those three gates are unnecessary using Boolean algebra.

### Scene 02 — Anatomy of a full adder (00:25–00:55)

**Manim**

- Show a simple binary addition column with inputs A_i, B_i, C_i and outputs S_i and C_{i+1}.
- Build the five-gate full adder progressively:
  1. XOR of A_i and B_i produces P_i.
  2. AND of the same inputs produces G_i.
  3. XOR of P_i and C_i produces S_i.
  4. AND of P_i and C_i produces T_i.
  5. OR of G_i and T_i produces C_{i+1}.
- As each gate appears, write its equation next to it.
- Show a zoomed-in bit-0 column of ordinary addition, aligned vertically as on paper (rightmost column is bit 0). Place the fixed label C_0 = 0 at the carry-in port, stating “No previous column.”
- Do NOT suggest that the carry-out from bit 0 is necessarily zero.

**Narration**

> A full adder adds three bits: A, B, and an incoming carry. First we XOR A and B to obtain P, called propagate. We AND them to obtain G, called generate. Then we combine P with the carry to produce the sum and the outgoing carry. But ordinary addition begins at the rightmost column. There is no earlier column to send a carry into it. So C zero is always zero.

### Scene 03 — The detailed Boolean proof (00:55–02:25)

This scene must be the most carefully animated part of the production. Keep the bit-0 full-adder gate diagram visible in a compact panel where possible. Stage each line of mathematics in successive steps so the viewer understands causation. The equation text below is canonical.

| Absolute time | What must happen |
|---|---|
| 00:55–01:05 | Highlight the carry-in port of the bit-0 diagram and replace its variable label with C₀ = 0. Show the explanation “No previous bit → no incoming carry.” Show a binary column with the carry row empty or zero. |
| 01:05–01:15 | Introduce the identity X ⊕ 0 = X using a real two-row truth table: X=0 gives 0; X=1 gives 1. Animate an XOR whose second input is fixed low. State “XOR with zero passes the other input unchanged.” |
| 01:15–01:29 | Show S₀ = P₀ ⊕ C₀. Substitute P₀ = A₀ ⊕ B₀ and C₀ = 0: S₀ = (A₀ ⊕ B₀) ⊕ 0. Highlight only the outer XOR by boxing it. Transform to S₀ = A₀ ⊕ B₀. In the circuit, bypass and remove the second XOR, connecting P₀ directly to S₀. |
| 01:29–01:41 | Show the two carry identities with two-row tables or input/output demonstrations: X ∧ 0 = 0 (always low), X ∨ 0 = X (unchanged). Keep the fixed-zero input amber and the affected term emphasized. |
| 01:41–01:57 | Build the full carry equation C₁ = G₀ ∨ (P₀ ∧ C₀). Substitute definitions: C₁ = (A₀ ∧ B₀) ∨ ((A₀ ⊕ B₀) ∧ 0). Highlight the inner AND-to-zero term and simplify to C₁ = (A₀ ∧ B₀) ∨ 0. The carry-propagation AND becomes a constant-zero branch; gray out this gate, but do not yet remove the OR. |
| 01:57–02:07 | Apply X ∨ 0 = X to obtain C₁ = A₀ ∧ B₀. Bypass the OR, route G₀ directly to C₁, and remove both the carry-propagation AND and the now-unnecessary OR. Keep the original A₀ AND B₀ gate. |
| 02:07–02:16 | Show the two remaining equations together beside the final half-adder symbol-level diagram: S₀ = A₀ ⊕ B₀ and C₁ = A₀ ∧ B₀. Animate all four possible input combinations with labeled sum and carry values, or reveal the four-row truth table progressively. |
| 02:16–02:25 | Show the before/after gate inventory: 2 XOR + 2 AND + 1 OR → 1 XOR + 1 AND. Mark exactly which one of each gate was removed. Then connect a live C₁ wire from the half adder into the next bit's full adder and state “C₁ can be 0 or 1 — keep the full adder at bit 1.” |

**Narration**

> Let's prove this, rather than take it on faith. In the first column, we know that the carry-in is zero.
>
> Start with the sum equation. Normally the sum is P XOR carry-in. P itself is A XOR B. Now substitute zero for the carry. What happens when we XOR anything with zero? Zero XOR zero is zero. One XOR zero is one. The original value passes through unchanged.
>
> So we do not need that second XOR gate. Our sum is simply A zero XOR B zero.
>
> Now look at the outgoing carry. We have two ways to produce a carry: generate one directly, or propagate an incoming one. The second AND gate combines P with the carry-in. Anything AND zero is zero. That entire branch is now zero.
>
> We are left with A AND B, OR zero. Anything OR zero equals itself. So the OR gate is unnecessary too. We can connect the original AND gate directly to the carry output.
>
> Look at what remains: one XOR gate for the sum, and one AND gate for the carry. This is a half adder. We removed three gates without changing the result. But the next column might receive a carry of one. So that column still needs a full adder.

### Scene 04 — Build and trace the seven-gate circuit (02:25–03:10)

**Manim**

- Build bit 0 first; then add the five-gate full adder for bit 1. Label all gates, intermediate nodes and output ports with these equations:

  - Bit 0: P0 = A0 XOR B0; G0 = A0 AND B0; S0 = P0; C1 = G0.
  - Bit 1: P1 = A1 XOR B1; G1 = A1 AND B1; S1 = P1 XOR C1; T1 = P1 AND C1; C2 = G1 OR T1.

- Draw the fan-out of C1 explicitly to both the bit-1 second XOR and the bit-1 second AND. The first pair of gates in bit 1 receive only A1 and B1.
- Count physical *logical gate symbols* as they appear: two at bit 0 plus five at bit 1 equals seven. Three XOR, three AND, one OR.
- Place the arithmetic example 11₂ + 01₂ in a right-aligned column above the schematic. Trace it sequentially, not by jumping to the result:
  - A0=1, B0=1 → P0=S0=0, G0=C1=1.
  - A1=1, B1=0 → P1=1, G1=0.
  - C1=1 reaches both relevant gates: S1=0, T1=1, C2=1.
  - Output C2 S1 S0 = 100₂ = 4. Show two output LEDs (00) and separate carry LED (1). Explain “Unsigned carry-out, not automatically signed overflow.”

**Narration**

> Now we connect our half adder to the full adder for the second column. Two gates here, five gates there: seven gates altogether.
>
> Let's add three and one. In binary, that's one-one plus zero-one. The first column adds one and one, producing a sum of zero and a carry of one. In the second column, one XOR zero is one. XOR that with the incoming carry, and the sum becomes zero. The carry is propagated out of that column. Our three result bits are one-zero-zero, which is four. The two-bit output is zero-zero; the separate carry tells us the result did not fit in two bits.

### Scene 05 — EveryCircuit demonstration placeholder (03:10–03:45)

**Replaceable footage.** Render an animated seven-gate schematic using ordinary Manim logic symbols, not an imitation of the EveryCircuit UI.

- Show four switches in order A1, A0, B1, B0; two sum LEDs S1 and S0; a third LED for C2.
- Animate three test cases in this order; keep the values steady long enough to read:

| A | B | C2 | S1 S0 | Decimal check |
|---|---|---|---|---|
| 01 | 01 | 0 | 10 | 1 + 1 = 2 |
| 11 | 01 | 1 | 00 | 3 + 1 = 4 |
| 11 | 11 | 1 | 10 | 3 + 3 = 6 |

- Show the highlighted carry wire C1 on cases that generate it. All displayed values must come from the Boolean equations.
- Keep this independent 35-second clip as a replacement target. When I later record my real EveryCircuit design, I will show the same three cases with the same order and timing, approximately 9 seconds each plus setup and closing.

**Narration**

> Here is the circuit I want to build in EveryCircuit. Four switches provide the two binary numbers, and three LEDs show the result, including the carry. First, one plus one is two. Next, three plus one is four. Finally, three plus three is six. Try to predict the LEDs before I change the switches. If the results agree with the arithmetic, we can move on to connecting the multiplexer.

### Scene 06 — Tinkercad/breadboard placeholder (03:45–04:30)

**Replaceable footage.** Produce a Manim animation of three generic DIP chip packages and an explanatory chip-level schematic. Use chip labels and internal gate groups, not a fictitious breadboard pin-by-pin wiring diagram. This will later be replaced or augmented by my real Tinkercad footage.

- Display 74HC86 (4 XOR, 3 used), 74HC08 (4 AND, 3 used), 74HC32 (4 OR, 1 used). Visualize used gates highlighted and spare slots faded. Distinguish logical gate count from IC package count: seven logical gates fit within three quad-gate ICs.
- If showing the actual circuit, route the seven gates with clearly named wires. Do not assert specific Tinkercad inventory support; do not invent pin numbers. Only draw practical wiring if you verify the manufacturer pinouts and available simulator parts. For hardware show a defined input level, appropriate supply/ground, LED series resistors and local 100 nF decoupling per IC; unused CMOS inputs must not float.
- Demonstrate sharing: P1/P0 taps form the bitwise XOR result; G1/G0 taps form bitwise AND. Recolor the existing wires rather than creating duplicate XOR/AND gates.
- For OR as the fourth operation, add two OR gates only if needed (two spare OR slots in 74HC32 can provide them). Show A_i OR B_i or P_i OR G_i, not both implementations.
- Hold a final clean annotated schematic for the instructor to pause. Keep the 45-second clip as an independent replacement target.

**Narration**

> On a breadboard, or in Tinkercad if the parts are available, we can use three types of integrated circuit. The seventy-four H C eighty-six contains four XOR gates. The H C zero-eight contains four AND gates, and the H C thirty-two contains four OR gates. We only need seven of those twelve gates for our adder.
>
> Now notice something useful. Our adder already contains the XOR and AND of each pair of input bits. We can take those intermediate signals directly to the multiplexer. There is no need to build another set of XOR and AND gates.

### Scene 07 — Multiplexer and recap (04:30–05:00)

**Manim**

- Collapse the seven-gate circuit into a labeled shared-logic block with ADD (sum), XOR (P), AND (G), and OR (two extra OR gates if implemented) results. Show two separate 4:1 MUXes, one per output bit, both fed by Q1,Q0. Use this explicitly chosen mapping: 00 ADD, 01 XOR, 10 AND, 11 OR.
- Keep A=11 and B=01 fixed; switch selectors and highlight the selected channel at both MUXes. The expected two-bit outputs are ADD 00, XOR 10, AND 01, OR 11. Carry C2=1 stays separately labeled “ADD carry” unless gated by ADD selected. Never label it as the carry from an AND/XOR/OR operation.
- Finish with a clean comparison “10 → 7 arithmetic gates” and three identities, then an important warning: “Only for fixed C₀ = 0. Subtraction A + NOT B + 1 typically needs carry-in 1.” Note that additional MUX gates and optional OR logic are not part of seven.

**Narration**

> The multiplexer selects an operation's result. Arithmetic and logic run in parallel. Two selector switches choose which pair of bits passes through.
>
> We removed three gates because the first carry-in is always zero. But two's-complement subtraction may require a carry-in of one in the same adder. So simplify the logic only when the conditions allow it.

## 4. Instructor study notes (not part of five-minute narration)

These notes are important: I want to understand the topic well enough to teach it, not simply read a prepared script.

### A. Truth tables and proof

| X | X XOR 0 | X AND 0 | X OR 0 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 |

XOR answers whether the two inputs differ. AND requires both inputs to be one. OR requires at least one input to be one. This is why XOR with zero and OR with zero preserve X, while AND with zero forces the output to zero.

For every bit i, the standard full-adder implementation is

- P_i = A_i XOR B_i
- G_i = A_i AND B_i
- S_i = P_i XOR C_i
- T_i = P_i AND C_i
- C_(i+1) = G_i OR T_i

Think of the propagate/generate names carefully: when A and B differ, P=1, and an incoming carry travels to the outgoing carry; when A and B are both one, G=1 guarantees an outgoing carry regardless of the incoming carry. When both are zero, neither creates an outgoing carry. The equations implement this behavior.

**Sum derivation**

1. S0 = P0 XOR C0 (definition of sum).
2. S0 = (A0 XOR B0) XOR 0 (substitute P0 and C0=0).
3. S0 = A0 XOR B0 (X XOR 0 = X).

**Carry derivation**

1. C1 = G0 OR (P0 AND C0) (definition of carry).
2. C1 = (A0 AND B0) OR ((A0 XOR B0) AND 0) (substitute definitions).
3. C1 = (A0 AND B0) OR 0 (X AND 0 = 0).
4. C1 = A0 AND B0 (X OR 0 = X).

**The exact half-adder truth table**

| A0 | B0 | S0 | C1 | Two-bit result C1 S0 |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 00 |
| 0 | 1 | 1 | 0 | 01 |
| 1 | 0 | 1 | 0 | 01 |
| 1 | 1 | 0 | 1 | 10 |

A half adder is not half a full adder in gate count. It is an adder with two inputs, and it still produces a sum AND a carry. A full adder has three inputs, including carry-in.

### B. An important distinction about circuit optimization

We can perform this simplification before building the circuit because C0 is a **known constant across every valid use**, not merely zero in one test. A logic gate can be discarded only when its required function is maintained by a simpler circuit. A zero wire in a single moment does not justify deleting a gate. Likewise, a bit-1 full adder sometimes has carry-in zero, but we retain it because C1 can also equal one.

Under the stated counting convention, two full adders use four XOR, four AND, two OR gates (ten). Half adder + full adder uses three XOR, three AND, one OR (seven). Saving 3/10 = 30% applies to these arithmetic gates only, not necessarily to chip packages, transistor count, entire ALU size, power or latency.

For n-bit ordinary addition, one half adder and n−1 full adders give 2 + 5(n−1) = 5n−3 gates. For a 4-bit adder, 17 instead of 20. The fixed-zero assumption is essential; if C0 is selectable or must be one for A + NOT B + 1, keep the full adder or explicitly derive an equivalent design.

### C. Build and verify before adding the multiplexer

1. Set up four definite logic inputs. Build bit 0 and verify all four half-adder rows.
2. Build bit 1's five gates. Connect C1 to the second XOR and second AND. Attach LEDs/probes for S0, S1 and C2.
3. Test all sixteen unsigned operand pairs.

| A / B | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| 00 | 000 | 001 | 010 | 011 |
| 01 | 001 | 010 | 011 | 100 |
| 10 | 010 | 011 | 100 | 101 |
| 11 | 011 | 100 | 101 | 110 |

4. Identify P0=S0, G0=C1, P1 and G1. Only then add the multiplexers. Use two 4-to-1 channels with shared select lines.
5. Validate every operation for every input pair (16 × 4 = 64 cases), including the unsigned ADD carry separately. The gate equations and tables are expected results, not claimed tests of actual simulator designs.
6. Optional compact implementation for later: 74HC283 and 74HC153. A 74HC283 exposes addition results, not its internal AND/XOR signals. If two higher operand bits and carry-in are tied low, the third sum bit is our two-bit carry; the chip's four-bit COUT is not. Verify inventory/pinouts before using dedicated parts.

**Questions to ask the class**

- If A0=B0=1, why does the sum become zero yet the carry become one?
- Which three gates disappear from the bit-0 full adder? Which remain?
- Why can we not make both stages half adders?
- If the output LEDs read 00 but the carry is 1, what is the real unsigned result?
- Why does a multiplexer not perform the arithmetic itself?
- What changes if we need a carry-in of one for two's-complement subtraction?

## 5. Project structure and requested deliverables

Create a new project directory (do not overwrite existing lesson files or previous animation projects). Suggested layout:

    simplifying_adder_video/
      README.md
      narration.md
      instructor_notes.md
      scene_manifest.csv
      manim.cfg
      scenes.py
      components.py
      logic.py
      tests/test_logic.py
      render_all.sh
      renders/preview/
      renders/final/01_why_simplify.mp4
      renders/final/02_full_adder_anatomy.mp4
      renders/final/03_boolean_proof.mp4
      renders/final/04_seven_gate_circuit.mp4
      renders/final/05_everycircuit_placeholder.mp4
      renders/final/06_tinkercad_placeholder.mp4
      renders/final/07_mux_and_recap.mp4
      renders/final/adder_rough_cut.mp4
      replacement_footage/README.md

- Build reusable logic-gate and labeled-wire components. Keep all logical values in one tested Python model, not hand-coded animation values. Support fan-out without implying extra gates.
- Make the 90-second proof scene suitable for standalone export. Optionally provide a separate untimed/expanded proof-only rehearsal version with more reading time; do not extend the five-minute rough cut.
- Export the spoken text into narration.md as a clean teleprompter script with timestamp headings and no production directions. Also preserve instructor_notes.md.
- Include scene manifest columns: filename, absolute start/end time, frames, scene class, editable/replacement slot, cue points, narration. A separate .srt with estimated timings is optional; captions should be editable and explicitly provisional until the narration is recorded.
- Render all clips to the same resolution, frame rate, pixel format and codec. Use FFmpeg to concatenate (no re-encoding if compatible) and FFprobe to verify 300 seconds and 9,000 frames. Supply commands in README. If exact frame counts require trimming/padding, use deliberate still holds, not speed changes of the proof.
- Use dependency and font instructions that match the execution environment. Check Manim, LaTeX and FFmpeg availability before rendering. If full 4K rendering is impossible in the environment, provide working source plus a verified lower-resolution render if feasible, record the limitation, and give exact local 4K render commands. Do not claim a render exists until verified.
- DaVinci Resolve: use a 3840×2160 30 fps timeline; import the seven files in order; record narration on a separate audio track. Replace scene 05 and 06 with own recordings using their exact durations, or overlay real footage over selected portions while retaining the proof and labeled diagrams. A final version may run longer if I choose to expand the real demonstrations.

## 6. Acceptance checklist

- [ ] Master is silent, 5:00, and individual clips have their specified durations.
- [ ] Full adder contains exactly five correct gates; the first stage simplifies to two correct gates.
- [ ] All three Boolean identities are taught visually and the full substitution and elimination steps are shown.
- [ ] The actual seven-gate schematic is connected and correctly labeled; no carry wire is missing.
- [ ] Python tests verify 16 addition combinations, 64 selectable operation combinations, half-adder truth table and 3+1 carry trace.
- [ ] Scene 05 and 06 are usable as stand-ins, with no false claims of simulator validation.
- [ ] MUX selector mapping is documented and consistent; ADD carry is not confused with signed overflow or logic results.
- [ ] No lesson claims that a half-adder first stage is valid for a variable C0.
- [ ] Text and equations fit in frame; inspect representative frames from every scene, especially each transformation and final diagrams. Fix clipping, overlapping text, crossing-wire ambiguity and tiny labels before delivering.
- [ ] Provide complete source, individual rendered clips, master, teleprompter script, instructor notes and render instructions.
- [ ] Report any unrendered clips, unverified simulator support, or deviations from the brief.

