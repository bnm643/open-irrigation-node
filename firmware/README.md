# Firmware stubs

There is no firmware to flash. The files here are pseudocode for the
reading loop and the same 112-byte packet defined in
[the data format](../docs/data-format-and-signing.md).

The working reference for that packet is `tools/reading_codec.py`, which
is ordinary Python and has tests. Field firmware should follow that byte
layout rather than this sketch.

Do not copy code or models from
[AI-on-the-edge-device](https://github.com/jomjol/AI-on-the-edge-device).
That project is credited in the docs and is under its own license, which
is not Apache-2.0.
