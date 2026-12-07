# Security

The signature is there so a reading can be checked. It is a practical
integrity tool for a small telemetry system. It is not a legal seal and it
is not a statement about any person who can reach the meter.

## What version 1 protects

- A gateway, or anyone else on the path, cannot change the 48-byte header
  without failing Ed25519 verification under the enrolled public key
  (RFC 8032).
- A copy of an old packet fails the counter rule: the counter must be
  strictly newer than the last one accepted for that key.
- The node id is tied to the public key (first 8 bytes of SHA-256).
  Swapping in a different key fails that check.
- The lid switch latches a flag that version 1 does not clear over the
  radio. Clearing it takes a person at the box.
- The optional photo hash commits the packet to the first 16 bytes of
  SHA-256 of a JPEG. A different file will not match. The hash is
  truncated, and the image is not on the radio.

## What it does not protect

- A camera can be fooled by a picture, a reflection, or a dirty lens. There
  is no digit model in this repository yet, so the camera path is specified
  to sign a fault until one exists.
- A reed switch can be triggered by a magnet, or missed if the debounce is
  wrong. Believe the dial when the scaled pulse count disagrees with it.
- A 4–20 mA reading depends on the wiring. The signed value is the
  microamperes the node measured, including a wrong wiring.
- A level sensor can be zeroed wrong, aimed at the wrong station, or
  confused by foam. The flow chapter shows a 10 mm head error on a V-notch.
- Whoever holds the node's private key can sign anything. If the box is
  opened and the key store is copied, enroll a new key and retire the old
  one. The tamper flag is the hint to go look. It is not proof of who
  opened the lid.
- `unix_time` is the node's clock. A signature on a clock reading does not
  make the clock true. Store the gateway's arrival time beside it.
- The gateway's RSSI, the computed gallons, and the computed CFS are not
  signed. They are only as good as the install notes and the endpoint code.
- A public map will publish whatever you configure it to publish. Leave
  precise locations of private structures off unless you have decided to
  share them.
- Part 15 radio compliance is a separate problem, covered in the radio
  chapter. A correct signature does not make a transmitter legal.

## Reporting a flaw

This repository does not publish a personal email address or a username
for security reports.

If the project is hosted on a forge with private security advisories, use
that private channel. Include the document or the function, the effect,
and a way to reproduce it on the demo key. The demo seed is public on
purpose.

Until a private channel exists, do not put vulnerability details in a
public issue or in a commit message. A public issue may say that you would
like a private channel, and stop there.

A flaw in the rating transcription or the airtime table is an ordinary
documentation bug: open an issue, cite the manual or the datasheet, and
send a change that updates the test.
