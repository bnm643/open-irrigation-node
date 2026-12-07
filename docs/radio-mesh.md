# Radio and mesh

Sensor readings in this project are small and infrequent: one 112-byte
packet every 15 minutes is the pilot rhythm. The radio choice follows from
that, and from the US 902–928 MHz rules. This chapter is a reading guide.
It is not an FCC authorization and it is not legal advice.

## Recommendation

Use a **private single-channel LoRa link**.

- One frequency in 902–928 MHz, written on the install sheet. The sample
  tools do not pick a frequency for you. Avoid the local Meshtastic slot
  and the local MeshCore preset if those networks are in use nearby, so
  the meter traffic is not sitting on a busy chat channel.
- Spreading factor 7, bandwidth 125 kHz, coding rate 4/5, explicit header,
  PHY CRC on, 8-symbol preamble.
- Sensor nodes transmit and sleep. They do not route.
- A relay exists only where a node cannot hear the gateway, and that box
  is powered to listen.
- The gateway is another node with a network connection, on the same
  radio settings, not a chat app.

That is the recommendation because the payload is 112 bytes, the interval
is many minutes, and a listening mesh node spends its battery on other
people's packets. Calculated on-air time for this packet at SF7 / 125 kHz
is **189.7 ms** (below). A slower preset makes the same packet occupy the
channel for seconds.

Meshtastic, MeshCore, and LoRaWAN can carry a reading. They are the wrong
first build for this pilot, for the reasons in the comparison. They are
reasonable later, or on a site that already runs them, if you keep meter
traffic on a private channel and you accept the power cost.

## Comparison

| | Private LoRa, this pilot | Meshtastic | MeshCore | LoRaWAN US915 |
| --- | --- | --- | --- | --- |
| Job it was built for | A signed sensor packet | Text and position between people | Text, with fixed repeaters | Sensor uplinks to an application |
| Who stays awake | Gateway, and a relay if you added one | Every node that relays | Repeaters | Gateways |
| Sensor sleep | Wake, send, sleep | Harder if the node must relay | Clients can stay quiet | Class A devices sleep between uplinks |
| What you must run | One gateway and your HTTP or MQTT endpoint | A private channel and, for a map, your own MQTT | Repeaters where the valley needs them | A concentrator gateway and a network server |
| Fits a Heltec or LilyGO as the only gateway | Yes, if every node uses the same channel | Yes | Yes, for a repeater or companion | No. A single-channel board misses the other channels |

Sources for the column that is not this project:

- Meshtastic documents a messaging mesh, a telemetry module, and MQTT
  uplink. Radio settings and the US band notes:
  <https://meshtastic.org/docs/overview/radio-settings/>.
  Modem presets:
  <https://meshtastic.org/docs/configuration/radio/lora/>.
  MQTT:
  <https://meshtastic.org/docs/configuration/module/mqtt/>
  and
  <https://meshtastic.org/docs/software/integrations/mqtt/>.
- MeshCore's FAQ describes companion radios, repeaters that forward toward
  a destination rather than repeating every packet, and room servers. The
  firmware repository is MIT-licensed:
  <https://github.com/meshcore-dev/MeshCore>
  and the FAQ is
  <https://github.com/meshcore-dev/MeshCore/blob/main/docs/faq.md>.
- LoRaWAN US915 channel plan, as summarized by The Things Network from the
  regional parameters:
  <https://www.thethingsnetwork.org/docs/lorawan/regional-parameters/us915/>.
  The LoRa Alliance regional-parameters specification is the standard. The
  TTN page is a secondary summary checked for the numbers below.

### Meshtastic, if you already run it

LongFast, the usual default, is SF11, 250 kHz, coding rate 4/5, and
Meshtastic's table lists a theoretical rate of 1.07 kbit/s and a link
budget of 153 dB assuming 22 dBm and a 0 dBi antenna. That link budget is
their calculation, not a distance. In the US region, with the default
channel name, LongFast listens on frequency slot 20 at **906.875 MHz**.
A node whose region is first set from the device screen may land on
Long Turbo instead, and those two presets do not hear each other.

The public MQTT server and the public LongFast channel are a poor place
for a stream of meter packets. Meshtastic's MQTT page says the default
public channel can overload a device and recommends a different channel or
your own broker. Do that if you pilot on Meshtastic: a private channel, a
private frequency slot, and your own broker. Meter packets on the public
channel crowd out people's messages.

A 112-byte packet at LongFast settings (SF11, 250 kHz, CR 4/5) calculates
to **1026.0 ms** on air. That is a long share of a chat channel.

### MeshCore, if you can site repeaters

