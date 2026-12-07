# Data format and signing

Version 1 (`oit.reading.v1`) is this project's packet. It is not an
industry standard. The signed part is 48 bytes. An Ed25519 signature adds
64 bytes. The radio packet is **112 bytes**. Multi-byte integers are
little-endian. The Python reference is `tools/reading_codec.py`. The tests
round-trip a packet, reject a flipped byte, reject a wrong key, and reject
a repeated counter.

Ed25519 is [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032). SHA-256 is
[NIST FIPS 180-4](https://csrc.nist.gov/publications/detail/fips/180/4/final).
The signature covers the 48-byte header and nothing else.

## What a checker can conclude

A valid signature under an enrolled public key means those 48 bytes were
produced by the holder of the matching private key, and were not edited
after signing. Combined with a counter that only moves forward, a checker
can reject a replay and reject a gateway that rewrites the value.

A valid signature does not mean the camera read the right digit, the reed
switch was free of a magnet, the 4–20 mA wiring was right, the head sensor
was zeroed, or the node clock was set. The security chapter lists those
limits in one place.

## Byte layout

| Offset | Length | Field |
| --- | --- | --- |
| 0 | 2 | Magic `O` `I` (`4F 49`) |
| 2 | 1 | Version `1` |
| 3 | 1 | Flags |
| 4 | 8 | Node id: the first 8 bytes of SHA-256 of the 32-byte raw public key |
| 12 | 4 | Counter, `uint32`, strictly increasing |
| 16 | 4 | `unix_time`, `uint32`, seconds since 1970-01-01 UTC. `0` if the clock was never set |
| 20 | 1 | Source code |
| 21 | 1 | Unit code |
| 22 | 2 | Reserved. Must be `0` in version 1 |
| 24 | 4 | Value, `int32` |
| 28 | 2 | Battery millivolts, `uint16`. `0` if unknown |
| 30 | 2 | Status, `uint16` |
| 32 | 16 | Photo hash, or 16 zero bytes |
| 48 | 64 | Ed25519 signature over bytes 0–47 |

### Flags

| Bit | Meaning when set |
| --- | --- |
| 0 | Bytes 32–47 are a photo hash |
| 1 | The lid switch has opened since the flag was cleared at the box |
| 2 | The node considers the battery low. The threshold is local. Use `battery_mV` for the actual number |

When bit 0 is clear, bytes 32–47 are zeros. When bit 0 is set, those bytes
are the first 16 bytes of SHA-256 of the JPEG file. A checker that later
receives the file computes SHA-256 and compares the first 16 bytes. The
truncation is a size choice for the radio. It is not a claim that a
128-bit prefix has the same collision resistance as the full 256-bit hash.
If the node has a card, keep the full hash on the card. Version 1 signs
the 16-byte prefix either way, so the radio packet and the card hash can
be compared on that prefix.

### Source codes

| Code | Name | What `value` should be |
| --- | --- | --- |
| 0 | `camera_totalizer` | The totalizer, in the unit field, once a model is running |
| 1 | `pulse_totalizer` | The raw pulse total. Prefer unit `pulses` |
| 2 | `current_4_20` | Loop current. Use unit `microamperes` (4000 means 4.000 mA) |
| 3 | `level_head` | Head above the zero you surveyed. Use unit `millimeters` |

### Unit codes

| Code | Name | One count means |
| --- | --- | --- |
| 0 | `us_gallons` | 1 US gallon |
| 1 | `cubic_feet` | 1 cubic foot |
| 2 | `milli_acre_feet` | 0.001 acre-foot |
| 3 | `milli_cfs` | 0.001 cubic foot per second |
| 4 | `millimeters` | 1 mm of head |
| 5 | `pulses` | 1 pulse, unscaled |
| 6 | `microamperes` | 1 µA of loop current |

Prefer `pulses`, `microamperes`, and `millimeters` on the wire. Gallons and
cubic feet per second are computed at the endpoint from notes taken at
installation, so a wrong meter factor can be fixed without resigning
history. A camera totalizer may sign `us_gallons` or `cubic_feet` when the
digits on the dial are already in those units.

### Status

| Code | Name |
| --- | --- |
| 0 | OK |
| 1 | Sensor fault. `value` is not a reading |
| 2 | Low confidence, for a camera model that ran and does not trust itself |

Other codes are reserved. The reference checker rejects a non-zero
reserved field, an unknown source, an unknown unit, and a status above 2,
so an old endpoint does not store an unrecognized code as a good reading.

## JSON

JSON is a display of the same fields for HTTP and for people. It is not a
second signed document. A checker rebuilds the 48 bytes from the fields
and verifies the signature. Field order in the binary layout is the
canonical order. JSON key order does not matter.

`public_key` in the JSON is a convenience. The checker uses the key it
enrolled, and checks that SHA-256 of that key, first 8 bytes, equals
`node_key_id`. A public key that arrives only inside the JSON is not
enrolled by being present.

The demo file [examples/reading.v1.json](../examples/reading.v1.json) was
produced by `tools/reading_codec.py` from the published seed
`01` repeated 32 times. The private key is not a secret. **Do not install
it on a meter.** The sample reading is a pulse total of 48211, counter 1,
battery 3310 mV, with a photo hash of the bytes `demo-dial-jpeg`. Those
are test values.

Regenerate the file from the repository root:

```bash
python3 tools/reading_codec.py --example examples/reading.v1.json
python3 tools/test_reading_codec.py
```

## Keys

Generate the Ed25519 key on the node. Keep the 32-byte seed in the node's
private store. Enrollment copies out the 32-byte public key, once, while a
person is at the meter, and the endpoint stores it next to a name you
choose. The node id on the wire is not chosen by you. It is the first
8 bytes of SHA-256(public key), so a renamed display name cannot retarget
a signature.

Eight bytes is 64 bits of id space. For a handful of nodes enrolled by
hand, the practical risk is a bad copy of the public key, which the
signature check catches, because the id will not match the key you typed.
You do not need a shorter id.

The counter is a `uint32` stored before each transmission. At 96 readings
a day it does not wrap on any planning horizon that matters (2^32 / 96 days
is on the order of 100,000 years). A wrap, or a wiped flash that restarts
at 1, will be rejected. Re-enrollment after a wipe is a manual note: retire
the old "last counter" for that key, or retire the key and install a new
one. Prefer a new key if the box was opened by someone other than you.
The reference tool leaves that bookkeeping to the endpoint. The rule is:
`counter` must be strictly greater than the last accepted counter for that
key.

The tamper flag latches when the switch opens. Clearing it is a local
action at the open box, described in the firmware stub. A radio command
that clears the flag is not part of version 1. Otherwise a stolen gateway
credential could erase the only sign that the lid was opened.

`unix_time` is whatever clock the node has. If the clock was never set,
send `0` rather than a plausible wrong date. The endpoint stores arrival
time separately and shows both. A signature on a timestamp proves the node
wrote that timestamp. It does not prove the timestamp is true.

## Verification steps

1. Start from the 112-byte packet. Split off the last 64 bytes. Those are
   the signature. The first 48 are the message.
2. Select the enrolled public key for this node. Confirm
   `SHA-256(public_key)[:8]` equals bytes 4–11.
3. Verify the Ed25519 signature over the 48-byte message (RFC 8032 pure
   Ed25519). Reject on failure.
4. Check magic, version 1, and reserved `0`. Check that the photo flag and
   the 16 hash bytes agree (zeros if the flag is clear, non-zero if you
   choose to require a non-empty hash when the flag is set; the reference
   code rejects an all-zero hash when the flag is set).
5. Decode the integers little-endian. Reject unknown source or unit codes.
6. Reject the packet if `counter` is less than or equal to the last
   counter stored for this key. Then store this counter.
7. Store the gateway arrival time beside the reading.
8. If a JPEG shows up later, compute SHA-256 and compare the first 16
   bytes to bytes 32–47. A mismatch means that file is not the file the
   node hashed. It does not, by itself, say which one is the dial.
9. Convert pulses or microamperes with the factor from the install sheet.
   Recompute cubic feet per second from millimeters of head and the rating
   in the flow chapter. Keep the raw signed value.

The reference verifier in `verify_packet` does steps 2 through 5.
`require_newer` is step 6, so the caller can store the last counter
wherever the endpoint stores it.

## Why the signature is 64 bytes on a slow radio

Ed25519 signatures are 64 bytes. That is most of the packet. The airtime
chapter shows the resulting 112-byte packet at SF7 / 125 kHz is 189.7 ms
calculated. A shorter MAC would save airtime and would need a different
analysis. Version 1 stays with RFC 8032 so a checker can use ordinary
libraries. The demo key's public half, for a spot check that you are on
the test vector and not a meter, begins `8a88e3dd7409f195` and is printed
in full in the example JSON.
