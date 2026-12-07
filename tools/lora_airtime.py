# SPDX-License-Identifier: Apache-2.0
"""LoRa packet duration from Semtech's published time-on-air formula.

The formula is section 4.1.1.7 of the SX1276/77/78/79 datasheet
(Rev. 4, March 2015). SX126x uses the same LoRa symbol timing.
Results are calculated, not measured on a radio.
"""

from __future__ import annotations

import math


def symbol_seconds(sf: int, bw_hz: float) -> float:
    if sf < 5 or sf > 12:
        raise ValueError("spreading factor must be 5..12")
    if bw_hz <= 0:
        raise ValueError("bandwidth must be positive")
    return (2**sf) / bw_hz


def low_data_rate_optimize(sf: int, bw_hz: float) -> int:
    """Semtech mandates LowDataRateOptimize when a symbol exceeds 16 ms."""
    return 1 if symbol_seconds(sf, bw_hz) > 0.016 else 0


def time_on_air_seconds(
    payload_bytes: int,
    sf: int,
    bw_hz: float,
    cr: int = 1,
    preamble: int = 8,
    crc: int = 1,
    implicit_header: int = 0,
    low_data_rate: int | None = None,
) -> float:
    """Return modem packet duration in seconds.

    cr is 1..4 for coding rates 4/5..4/8.
    crc is 1 when the PHY CRC is enabled.
    implicit_header is 1 when the explicit header is off (IH in the datasheet).
    """
    if payload_bytes < 1 or payload_bytes > 255:
        raise ValueError("payload must be 1..255 bytes")
    if cr < 1 or cr > 4:
        raise ValueError("coding rate code must be 1..4")
    t_sym = symbol_seconds(sf, bw_hz)
    de = low_data_rate_optimize(sf, bw_hz) if low_data_rate is None else low_data_rate
    t_preamble = (preamble + 4.25) * t_sym
    numerator = 8 * payload_bytes - 4 * sf + 28 + 16 * crc - 20 * implicit_header
    denominator = 4 * (sf - 2 * de)
    if denominator <= 0:
        raise ValueError("invalid spreading factor for low-data-rate optimize")
    payload_symbols = 8 + max(math.ceil(numerator / denominator) * (cr + 4), 0)
    return t_preamble + payload_symbols * t_sym