The FAQ, discussing presets as of October 2025, gives the USA/Canada
recommended preset as **910.525 MHz, SF7, BW 62.5 kHz, CR 5**, and says
presets can change. Confirm the numbers in the app you flash. Clients do
not relay; repeaters do. That power split is closer to this project than
Meshtastic's default "everyone relays." The firmware is still aimed at
text. There is no signed irrigation payload in that project. You would be
wrapping this packet inside a text or a custom sensor frame. **That
wrapping is undesigned here. Unverified.**

A 62.5 kHz channel is a single fixed frequency in the descriptions above.
It is not a 50-channel hopping plan. See the rules section before raising
power.

### LoRaWAN, when the node count grows

US915, per the TTN summary: 64 uplink channels of 125 kHz from 902.3 to
914.9 MHz in 200 kHz steps (channels 0–63), 8 uplink channels of 500 kHz
from 903.0 to 914.2 MHz (channels 64–71), and 8 downlink channels of
500 kHz from 923.3 to 927.5 MHz. End devices change channel every
transmission. The page states a 400 ms dwell-time limit on channels 0–63
and no dwell-time limit on channels 64–71, and no duty-cycle limit of the
European kind. A concentrator gateway (an SX130x-class board) is what
listens across that plan. A Heltec V3 listening on one frequency will miss
almost all of it.

LoRaWAN's frame counter is useful and is not a substitute for the Ed25519
signature. The signature is checked by whoever holds the node's public
key, including a person who does not operate the network server. Put the
112-byte packet, or the 48-byte header plus signature split across the
port rules you choose, in the application payload. A 112-byte LoRaWAN
frame is larger than 112 once the MAC header is added. Re-check dwell time
on the 125 kHz channels after that overhead. **The wrapped size is not
calculated in this repo. Unverified until you do it for the stack you pick.**

Class A is the power class that matches a meter: the node sends, listens
briefly, and sleeps.

## On-air time for the 112-byte packet

Semtech's SX1276/77/78/79 datasheet, section 4.1.1.7 (Rev. 4, March 2015),
gives LoRa packet duration. SX126x uses the same symbol timing. The
formulas, with the datasheet's names:

- Symbol time `Tsym = 2^SF / BW`
- Preamble time `Tpreamble = (n_preamble + 4.25) * Tsym`
- Payload symbols `8 + max(ceil((8*PL - 4*SF + 28 + 16*CRC - 20*IH) / (4*(SF - 2*DE))) * (CR + 4), 0)`
- LowDataRateOptimize (`DE = 1`) is required when `Tsym` exceeds 16 ms
- Packet time is preamble plus payload symbols

Assumptions for the table: `PL = 112`, explicit header (`IH = 0`), PHY CRC
on (`CRC = 1`), `n_preamble = 8`, coding rate 4/5 (`CR = 1` in the
datasheet's 1..4 code). **Calculated, not measured.**
`tools/lora_airtime.py` reproduces the table, and
`tools/test_lora_airtime.py` locks it.

| SF | Bandwidth | Low-data-rate optimize | Calculated duration |
| --- | --- | --- | --- |
| 7 | 125 kHz | off | 189.7 ms |
| 7 | 250 kHz | off | 94.8 ms |
| 9 | 125 kHz | off | 615.4 ms |
| 11 | 250 kHz | off | 1026.0 ms |
| 12 | 125 kHz | on | 4431.9 ms |

The pilot setting is the first row. Rows past 400 ms are shown so a slower
"more range" preset is a deliberate choice. This project has **not**
measured range at any setting. Semtech's SX1262 datasheet (Rev. 1.1,
December 2017) lists LoRa sensitivity, boosted, of **−124 dBm at SF7,
125 kHz** and **−137 dBm at SF12, 125 kHz**, under the datasheet's lab
conditions (matched impedance, 25 °C, crystal as specified). The Heltec V3
page lists **−134 dBm at SF12, 125 kHz** and **21 ± 1 dBm** maximum TX for
that board. Sensitivity is not a distance. Terrain, antenna height, and
the Fresnel zone decide whether a gateway on the shop roof hears a node
at a headgate. Try it on the bench, then from the real sites, and write
down what you heard. Leave any kilometer claim out until you have measured
one.

Chip currents used in the power worksheet, from the same SX1262 datasheet,
at the stated conditions: sleep with all blocks off **160 nA** typical;
sleep with configuration retained **600 nA** typical, or **1.2 µA** with
RC64k in the same table row; LoRa 125 kHz receive in LDO mode **8.8 mA**
typical; SX1262 transmit at 868/915 MHz, **+22 dBm, 118 mA** typical on
the non-optimal-settings row, and **107 mA** on the 434/490 MHz +22 dBm
row. Read the table footnotes before using 107 mA at 915 MHz. The
introductory claim on the datasheet is 4.2 mA active receive with the
DC-DC. Board current is higher than chip current once an ESP32, an OLED,
and a regulator are attached. **Board sleep for the Heltec and the LilyGO
was not on the pages checked. Unverified.**

