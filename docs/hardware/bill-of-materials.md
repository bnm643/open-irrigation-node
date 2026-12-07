# Bill of materials

Prices below are the unit list prices shown on the vendor page on
**2026-12-07**. They exclude shipping, tax, and any tariff a cart adds
later. Several pages also said the item was sold out that day. A sold-out
flag is about that date, not a prediction. Stock and price will move.
Where this pass did not open a page and read a price, the cell says
**price not checked**.

No field range, sleep current, or assembled cost was measured for this
project. Vendor electrical specs are quoted only where the page stated
them. Anything else is marked unverified.

Buy the **915 MHz / 863–928 MHz** version of every radio. An 868 MHz or
433 MHz board, and an antenna cut for those bands, is the wrong part for
the US 902–928 MHz band.

## Pilot, one of each role

A camera node is two boards: a camera board and a LoRa board, wired
together at the site (UART at 3.3 V). One board in this list does not do
both the dial photo and the 915 MHz radio.

| Role | Part | List price on 2026-12-07 | Page |
| --- | --- | --- | --- |
| Camera | Seeed Studio XIAO ESP32S3 Sense, SKU 113991115 | USD 18.90 | <https://www.seeedstudio.com/XIAO-ESP32S3-Sense-p-5639.html> |
| LoRa node or gateway radio | Heltec WiFi LoRa 32 (V3), ESP32-S3 + SX1262, 863–928 MHz version | USD 18.90–20.90, depending on the plastic-shell option | <https://heltec.org/project/wifi-lora-32-v3> |
| Level, low cost | DFRobot SEN0311, A02YYUW waterproof ultrasonic | USD 15.90 | <https://www.dfrobot.com/product-1935.html> |
| Level, tighter spec | MaxBotix MB7389 HRXL-MaxSonar-WRMT | USD 109.95, page showed sold out | <https://maxbotix.com/products/mb7389> |
| 4–20 mA interface | DFRobot SEN0262 Gravity current-to-voltage | USD 4.90 at qty 1 | <https://www.digikey.com/en/products/detail/dfrobot/SEN0262/9559248> |
| Lid switch | Aratas (formerly Omron) SS-5GL, SPDT lever | USD 2.09 at qty 1 | <https://www.digikey.com/en/products/detail/aratas-formerly-omron-components/SS-5GL/272367> |
| Panel | Waveshare Solar Panel (6V 5W) | USD 10.59 at qty 1 | <https://www.waveshare.com/solar-panel-6v-5w.htm> |
| Cellular, WisBlock | RAKwireless RAK5860, Quectel BG77, LTE-M and NB-IoT | USD 30.00 | <https://store.rakwireless.com/products/rak5860-lte-nb-iot-extension-board> |
| Cellular, UART hat | Waveshare SIM7080G Cat-M / NB-IoT / GNSS HAT | USD 31.99 at qty 1 | <https://www.waveshare.com/sim7080g-cat-m-nb-iot-hat.htm> |

### Adding a camera node, a level node, and a gateway that uses internet already on site

Using the low end of the Heltec range:

- Camera node: 18.90 + 18.90 + 10.59 + 2.09 = **USD 50.48**
- Level node with the A02YYUW: 18.90 + 15.90 + 10.59 + 2.09 = **USD 47.48**
- Gateway radio only: **USD 18.90**
- **USD 116.86** list, before battery, enclosure, filament, cable, shipping, and tax

Swap the MaxBotix in for the A02YYUW and the level node list price becomes
18.90 + 109.95 + 10.59 + 2.09 = **USD 141.53**. A cellular modem is extra
and is not in the 116.86 figure. The RAK5860 also needs a WisBlock base;
that base price was **not checked**.

## Camera boards

**Seeed Studio XIAO ESP32S3 Sense (113991115), USD 18.90.** The page lists
an ESP32-S3R8, 8 MB flash, 8 MB PSRAM, a microphone, and a plug-in camera.
On the day checked, the page said units may ship with an OV5640 or an
OV3660 during a sensor change, and that the OV5640 has no autofocus.
Board size on the page: 21 × 17.8 mm, or 21 × 17.8 × 15 mm with the
expansion board. Published power on that page, supply 3.8 V unless noted:

- Deep sleep with the expansion board: 3 mA typical. The non-Sense XIAO
  on the same table is 14 µA. Use the 3 mA figure for a camera build.
- Webcam average about 140 mA at 5 V, peak about 347 mA while capturing.
  Battery figures on the same row: about 155 mA average and 366 mA peak
  at 3.8 V.

Those are the vendor's application numbers, not a measurement of digit
recognition. An OCR pass may draw a different current for a different
time. That duration is **unverified**.

