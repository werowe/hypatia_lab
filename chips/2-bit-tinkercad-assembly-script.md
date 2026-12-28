# Build a two-bit ALU on two breadboards

Hypatia Academy • Silent picture guide • 7:58 at 30 fps. Read the paragraphs. Use the timestamps to rehearse, and leave the indicated pauses silent. Time cues are video elapsed time.

## 00:00–00:24 · Read the breadboards

**00:00** These are two standard sixty-three-column solderless breadboards. Board A will calculate the results. Board B will select one of them.

**00:06** On either board, the five holes from A through E in one column share a metal strip. The five holes from F through J share another.

**00:13** The center trench separates the strips. That is why a chip can straddle the trench without shorting the two rows of pins.

**00:18** Look at the positive and ground rails. On this model, each rail has a break at the middle. [Pause.]

## 00:24–01:06 · Seat the nine packages

**00:24** Find the notch and the pin-one dot. With the notch on the left, pin one is on the lower left, in row F. Pin fourteen is on the upper left, in row E. The pins run along F from one to seven and back along E from eight to fourteen.

**00:32** Put U one in columns five to eleven for the XOR gates, U two at twenty-three to twenty-nine for AND, and U three at forty-one to forty-seven for OR. [Pause while the three packages seat.]

**00:42** On board B, U four inverts the selectors and U five decodes them. U six and U seven choose the two data bits. U eight and U nine each combine four terms through an OR tree. [Pause for the remaining placements.]

**01:01** Check that every chip straddles the trench with its notch on the left.

## 01:06–02:54 · Power rails and package power

**01:06** Keep the supply disconnected throughout construction. Join the two halves of each split rail, then join the upper and lower rails of the same polarity. Follow the red positive wire and the black ground wire. [Allow approximately 16 seconds to read the bridge placements.]

**01:27** Wire the five-volt supply to board A. Carry five volts and ground separately to board B. The two boards need a common ground.

**01:34** For each chip, pin fourteen receives five volts and pin seven goes to ground. The small capacitor goes between these two pins. It is one hundred nanofarads. Place it close to the package. [Allow the first package connections to play.]

**01:53** The repeated steps are the same on every chip. A socket beside a pin reaches that pin only if it is in the same five-hole strip. The screen gives the socket coordinate for every jumper. [Pause over the next packages.]

**02:16** Ground the unused CMOS input pins listed in the plan. Unused outputs are left open. On the inverter chip, pins five, nine, eleven, and thirteen are unused inputs. [Pause over the last packages.]

**02:44** Before moving on, count nine local capacitors. Confirm that there is no jumper between the positive and ground rails.

## 02:54–03:33 · Half adder

**02:54** Each switch common drives the named signal. One throw goes to five volts, and the other to ground, so either position defines a logic level.

**03:02** Connect A zero to pin one of U one and U two. Connect B zero to pin two of the same packages. The XOR result leaves U one pin three as s zero. The AND result leaves U two pin three as C one. [Pause over the last pair of wires.]

**03:18** Read the four possible input pairs. One high input makes the sum high. Both inputs high produce sum zero and carry one. This is a logic-model check with the supply still disconnected. [Pause through the remaining rows.]

## 03:33–04:26 · Full adder

**03:33** Install A one and B one the same way. Their XOR from U one is P one. Their AND from U two is G one.

**03:47** P one reaches the next XOR and AND. C one reaches both of those gates as well. Follow each branch to pin ten of its destination. The XOR creates s one. The AND creates T one, the carried-through term.

**04:01** Feed G one and T one to U three pins one and two. U three pin three is the outgoing carry, c two. [Pause to read the pin labels.]

**04:10** Check three plus one. The bit-zero sum is zero, with a carry into bit one. P one and C one are both one, so s one is zero and T one is one. The complete result reads one zero zero, which is four. [Pause.]

## 04:26–04:48 · Add the bitwise OR operation

**04:26** Use two more OR gates in U three. A zero and B zero drive pins four and five, giving R zero at pin six. A one and B one drive pins nine and ten, giving R one at pin eight.

**04:40** All four operations now have results. XOR and AND reuse signals already computed by the adder. [Pause on the results chart.]

## 04:48–05:40 · Decode the selector switches

**04:48** Put Q one and Q zero on board B. U four inverts them. Read q one n as not Q one, and q zero n as not Q zero. The original and inverted levels give U five four combinations to compare.

**05:01** The AND gates produce D zero for zero zero, D one for zero one, D two for one zero, and D three for one one. These are selection signals shared by both output channels. [Pause for the last decoder wires.]

**05:22** Watch the table as the selection changes. Exactly one D output is high at each stable setting. [Pause on each row.]

## 05:40–06:11 · Connect calculation to selection

**05:40** Run the eight signal jumpers from board A to board B. The screen identifies both chips and both sockets. The bundle carries s zero, C one, R zero, s one, P one, G one, R one, and c two. [Give students time to read each connection.]

**06:03** On board B only, jumper i twenty-four to i twenty-seven. That sends the same s zero signal to two different low-bit paths. The c two wire stays separate.

## 06:11–07:14 · Build both multiplexers

**06:11** U six is the low-bit channel. U seven is the high-bit channel. The data inputs are already in place. Add D zero through D three to both chips, one selector input for each AND gate.

**06:27** Each AND gate passes its data bit when its decoder input is high. The other three terms are zero.

**06:34** On each OR chip, combine terms zero and one in one gate and terms two and three in another. Feed those pair outputs to the third OR gate. [Pause to show both OR trees.]

**06:58** Y zero comes from U eight pin eight. Y one comes from U nine pin eight. The two channels share the decoder and keep their data paths separate. [Pause on the chart.]

## 07:14–07:58 · Indicators and functional check

**07:14** Put a one-kilohm resistor in series with each LED. The signal reaches the anode through its resistor. The cathode returns to ground. Y zero and Y one show the selected result. C two remains a separate addition carry. [Pause for the final hookups.]

**07:36** After checking your wiring, apply five volts. The animation shows the expected logic values. Set A to one one and B to zero one.

**07:38** At zero zero, ADD gives zero zero, with carry one. [Pause.]

**07:42** At zero one, XOR gives one zero. [Pause.]

**07:46** At one zero, AND gives zero one. [Pause.]

**07:51** At one one, OR gives one one. The carry stays one throughout. Teal shows the selected route. Yellow means the LED is high.

**07:55** Two boards, nine chips, and twenty-nine active gates. [Hold the completed assembly.]