## US 902–928 MHz rules

The binding text is 47 CFR, not this page. The eCFR is a convenience copy.
Read:

- § 15.247, frequency hopping and digital modulation in 902–928 MHz:
  <https://www.ecfr.gov/current/title-47/section-15.247>
- § 15.249, a lower field-strength option in the same band:
  <https://www.ecfr.gov/current/title-47/section-15.249>
- § 15.23, home-built devices:
  <https://www.ecfr.gov/current/title-47/section-15.23>
- § 97.113, prohibited amateur transmissions, if someone suggests a ham
  frequency:
  <https://www.ecfr.gov/current/title-47/section-97.113>

From § 15.247(a)(1)(i), as published in the eCFR text checked for this
chapter: in 902–928 MHz, if the 20 dB bandwidth of a hopping channel is
under 250 kHz, the system uses at least 50 hopping frequencies and the
average time on any one frequency is not greater than 0.4 seconds within
20 seconds. If the 20 dB bandwidth is 250 kHz or more, the minimum is 25
hopping frequencies and 0.4 seconds within 10 seconds. The maximum 20 dB
bandwidth of the hopping channel is 500 kHz. Hopping frequencies come from
a pseudo-random list, and each frequency is used equally on average.

From § 15.247(b)(2): hopping systems in 902–928 MHz are limited to 1 watt
peak conducted output if they use at least 50 channels, and 0.25 watt if
they use fewer than 50 but at least 25. From § 15.247(b)(4): those
conducted limits assume antenna gain of 6 dBi or less. Above 6 dBi, reduce
conducted power by the same number of dB. The 902–928 MHz band does not get
the extra point-to-point antenna allowance that § 15.247(c) gives to
2.4 GHz and 5.8 GHz.

From § 15.247(a)(2): digital-modulation systems need a 6 dB bandwidth of
at least 500 kHz. A 125 kHz LoRa channel does not meet that bandwidth on
its face. A single fixed channel also does not meet the hopping-channel
counts above. Staying under 400 ms, which the SF7 packet does, does not
by itself turn a one-channel transmitter into a hopping system.
§ 15.247(g) says a system that sends short bursts still has to be capable
of the hopping rules if it is operating as a hopping system.

§ 15.249(a) limits the fundamental field strength in 902–928 MHz to
50 millivolts per meter, measured at 3 meters, with harmonics at
500 microvolts per meter. That is a different, lower-power rule than
§ 15.247. This page does not convert that field strength into a dBm
figure, because the legal limit is the field strength.

§ 15.23(a): equipment authorization is not required for devices that are
not marketed, are not constructed from a kit, and are built in quantities
of five or fewer for personal use. A pilot of two nodes can fall under the
count. A board bought as a product, and a design you hand to a neighbor,
need a separate reading of "kit", "marketed", and "personal use". The
practical path for a community build is a module that already has a
modular grant, used with the antenna type and gain that grant allows,
without raising power past that grant. The Heltec page's 21 ± 1 dBm figure
is that board's published maximum, which is the number to stay within
unless the grant says otherwise.

Amateur radio, Part 97, is the wrong service for this job. A meter reading
on a schedule is ordinary telemetry. § 97.113(a)(4) prohibits messages
encoded for the purpose of obscuring their meaning, with stated exceptions.
§ 97.113(a)(5) prohibits communications that could reasonably be furnished
on a regular basis through other radio services. The reading in this
format is sent in the clear, with a signature beside it so a checker can
see whether the bytes changed. The signature is authentication. Operate
the radios under Part 15 anyway, so a rancher does not need an amateur
license and the system is not leaning on Part 97.

Meshtastic's radio-settings page states a North America maximum of
"+30 dBm ERP". That sentence is their summary. The regulatory text to
follow is § 15.247's conducted-power limit and the 6 dBi antenna step-down.
This project does not treat the Meshtastic sentence as a substitute for
the CFR.

Semtech application note AN1200.62 discusses LoRa measurement against
§ 15.247, including 125 kHz channels and the 50-channel occupancy rule.
It is a manufacturer's pre-compliance note, not a grant for a Heltec board.
A grant is specific to a module and an antenna.

## What to write on the install sheet

Frequency, spreading factor, bandwidth, coding rate, gateway site
description in your own words, and the day you confirmed that each node
was heard from the gateway. Leave distance estimates off the sheet until
you have walked them with a radio.
