# Contributing

This repository is documentation, a clamp starter, and a small Python
reference for a signed reading. Firmware beyond the pseudocode in
`firmware/` is not ready for a pull request that claims to be flashable.

## What to send

- A correction to a cited figure, with the page you read and the date.
- A price refresh. Keep the "checked" date and the vendor URL. Delete a
  price you cannot see on a live page rather than estimating one.
- A clamp parameter set that you printed, as numbers. Leave out where the
  meter sits.
- A test that locks a number the docs already print, or a doc change that
  updates both the prose and the test.
- A permissive-license digit model, only with a clear statement of the
  license and of your right to contribute the weights. Do not contribute
  files from AI-on-the-edge-device. That project is under its own license,
  described in the bill of materials, and this tree does not vendor it.

Run, from the repository root:

```bash
python3 tools/test_reading_codec.py
python3 tools/test_lora_airtime.py
python3 tools/test_flow_from_level.py
```

The reading test rewrites `examples/reading.v1.json` from the demo seed.
That seed stays the published test vector.

## What to leave out

This project is published so a stranger can build it. The tree stays free
of personal identity and of private places.

- No real names, email addresses, usernames, or photographs of people.
- No farm, ranch, ditch, canal, town, or district names.
- No GPS coordinates, account numbers, or meter serial numbers from a
  working installation.
- No home directory paths, no absolute paths from a personal machine, and
  no commit trailers that add a person.
- No screen captures that include a browser profile or a network name.

Use role words: "the meter", "the weir", "the gateway". Attribute
documentation to "Open Irrigation Node". Security reports go through
[SECURITY.md](SECURITY.md), which has no personal inbox on purpose.

## Licenses

Code and firmware stubs are Apache-2.0. Docs and `docs/hardware/clamp.scad`
are CC-BY-4.0. A contribution is under the license that already covers
that part of the tree. Keep the SPDX line when you add a file.

## Tone

Write for a person who runs water and may be new to radios. State the
quantity, the unit, and the source. Mark anything you did not measure or
did not read on a primary page as unverified. The project describes a way
to see a meter without the walk. It does not need a villain, a decree
fight, or a claim that the radio replaces the dial.