**AI-Thinker ESP32-CAM.** This is the board
[AI-on-the-edge-device](https://github.com/jomjol/AI-on-the-edge-device)
has used for dial reading. DigiKey's listing for Seeed 113990580, described
as an AI-Thinker ESP32-CAM, was marked obsolete with no price on
2026-12-07. A marketplace listing of the same module was also obsolete and
showed zero stock. An active relative, the **Olimex ESP32-CAM-8MB**
(ESP32 + OV2640, USB on board), was listed at **USD 15.45** with zero stock
and an unknown restock date:
<https://www.digikey.com/en/products/detail/olimex-ltd/ESP32-CAM-8MB/29733998>.
A USD in-stock price for a current AI-Thinker module was **not checked**
because the catalog rows above had no sellable price. One EU shop,
Tinytronics, listed an ESP32-CAM at EUR 14.50 and gave the outline as
40 × 27 × 12 mm including headers and without the camera:
<https://www.tinytronics.nl/en/development-boards/microcontroller-boards/with-wi-fi/esp32-cam-wifi-and-bluetooth-board-with-ov2640-camera>.
That EUR figure is not a USD price. Board sleep current for an ESP32-CAM
was **not** on the pages checked. Many carrier boards use a regulator
whose idle current swamps the chip; measure the board you buy. **Unverified
until you measure it.**

The clamp starter's camera pocket defaults are a clearance box (42 × 29 mm),
not either outline above. See the [clamp design](clamp-design.md).

## LoRa boards

**Heltec WiFi LoRa 32 (V3), USD 18.90–20.90.** Page title also calls it
Heltec V3. ESP32-S3FN8, SX1262, 0.96 inch OLED, USB-C, CP2102, SH1.25-2
battery socket. The page's frequency line is "433 ~ 510 MHz, 863 ~ 928 MHz",
so confirm you are ordering the 863–928 MHz article. Published radio
figures on that page: maximum TX power **21 ± 1 dBm**, receiving
sensitivity **−134 dBm at SF12, 125 kHz**. Dimensions 50.2 × 25.5 × 10.2 mm.
The packing list includes one LoRa antenna. The battery line says "3.7 V
lithium". That is the wording for a Li-ion / LiPo pack. The page does not
state a 3.65 V LiFePO4 charge voltage. **Do not put a LiFePO4 cell on that
onboard charger unless a schematic you trust shows a LiFePO4 charge
profile.** Board sleep current was not published on the page. **Unverified.**

The chip itself, Semtech SX1262, is specified higher than this board's
21 ± 1 dBm line. Use the board's published maximum for a Heltec. Chip
numbers are in [Power](../power.md) and are not a reason to raise the
board past its own listing.

**LilyGO T3 S3, USD 23.65, page showed sold out.**
<https://lilygo.cc/products/t3s3-v1-0>
The same family is sold with SX1262, SX1276, and SX1280 options. Order
**SX1262 and 915 MHz**. An SX1280 option is 2.4 GHz. The product page's
caution text is about that 2.4 GHz power amplifier; it does not apply to
an SX1262 915 MHz board, and it is a reminder to read the variant name
before paying.

**LilyGO T-Beam Supreme, US-warehouse listing, sale USD 33.30 (regular
USD 41.62), page showed sold out.**
<https://lilygo.cc/products/t-beam-supreme-meshtastic-us0>
The specification table visible on that check listed ESP32-S3FN8, 8 MB
flash, 8 MB PSRAM, Wi-Fi, Bluetooth 5 LE, and a QMI8658 IMU. The extracted
table did not print the LoRa part number or the frequency. Confirm SX1262
and 915 MHz in the variant selector. **The radio identity of that exact
listing is unverified from the table text alone.**

**RAKwireless RAK4631, USD 17.99–23.99 for the core module.**
<https://store.rakwireless.com/products/rak4631-lpwan-node>
This core is a Nordic nRF52840 plus SX1262. It is the low-power WisBlock
core people use for solar nodes. It is **not an ESP32**. The page says the
high-band variant covers 779–923 MHz, which includes US 915 MHz, and the
region table on that same page labels the US915 row "RAK4630(H)". The
title and the table did not use the same number. Select the high band and
read the current name on the page. The page's own range claim is "a total
link budget up to 170 dB". That is the vendor's link-budget claim, not a
distance, and this project has not measured one. A core needs a WisBlock
base (RAK19007 is the usual large base). **Base price was not checked**
(the URL tried for RAK19007 returned 404 on 2026-12-07).

Connect the antenna before powering any of these transmitters. The pages
above include an antenna in the box for the Heltec and the RAK4631 core.
A 2.4 GHz antenna from a Wi-Fi board is not a 915 MHz antenna.

## Level sensors

**A02YYUW / DFRobot SEN0311, USD 15.90.** The page states: 3.3–5 V, average
current at or below 8 mA, blind zone 3 cm, range 3–450 cm, UART 9600 baud,
response 100 ms, −15 °C to 60 °C, IP67, accuracy ±1 cm, reference angle
60°. Resolution on the page is 1 mm, and the page says resolution is not
the same thing as the ±1 cm accuracy. IP67 on that page is not a rating
to submerge the sensor as an underwater ranger. Leave at least 3 cm
between the sensor and the highest water. Temperature compensation is
**not** listed. For a weir, a ±1 cm head error is large; the flow chapter
computes one example. This is the budget sensor. Check it against a staff
gauge.

**MaxBotix MB7389, USD 109.95, sold out on the day checked.** The page
states: 1 mm resolution, range information from 300 mm to 5000 mm, objects
closer than 30 cm typically report as 30 cm, 2.7–5.5 V, average current
2.9 mA, −40 °C to +65 °C, IP67, 3/4-inch NPS thread, analog, pulse-width,
and TTL serial outputs, internal temperature compensation. Read rate is
printed both as 6.66 Hz and 6.7 Hz on that page. Mount it at the gauging
station the flume or weir manual specifies, not over the crest. Part
numbers on the page run MB7389-10X through housing variants; confirm the
housing you want. The F-option is described as extra chemical resistance
(IP68). No price for the F-option was checked.

A hobbyist radar advertised for water level was **not** confirmed against
a datasheet and a USD price in this pass. Radar is the instrument to look
at when foam, wind, or a wide temperature swing makes ultrasonic readings
wander. Until a part number is checked, this bill of materials does not
recommend one. **Unverified category.**

## 4–20 mA

**SEN0262, USD 4.90.** DigiKey's page on the check date did not repeat the
electrical ratings. The manufacturer product page
<https://www.dfrobot.com.cn/goods-1793.html> describes a 0–25 mA input,
0–3 V output, 120 Ω terminal resistor, 3.3–5.5 V supply, and accuracy
±0.5% of full scale at 16-bit ( ±2% at 10-bit). 25 mA × 120 Ω = 3.0 V,
which matches that output span. The page does **not** claim galvanic
isolation. An ESP32 ADC is a coarse converter for this job. Sign the
measured microamperes. Treat gallons computed from them as a display.
If the loop is powered by the meter and you are unsure which conductor is
which, use a dry-contact pulse output instead of guessing.

## Power parts

**Waveshare 6 V 5 W panel, USD 10.59.** The page states 5.0 W ± 5%,
operating 6.0 V ± 5%, operating current 833 mA ± 5% max, open-circuit
7.2 V ± 5%, short-circuit 916 mA ± 5%, tested at 1000 W/m², 25 °C, AM1.5.
Cable is a DC plug, 3.5 mm OD / 1.35 mm ID. Those are standard-test
numbers. A panel on a ditch bank does not sit at 1000 W/m² all day. See
[Power](../power.md).

**Cell and charger.** A LiFePO4 cell is listed in the power chapter
because of its chemistry, and **no cell price was checked**. Heltec's
onboard charger is described as 3.7 V lithium. Use a protected Li-ion pack
with that socket, or a separate charger set for LiFePO4, not both on the
same cell. A TP5000-style module is the usual hobby charger with a 3.6 V
LiFePO4 setting and a 4.2 V Li-ion setting. **Its price was not checked.**
Confirm the jumper with a meter before connecting a cell. A 4.2 V charge
on a LiFePO4 cell is the wrong profile.

## Cellular uplink

**RAK5860, USD 30.00.** Quectel BG77, LTE Cat M1 and Cat NB2, GNSS, nano-SIM
or eSIM, UART to a WisBlock core, LTE and GPS antennas included. It does
not plug into a Heltec. Pair it with a RAK4631 and a base.

**Waveshare SIM7080G HAT, USD 31.99.** SIMCom SIM7080G. The page lists
Cat-M and NB-IoT bands including B2, B4, B5, B12, B13, B25, B26, and B66
on the Cat-M line, which are bands used by US carriers, and states that
carrier coverage still has to exist at the site. **Coverage at any
particular ditch was not checked.** The page says 1.8 V SIM only. Published
currents: HAT idle 39 mA at 5 V; module alone, at VBAT 3.8 V, idle 10 mA,
sleep 1.2 mA, PSM 3.2 µA. PSM is the bare module, not the whole HAT left
powered. UART breakout is described as usable with Arduino-class hosts,
and the logic level jumper includes 3.3 V. A Heltec-plus-HAT pairing was
**not tested**. Unverified combination.

LTE-M and NB-IoT need a plan that actually includes those services. A
generic phone SIM may attach to LTE Cat-1 and refuse these modems. Ask
the carrier which bands and which categories the plan includes before
buying the modem.

## Enclosure, filament, antenna

An outdoor box with a gasket, and filament, had **no price checked**.
The clamp chapter says what the plastic has to survive. Use the antenna
that came with the 915 MHz board.

## Prior art for the dial

[AI-on-the-edge-device](https://github.com/jomjol/AI-on-the-edge-device)
reads analog utility dials on an ESP32-CAM with on-device models, and
documents ROI setup, alignment, and a digit network plus a pointer
network. Its documentation home is
<https://jomjol.github.io/AI-on-the-edge-device-docs/>.
The license file in that repository, dated 2025-01-05, is a custom
license: private non-commercial use is allowed there, and commercial use
needs a separate agreement. That is not Apache-2.0 and not CC-BY-4.0.
This bill of materials does not vendor that firmware, those models, or
that web installer. Read their license before you flash their binary on
your own meter.
