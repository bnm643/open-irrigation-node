# SPDX-License-Identifier: Apache-2.0
"""Free-flow ratings transcribed from the USBR Water Measurement Manual.

These functions implement the free-flow equations only. They do not apply
submergence corrections. Discharge is in cubic feet per second. Heads and
crest lengths are in feet. The equations are not a calibration of any
particular structure in the field.
"""

from __future__ import annotations

# Table 8-6. Q = C * ha**n, ha in feet, Q in ft^3/s.
# Throat width is the key. Inch sizes are stored as fractions of a foot
# only in the label; the lookup key is the label string.
PARSHALL = {
    "1 in": (0.338, 1.55),
    "2 in": (0.676, 1.55),
    "3 in": (0.992, 1.55),
    "6 in": (2.06, 1.58),
    "9 in": (3.07, 1.53),
    "1 ft": (3.95, 1.55),
    "2 ft": (8.00, 1.55),
    "3 ft": (12.00, 1.57),
    "4 ft": (16.00, 1.58),
    "5 ft": (20.00, 1.59),
    "6 ft": (24.00, 1.59),
    "7 ft": (28.00, 1.60),
    "8 ft": (32.00, 1.61),
    "10 ft": (39.38, 1.60),
    "12 ft": (46.75, 1.60),
    "15 ft": (57.81, 1.60),
    "20 ft": (76.25, 1.60),
    "25 ft": (94.69, 1.60),
    "30 ft": (113.13, 1.60),
    "40 ft": (150.00, 1.60),
    "50 ft": (186.88, 1.60),
}

# Submergence ratio hb/ha above which free flow no longer holds,
# for the sizes whose limits were read in full from chapter 8, section 10.
# Larger throats are listed in the manual and are intentionally omitted here.
PARSHALL_FREE_FLOW_LIMIT = {
    "1 in": 0.50,
    "2 in": 0.50,
    "3 in": 0.50,
    "6 in": 0.60,
    "9 in": 0.60,
    "1 ft": 0.70,
    "2 ft": 0.70,
    "3 ft": 0.70,
    "4 ft": 0.70,
    "5 ft": 0.70,
    "6 ft": 0.70,
    "7 ft": 0.70,
    "8 ft": 0.70,
}

MM_PER_FOOT = 304.8


def v_notch_90_cfs(head_ft: float) -> float:
    """Cone equation, USBR equation 7-6: Q = 2.49 * h**2.48."""
    if head_ft <= 0:
        raise ValueError("head must be positive")
    return 2.49 * head_ft**2.48


def cipoletti_cfs(crest_ft: float, head_ft: float) -> float:
    """Cipoletti equation, USBR equation 7-7: Q = 3.367 * L * h**1.5.

    The manual spells the weir "Cipoletti". "Cipolletti" is the same device.
    """
    if crest_ft <= 0 or head_ft <= 0:
        raise ValueError("crest and head must be positive")
    return 3.367 * crest_ft * head_ft**1.5


def parshall_cfs(throat: str, head_ft: float) -> float:
    """Free-flow Parshall equation 8-3: Q = C * ha**n."""
    if throat not in PARSHALL:
        raise KeyError(f"unknown throat {throat!r}")
    if head_ft <= 0:
        raise ValueError("head must be positive")
    coefficient, exponent = PARSHALL[throat]
    return coefficient * head_ft**exponent


def head_ft_from_range(mount_above_zero_mm: float, range_mm: float) -> float:
    """Head in feet from a downward-looking range sensor.

    mount_above_zero_mm is the sensor-to-zero distance when the water is at
    the crest or the flume zero. range_mm is the distance the sensor reports
    to the water surface. This is geometry, not a rating.
    """
    return (mount_above_zero_mm - range_mm) / MM_PER_FOOT


def cfs_day_to_acre_feet(cfs: float, days: float = 1.0) -> float:
    """1 ft^3/s sustained for one day, using 86,400 s and 43,560 ft^3 per acre-foot."""
    return cfs * days * 86400 / 43560


def cubic_feet_to_us_gallons(cubic_feet: float) -> float:
    """1 US gallon = 231 in^3, and 1 ft^3 = 1,728 in^3."""
    return cubic_feet * 1728 / 231
