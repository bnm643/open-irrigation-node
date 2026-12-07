# SPDX-License-Identifier: Apache-2.0
"""Lock the airtime figures quoted in docs/radio-mesh.md."""

from lora_airtime import time_on_air_seconds

# 112-byte explicit-header packet, CRC on, 8-symbol preamble, CR 4/5.
# Figures are milliseconds, rounded to 0.1 ms the way the radio chapter prints them.

CASES = [
    (7, 125_000, 189.7),
    (7, 250_000, 94.8),
    (9, 125_000, 615.4),
    (11, 250_000, 1026.0),
    (12, 125_000, 4431.9),
]


def main() -> None:
    for sf, bw, expected_ms in CASES:
        got_ms = time_on_air_seconds(112, sf, bw) * 1000
        rounded = round(got_ms, 1)
        if rounded != expected_ms:
            raise SystemExit(f"SF{sf} BW{bw}: {rounded} != {expected_ms}")
    print("airtime ok")


if __name__ == "__main__":
    main()
