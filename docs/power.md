# Power

A sensor node sleeps. A relay or a gateway that must listen, and any
cellular modem left attached, do not. Size those three cases separately.
Every watt-hour below is arithmetic from a cited current or from a labeled
assumption. Board-level sleep for several of the radios was not published
on the pages checked and is marked unverified. Measure your board with a
meter in series before you trust a winter budget.

## Chemistry

Two packs are common in this size of project. They are not interchangeable.

- **Li-ion / LiPo, nominal about 3.6–3.7 V, charge about 4.2 V.** The
  Heltec V3 page says "3.7 V lithium" for its onboard battery socket and
  charge circuit. Use a protected pack of that type with that socket.
- **LiFePO4, nominal 3.2 V, charge about 3.65 V per cell.** Better heat
  tolerance is why people choose it in a closed outdoor box. The Heltec
  page does not state a 3.65 V float. **Treat that onboard charger as
  unverified for LiFePO4, and do not use it on a LiFePO4 cell.**

A charger module sold as TP5000 often has a jumper for 4.2 V or 3.6 V.
**Price not checked.** Set it with a voltmeter before a cell is connected.
A 4.2 V profile on a LiFePO4 cell is the wrong charge. A LiFePO4 profile
on a Li-ion cell will not fill it and is still the wrong profile. One
charger setting, one chemistry, written on the box.

No cell price was checked. Read watt-hours off the cell you buy: nominal
volts times amp-hours. Use half of that as a planning reserve so the node
is not living at empty. That half is a planning habit, not a measured
cycle-life result.

## Cited currents

| Source | Figure | What it is |
| --- | --- | --- |
| Seeed XIAO ESP32S3 Sense product page | Deep sleep 3 mA typical at 3.8 V with the expansion board | Vendor typical, camera board |
| Same page | Webcam average ~140 mA at 5 V, capture peak ~347 mA at 5 V | Vendor webcam test, not an OCR cycle |
| Semtech SX1262 datasheet Rev 1.1 | +22 dBm TX, 868/915 MHz row, 118 mA typical | Chip, not the Heltec board |
| Same datasheet | LoRa 125 kHz RX, LDO mode, 8.8 mA typical | Chip |
| Same datasheet | Active receive "4.2 mA" in the opening description | Chip, DC-DC, conditions in the datasheet |
| Same datasheet | Sleep, all blocks off, 160 nA typical | Chip. A board will not meet this |
| Heltec V3 page | TX maximum 21 ± 1 dBm | Board. Do not plan on the chip's +22 dBm |
| Waveshare SIM7080G HAT page | HAT idle 39 mA at 5 V; module PSM 3.2 µA | PSM is the module alone |
| Starlink Mini specification sheet | Average 25–40 W | Whole terminal, not a node |

ESP32-S3 chip deep sleep, from Espressif's ESP32-S3 datasheet v2.2, is
7 µA typical with RTC memory on and RTC peripherals off, and 8 µA with RTC
peripherals on. The Seeed page's 3 mA figure for the Sense expansion board
is the one to use for a camera node. The chip figure describes the die.

## Worksheet for a camera node

Assumptions, all labeled:

- Interval: one wake every 15 minutes, 96 wakes per day. This is the pilot
  rhythm, not a measured duty cycle.
- Awake time: **10 seconds, assumed, unverified.** No OCR cycle time was
  measured. If the real wake is 60 seconds, multiply the active energy by
  six.
- During that wake, use the Seeed webcam average of 140 mA at 5 V as a
  stand-in for "camera electronics on." An OCR model may differ.
  **Unverified substitution.**
- One LoRa packet at the pilot setting, 189.7 ms, chip TX current 118 mA
  at 3.3 V. The Heltec board may not be the thing drawing 118 mA; this
  uses the chip table because the board current was not published.
- Sleep: 3 mA at 3.8 V for the rest of the day, from the Seeed Sense
  figure, as if the camera board is what remains powered. A LoRa board
  left partially awake is extra and **unverified**.

Arithmetic:

- Active camera energy per wake: 5 V × 0.140 A × 10 s = 7.0 J = 1.94 mWh.
  Per day: 1.94 mWh × 96 = **0.19 Wh**.
