# Open Irrigation Node

A community design for reading irrigation water meters and open-channel
structures, then sending those readings over a short private radio link.
The point is ordinary: a ditch rider or a rancher can see a totalizer or a
flow without walking every headgate, and the number that arrives can be
checked against the dial.

This repository is documentation, a printable clamp starter, and a signed
reading format. Firmware is pseudocode. Nothing here is a certified meter,
and a signed packet does not replace the official read on the instrument
you already have.

The project is written for farmers, ditch riders, and hobbyists in the arid
western United States. Build the first copy on meters and structures you
are allowed to work on. Two sensor nodes and one gateway is the pilot in
the [install guide](docs/install-guide.md).

## How a reading moves

```mermaid
flowchart LR
  cam["Camera clamp on a dial"]
  pulse["Pulse or 4-20 mA meter"]
  level["Level over a weir or flume"]
  relay["Solar relay, only if needed"]
  gw["Gateway"]
  net["Cellular, or internet already on site"]
  map["Gauges you choose to share"]

  cam -->|"private LoRa"| gw
  pulse -->|"private LoRa"| gw
  level -->|"private LoRa"| relay
  relay -->|"private LoRa"| gw
  gw --> net --> map
```

Sensor nodes wake up, take one reading, sign it, send it, and sleep.
They do not relay other nodes. A relay is a separate solar box, used only
where a node cannot hear the gateway. The gateway posts the packet to an
HTTP or MQTT endpoint you run. A public map is optional, and precise
coordinates of a private structure stay off that map unless you decide
otherwise.

## Three ways to read water

1. **Dial.** A 3D-printed clamp holds a small camera over an existing
   propeller-meter totalizer. Digit recognition on the device is the
   approach shown by the open project
   [AI-on-the-edge-device](https://github.com/jomjol/AI-on-the-edge-device).
   That project is credited here and is not included: its license is
   separate, and this repository does not copy its code or models.
2. **Wire.** Meters that already have a reed or pulse contact, or a
   4–20 mA output, are read electrically. The signed value is the raw
   pulse count or the loop current. Volume and flow are computed from the
   factor printed on the meter, which you write down at installation.
3. **Open channel.** Where there is no meter, an ultrasonic sensor measures
   head on a Parshall flume, a Cipolletti weir, or a 90-degree V-notch.
   Standard free-flow equations from the USBR Water Measurement Manual turn
   that head into cubic feet per second. See [flow from level](docs/flow-from-level.md).

## Radio in one paragraph

Use a private LoRa link on a single frequency in the US 902–928 MHz band,
spreading factor 7, 125 kHz bandwidth, for the pilot. That choice matches
a small, infrequent packet and lets the sensor sleep. Meshtastic, MeshCore,
and LoRaWAN are compared in [radio and mesh](docs/radio-mesh.md). US rules
are cited there. This repository does not claim the design is FCC-certified.
Read the rules, or use a module inside the conditions of its own grant.

## What you can check

Each reading is a 112-byte packet. The node signs 48 bytes with Ed25519.
A counter moves only forward. A switch in the box sets a tamper flag if the
lid opens. An optional 16-byte photo hash commits to a dial picture kept on
the card. Verification steps are in
[data format and signing](docs/data-format-and-signing.md). A worked example
signed by a **published demo key** is in
[examples/reading.v1.json](examples/reading.v1.json). That key is for the
example only.

## Documents

| Read this | For |
| --- | --- |
| [Architecture](docs/architecture.md) | Parts of the system and what each one is responsible for |
| [Bill of materials](docs/hardware/bill-of-materials.md) | Part numbers, list prices checked 2026-12-07, vendor links |
| [Clamp design](docs/hardware/clamp-design.md) | Printable hood: requirements and the OpenSCAD starter |
| [Radio and mesh](docs/radio-mesh.md) | LoRa, Meshtastic, MeshCore, LoRaWAN, and the 915 MHz rules |
| [Gateway and uplink](docs/gateway-uplink.md) | Cellular, an existing Starlink, HTTP and MQTT |
| [Power](docs/power.md) | Sleep, solar, LiFePO4, and a worksheet |
| [Data format and signing](docs/data-format-and-signing.md) | JSON, binary layout, keys, verification |
| [Flow from level](docs/flow-from-level.md) | Parshall, Cipolletti, V-notch, with sources |
| [Install guide](docs/install-guide.md) | Pilot: two nodes and one gateway on your own meters |
| [Roadmap](docs/roadmap.md) | What is real today and what is still ahead |
| [Contributing](CONTRIBUTING.md) | How to add work without private names or places |
| [Security](SECURITY.md) | What the signature covers, and how to report a flaw |

## Licenses

Two licenses apply, on purpose.

| Material | License |
| --- | --- |
| Software, firmware stubs, and the Python tools | [Apache-2.0](LICENSE-APACHE-2.0) |
| Documentation, the clamp design, and `docs/hardware/clamp.scad` | [CC-BY-4.0](LICENSE-CC-BY-4.0) |

Attribute the documentation and hardware designs to "Open Irrigation Node"
and link the repository, with a note of CC-BY-4.0. See [NOTICE](NOTICE).

## Checks you can run

The reading test needs the Python package `cryptography` (Ed25519). From the repository root:

```bash
python3 tools/test_reading_codec.py
python3 tools/test_lora_airtime.py
python3 tools/test_flow_from_level.py
```

The airtime and flow tests lock the numbers printed in the docs. They are
calculations from published formulas, not radio or hydraulic measurements.
