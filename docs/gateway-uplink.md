# Gateway and uplink

The gateway hears the private LoRa channel and posts each packet to a
network you control. Two sensor nodes need one gateway. The gateway is
the only box that has to reach the internet, and only when it has
something to send.

## Where to put it

Put the gateway where it can hear the nodes and where a network already
exists, if you have that choice. A shop roof with power and Wi-Fi is a
better first site than a new cellular plan. Walk a sensor node to each
meter location, send a test packet, and confirm the gateway stored it
before you mount anything. That test is the coverage survey. There is no
range number in this repository to substitute for it.

If one node is in a cut and is not heard, move the gateway or add one
relay that can hear both. Do not start by turning sensor nodes into
routers.

## Three ways onto a network

### 1. Internet that is already there

A Heltec WiFi LoRa 32 (V3) has Wi-Fi on the ESP32-S3. If the gateway sits
in range of a ranch access point, or of a router that is already behind
Starlink or any other backhaul, the LoRa board can post the packet itself.
No modem. This is the pilot default.

Starlink Mini, if the site already has one, is a normal LAN once the
router is up. The Mini specification sheet lists average power
**25–40 W**, input **12–48 V, 60 W**, and a USB-PD accessory requirement
of 100 W at 20 V / 5 A:
<https://starlink.com/public-files/specification_sheet_mini.pdf>.
At the low end of that average, 25 W for 24 hours is 600 Wh. At 40 W it is
960 Wh. That is a different power problem from a meter node. Use a
Starlink that is already paid for and powered. Sizing a solar system for
a Mini is out of scope here and is not a 5 W panel job.

### 2. LTE-M or NB-IoT

Use this where the gateway has no Wi-Fi and a carrier actually serves
LTE-M or NB-IoT. Confirm the plan and the bands before buying hardware.
The Waveshare SIM7080G HAT page lists a long band set, including US bands
B2, B4, B12, and B13 on the Cat-M line, and it still cannot tell you
whether your canyon has service. **Coverage is unverified for every site
until you try a SIM there.**

Two hardware paths, and they are not interchangeable:

- **WisBlock.** RAK4631 core plus a WisBlock base plus a RAK5860 (Quectel
  BG77). The RAK page describes the RAK5860 as able to be powered down by
  the WisBlock core. The base price was not checked. See the bill of
  materials.
- **UART hat.** Waveshare SIM7080G HAT. It is built as a Raspberry Pi hat
  and the page also lists UART for Arduino-class boards, with a 3.3 V
  logic jumper. A Heltec talking to that hat was not wired or tested for
  this repository. **Unverified combination.** A Raspberry Pi as the host
  is a documented fit for the hat, and the Pi's price and idle power were
  **not checked**.

The modem should be off except while posting. The HAT page's 3.2 µA PSM
figure is the module alone at 3.8 V, not a HAT left on a 5 V rail. The
same page lists 39 mA idle for the HAT at 5 V, which is 4.7 Wh/day if
someone leaves it idle all day (0.039 A × 5 V × 24 h). Attach time and
transmit current for a daily budget were **not measured**. Read the
SIM7080G or BG77 datasheet for those bursts and then measure the board you
built. **Unverified until then.**

Power the modem down between posts. A gateway that posts a handful of
112-byte packets a few times an hour does not need a radio that stays
attached all day.

### 3. A second gateway

Two gateways are simpler than a mesh when the two meters are in two
places that do not hear one box. Each gateway posts to the same endpoint.
The endpoint will see duplicate packets if both hear the same node.
Deduplicate on node id plus counter. The signature still has to check.

## What the gateway sends

POST the original packet, hex or base64, plus arrival time. The endpoint
re-checks the signature. The gateway is a courier. A convenient JSON
envelope, which is not itself the signed document:

```json
{
  "received_unix": 1765141210,
  "rssi_dbm": -101,
  "packet_hex": "<112 bytes, hex>"
}
```

`rssi_dbm` is the gateway's observation. It is not signed. Omit it if the
radio stack did not report it. `received_unix` is the gateway clock, in
seconds since 1970-01-01 UTC.

MQTT topic suggestion, on a broker you run:

```text
irrigation/v1/{node_key_id}/reading
```

The body is the same JSON. Do not point nodes at a public shared broker.
Meshtastic's public MQTT server is for that project and is a bad fit for
meter traffic; their own docs warn about overload on the default channel.

HTTP and MQTT both need a TLS listener if the packet crosses a network you
do not control. The signature protects the reading bytes. TLS protects
the path from casual modification and from publishing the reading to the
wrong host. Use both. Certificate setup is ordinary web hosting and is
not duplicated here.

## The endpoint's job

1. Store the packet bytes and the arrival time.
2. Verify with the enrolled public key, using the steps in the data-format
   chapter. Reject failures. Keep the rejected packet in a quarantine log
   so you can see a fault without treating it as a reading.
3. Reject a counter that is not strictly newer for that node.
4. Compute display units from install notes: pulse factor, 4–20 mA scale,
   or the weir rating. Store the computed number in a separate field.
5. Serve a simple gauge page if you want one. A name you assigned, the
   latest raw value, the latest computed value, battery millivolts, the
   tamper flag, and how long ago the packet arrived. That is enough for a
   ditch rider to decide whether to drive out.

Precise latitude and longitude of a private headgate do not belong in a
default public response. If you publish a map, publish what you mean to
publish, and keep the enrollment list of public keys somewhere you
control. The public key is not a secret. The private key never leaves the
node.

## Enrollment

At the meter, with the box open, the node prints or displays its 32-byte
public key once. You write it into the endpoint next to a name you choose
("north pump meter", not a coordinate). After that, the endpoint only
accepts packets whose node id is the first 8 bytes of SHA-256 of that key,
and whose signature verifies. Replacing a node means enrolling a new key
and retiring the old one. A counter restart on a wiped node will not be
accepted until you record the restart on purpose. The format chapter
covers that.

## What the pilot gateway is

For the two-node pilot, prefer the Heltec on existing Wi-Fi. Add cellular
only after a day of packets fails because the shop link was never there.
Add Starlink only if you were going to have Starlink for other reasons.
The modem and the dish are the expensive, power-hungry parts, and the
readings do not require them when a Wi-Fi path exists.