- Radio energy per packet: 3.3 V × 0.118 A × 0.1897 s = 0.074 J = 0.021 mWh.
  Per day: **0.002 Wh**. The radio is a rounding error next to the camera
  under these assumptions.
- Sleep: 3.8 V × 0.003 A × 24 h = **0.274 Wh/day**.

Daily load under these assumptions: about **0.46 Wh/day**, and the sleep
current of the camera board is most of it. If the LoRa board cannot be
shut down and its sleep current is tens of milliamps, this total is wrong
and the node needs a redesign or a bigger panel. Measure it.

## Listening is a different budget

A relay that keeps an SX1262 in LoRa receive, LDO mode, at 8.8 mA and
3.3 V, draws 3.3 × 0.0088 × 24 = **0.70 Wh/day** for the chip alone, before
the microcontroller. The datasheet's 4.2 mA DC-DC receive figure is
3.3 × 0.0042 × 24 = **0.33 Wh/day**, again for the chip. An ESP32 left in
modem-sleep is tens of milliamps on the Seeed non-camera table (27 mA
modem-sleep for the plain XIAO). A relay that leaves an ESP32 awake will
dominate. Either use a core that can sleep the MCU while the radio
listens on a schedule, or give the relay a much larger panel and say so.
**A working relay power design is unverified here.** The pilot avoids the
question by not using a relay.

The cellular idle figure in the gateway chapter, 4.7 Wh/day for a HAT left
idle, is already ten times the camera-node illustration. Power the modem
down between posts.

## Solar arithmetic, without a fake sun map

The National Solar Radiation Database, published by the National
Laboratory of the Rockies, is the place to read sunlight for a site:
<https://nsrdb.nlr.gov/>.
PVWatts, from the same laboratory, estimates a tilted panel:
<https://pvwatts.nlr.gov/>.
This repository does not state an average for "the arid West." Western
sites differ from each other, and winter differs from June. Look up the
site. Use the daily global horizontal irradiance in kWh/m²/day.
Numerically, that quantity is the peak-sun-hours on a horizontal surface.
A tilted panel is a different number. Use PVWatts if you need the tilt.

Worksheet, with a **placeholder** sun value so the arithmetic is visible.
Replace 4.0 with the NSRDB number for the site. The 4.0 is not a
measurement and not a regional claim.

- Load `L = 0.46 Wh/day` from the camera illustration above.
- Placeholder `H = 4.0 kWh/m²/day`.
- Derate `0.6`, assumed, for a small panel that is dusty, not perfectly
  aimed, warm, and feeding a charger. **Unverified derate.**
- Required STC panel watts ≈ `L / (H × derate) = 0.46 / (4.0 × 0.6) = 0.19 W`.

The Waveshare 5 W panel is many times 0.19 W at its standard-test rating
(5.0 W ± 5% at 1000 W/m², 25 °C, AM1.5). That margin is how you buy room
for a wrong sleep-current guess, a week of storms, and a dirty face. It
is not proof the node will run. If your measured sleep current is 30 mA
at 3.8 V, sleep alone is 3.8 × 0.030 × 24 = 2.7 Wh/day, and the same
worksheet at H = 4.0 and derate 0.6 asks for about 1.1 W STC, still inside
a 5 W panel on paper, with less margin. If H in December is 2.0 at your
site, redo the division with that month's value from the database.

Battery for three dark days at 0.46 Wh/day is about 1.4 Wh of usable
energy. Half of a small 18650-class cell is in that neighborhood for many
cells, and "many cells" is not a spec. Read the label, divide by two for
planning, and compare to three days of the load you measured.

## Practical habits

- Put the panel where a ditch bank or a cottonwood will not shade it at
  noon in December. Shade beats a better battery.
- Fuse or otherwise protect the panel lead. The 5 W panel's short-circuit
  current is under 1 A at the standard test (916 mA ± 5% on the Waveshare
  page). A small fuse still saves a wire if something shorts.
- Disconnect the charger before you work on the cell.
- Write the chemistry and the charge voltage on the enclosure.
- Measure sleep current once, on the finished box, with the OLED off if
  the firmware can turn it off. An OLED left lit will erase the worksheet
  above. The Heltec page does not give OLED current. **Unverified.**
