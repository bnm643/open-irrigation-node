# Roadmap

The repository today can document a build, price the parts that were
checked, define a signed packet, and compute a free-flow rating from a
head you supply. It cannot read a dial, hop across 50 channels, or post
to a network by itself. The firmware file is pseudocode.

## Now

- Architecture, hardware notes, clamp starter, radio comparison, gateway
  options, power worksheet, packet format, USBR ratings, and a two-node
  install guide.
- Python reference for the 112-byte packet, with tests for a good packet,
  a flipped byte, a wrong key, and a replayed counter.
- Python for the airtime table and the three worked flow examples.
- A clear license split: Apache-2.0 for code, CC-BY-4.0 for docs and the
  OpenSCAD file.
- Credit to AI-on-the-edge-device, and a deliberate decision not to copy
  it. Their license is custom and is not compatible with dropping their
  models into an Apache-2.0 tree.

## Next, still small

- Print the clamp on one real register and publish the `body_od` and
  `standoff` that fit, as numbers only, with no site attached. The file
  says the current defaults are untested.
- Measure sleep current on a Heltec V3 and on a XIAO ESP32S3 Sense in the
  same box, OLED off, and replace the power-chapter assumptions with those
  measurements.
- A permissively licensed digit model, trained and evaluated on dial photos
  that the contributor has the right to publish. Accuracy stays
  "unverified" until that evaluation exists. The camera pilot until then
  stores a picture and signs a fault.
- An endpoint sketch: accept the packet, verify, store, display one gauge.
  Still no map pins by default.
- Debounce guidance once someone has counted pulses against a known meter
  factor for a week.

## Later, only if the pilot earns it

- A relay with a measured power budget. Not before a node actually fails
  to be heard.
- LoRaWAN US915 on a concentrator gateway, carrying this same signed
  payload, after the MAC overhead is counted against the 400 ms dwell on
  the 125 kHz channels.
- A frequency-hopping plan that can be read against 47 CFR 15.247(a)(1)(i)
  and (b)(2), if the project ever leaves "module used inside its grant"
  and needs its own hopping story. The single-channel pilot does not meet
  those hopping counts, and the radio chapter says so.
- Cellular as a tested pair: either the WisBlock stack with a priced base
  board, or the SIM7080G hat on a host that has actually posted a packet.
  Both combinations are unverified today.
- Submergence corrections for Parshall flumes, transcribed from the manual
  rather than recalled, and only for sizes whose limits are in the code.
- Kindsvater-Shen for V-notches, with the manual's coefficients, if a site
  is outside the Cone-equation limits.

## Out of scope

Certified custody-transfer metering, decree accounting, and any claim that
a signed packet outranks the instrument on the ditch. The signed packet is
a labor-saving copy with a tamper flag. The dial, the staff gauge, and the
official meter remain the reading when they disagree with the radio.
