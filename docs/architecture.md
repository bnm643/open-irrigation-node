# Architecture

A node measures water, signs the measurement, and sends one small packet.
A gateway carries that packet to a computer you control. Everything else
is optional: a relay, a camera, a cellular modem, a map.

```mermaid
flowchart TB
  subgraph sensor ["Sensor node, asleep most of the time"]
    sense["Dial camera, pulse, 4-20 mA, or level"]
    sign["Ed25519 signature and counter"]
    radio["LoRa radio, transmit then sleep"]
    sense --> sign --> radio
  end

  subgraph path ["Path to the desk"]
    relay["Relay, only in a radio shadow"]
    gw["Gateway"]
    uplink["Wi-Fi on site, LTE-M or NB-IoT, or an existing Starlink"]
    store["HTTP or MQTT endpoint"]
  end

  radio --> gw
  radio --> relay --> gw
  gw --> uplink --> store
  store --> check["Check signature, counter, and rating"]
  check --> book["Your log, and a map if you publish one"]
```

## Responsibilities

**Sensor node.** Measure one quantity. Prefer the raw quantity: pulse
count, loop current in microamperes, or head in millimeters. Sign it.
Advance a counter stored in nonvolatile memory before the transmission, so
a lost packet cannot be retried under the same counter. Sleep. A sensor
node does not forward packets for anyone else. Forwarding would keep the
radio awake, and the power chapter shows why that dominates a small solar
budget.

**Relay.** A second radio in a place that can hear both a shadowed node and
the gateway. It is mains, a larger panel, or a deliberately bigger battery,
because it has to listen. The pilot does not need one. Add it after a node
fails to be heard from the gateway site.

**Gateway.** One LoRa radio on the same frequency and spreading factor as
the nodes, plus a path onto a network. The gateway checks what it can
(packet length, signature if it has the public key) and forwards the
original bytes. It also records the time the packet arrived. Arrival time
is the gateway's clock. It is stored beside the reading and is not part of
the signature.

**Endpoint.** A small HTTP or MQTT service you run. It keeps the packet,
the arrival time, and the enrolled public key. It rejects a counter that
does not move forward. It can compute gallons or cubic feet per second for
display, from factors and ratings you entered at installation. Those
computed numbers are labeled as computed. The signed raw value remains the
record.

**Map.** Optional. Show a gauge and a name you assign. Leave precise
coordinates off unless you choose to publish that structure.

## What is signed, and what is computed later

| At the node, signed | Later, from notes you wrote at install |
| --- | --- |
| Pulse total | Gallons or acre-feet, using the meter's own factor |
| Loop current | Flow, using the meter's 4–20 mA scale |
| Head in millimeters | Cubic feet per second, using the weir or flume rating |
| Camera totalizer, once a model exists | The same total, in the meter's units |
| Battery millivolts, tamper flag, photo hash | Whether you go look at the dial |

Signing the raw value means a wrong factor in the node can be corrected
later without rewriting history. The format allows a camera node to sign a
totalizer in gallons when a digit model is actually running. Until then the
camera path signs a fault and keeps the picture. See the
[data format](data-format-and-signing.md).

## Trust, in the order a checker uses it

```mermaid
sequenceDiagram
  participant Node
  participant Gateway
  participant Checker
  Node->>Node: Measure, store counter, sign 48 bytes
  Node->>Gateway: 112-byte LoRa packet
  Gateway->>Checker: Packet plus arrival time
  Checker->>Checker: Enrolled key, signature, newer counter
  Checker->>Checker: Recompute volume or CFS from install notes
```

The signature shows that the enrolled node produced those bytes. It does
not show that the dial was read correctly, that nobody aimed a magnet at a
reed switch, or that the node's clock is right. Those limits are spelled
out in [Security](../SECURITY.md).

## Clocks and missed packets

A missed packet leaves a gap in arrival times and a jump in the counter.
That is normal on a radio. A repeated counter, or a counter that goes
backward, is rejected. A long run of sensor-fault packets is a reason to
visit the site, which is the same visit you would have made with no radio
at all.

## What this architecture leaves out on purpose

The pilot is two nodes and one gateway. There is no network server, no
adaptive data rate, and no multi-hop routing in the recommended build.
Those appear in the radio chapter as later choices, with the conditions
that make them worth the extra parts.
