# Install guide: two nodes and one gateway

This is a pilot on meters and structures you are allowed to attach
hardware to. The clamp does not open the meter and does not change the
official read. You are adding a second copy of the number, signed, so you
can see it without the drive. When the tamper flag is set, when the
counter stops advancing, or when the computed flow and the staff gauge
disagree, you still drive out and look.

No site name, coordinate, or ditch name belongs in this repository. Keep
the install sheet at home.

## What you are building

- Node A on a meter that has a dial, a pulse contact, or both.
- Node B on a second meter, or on a weir or flume if the second site has
  no meter.
- One gateway where a network already exists: shop Wi-Fi, or a router
  behind an existing Starlink. Cellular is a later addition, in the
  gateway chapter.

List prices checked 2026-12-07, added in the bill of materials: a camera
node at the low Heltec price is USD 50.48 in listed parts, a level node
with the A02YYUW is USD 47.48, and a gateway radio is USD 18.90. Together
that is USD 116.86 before battery, box, filament, cable, shipping, and
tax. Your two sites may both be pulse meters, which drops the camera and
the ultrasonic. Buy for the sites you have.

## Bench day

Do this on a table before any of it sees weather.

1. Confirm every radio is the 863–928 MHz or 915 MHz article, and that the
   antenna in the bag matches that band. Screw the antenna on before you
   power the board.
2. Put the same frequency, SF7, 125 kHz, and coding rate 4/5 on both nodes
   and the gateway. Write the frequency on the sheet. Leave the public
   Meshtastic frequency (906.875 MHz for default US LongFast) and the
   MeshCore USA/Canada preset alone if those are in use around you.
3. Generate a key on each node. Copy the public key onto the sheet by
   hand or with a camera of the screen. The demo seed in
   `tools/reading_codec.py` (`01` repeated) is a test vector. It must not
   be the key you flash.
4. Enroll those two public keys in the endpoint, under names you invent
   for your own sheet ("pump meter", "weir").
5. Send one signed packet from each node across the room. Confirm the
   endpoint accepts it, then rejects a copy of the same packet (the
   counter did not move). Flip one byte in a saved packet and confirm the
   signature fails. The Python tests are the reference for that behavior.
6. For a pulse meter, find the factor on the meter tag or the maker's
   sheet: pulses per gallon, or gallons per pulse. Write it next to the
   key. The node will sign the raw count.
7. For a 4–20 mA meter, write the scale (what 4 mA means and what 20 mA
   means) next to the key. If you cannot identify a dry contact or you are
   unsure which wire is the loop, stop and use the dial camera, or get
   help from someone who wires these loops. The SEN0262 page does not
   claim isolation. Do not land a 24 V loop on an ESP32 pin to "see what
   happens."
8. For a camera, focus at the standoff you printed, in sunlight and in the
   hood. There is no digit model in this repository yet. The pilot camera
   node signs a sensor-fault packet and keeps a picture on the card, so
   the radio path and the tamper switch get tested. You still read the
   dial yourself. That is an honest pilot, not a finished OCR product.
9. For a weir or flume, identify the device (throat width, or crest
   length) and the head-measuring station from the Water Measurement
   Manual. Survey the sensor height above zero. Write both numbers down.

Measure sleep current of the finished node if you can. The power chapter
explains why a published chip current will not match a board with an OLED
and a regulator. **Your measured current replaces the worksheet.**

## Field day

1. Mount the gateway first. Confirm it can reach your endpoint from that
   spot, with the antenna you will leave up.
2. At node A, clip the hood or land the pulse leads. A dry contact goes
   between a GPIO and ground, with the chip's pull-up enabled. Confirm on
   the meter sheet that the output is a dry contact before you connect it.
   Debounce in software. The pseudocode does not include a debounce
   interval, because the right interval depends on the meter.
   **Unverified until you watch the count against the dial.**
3. Enroll, then send a packet while you are standing there. Read the dial
   or the staff gauge and write that number next to the counter on the
   sheet. That pair is your zero.
4. Close the lid. Confirm a later packet has the tamper flag clear. Open
   the lid, close it, and confirm the next packet has the flag set. Clear
   the flag only with the local button, then confirm the following packet
   is clear again. If that sequence fails, fix it before you leave. A
   tamper flag that does not work is worse than none, because you will
   trust it.
5. Repeat at node B.
6. From the gateway site, confirm both packets arrived and both signatures
   checked. If one did not, walk the node toward the gateway until it
   does, and decide whether the gateway moves or a relay is actually
   needed. Do not raise transmit power past the board's published maximum
   (21 ± 1 dBm on the Heltec V3 page) to force the link.

## The first week

Look at the endpoint once a day.

- Counters should move forward by about 96 steps a day if the interval is
  15 minutes. A missed packet is a jump of more than one. A stuck counter
  means the node is down or the packets are not new.
- A pulse total should track the dial. Subtract your zero. Apply the
  factor. If the gallon number and the dial diverge, believe the dial and
  fix the factor or the debounce. The signed pulse count is still the
  useful record.
- A head in millimeters should track the staff gauge. Recompute CFS with
  the flow chapter. If they diverge, believe the gauge until the zero
  survey is checked.
- Battery millivolts should stay in the range for the chemistry you
  installed. A LiFePO4 cell and a Li-ion cell do not share a "full"
  voltage. The power chapter has the warning about the Heltec charger.
- A set tamper flag means you go look. It does not mean you accuse anyone.
  Wind, a curious person, or a loose screw all open lids. The flag's job
  is to tell you the box was opened so you can compare the dial to the
  last signed total.

Keep a week of manual reads beside the radio reads. If they match within
the meter's own precision, the pilot did what it was for: you can stretch
the time between walks, and you still have the dial when something looks
wrong.

## Leave the site like this

- Antenna on, chemistry labeled, charge voltage labeled, public key
  written down, meter factor or rating written down, zero reading written
  down, frequency written down.
- Cable exits downward. The panel is not shaded at noon in the month you
  care about. The official register can still be read without tools.
- No account number, map pin, or photo of a house in the endpoint's public
  page.

When both nodes have tracked the manual reads for a week, the pilot is
done. The roadmap says what "done" does not include: a digit model, a
hopping radio design, and a relay you have actually measured.
