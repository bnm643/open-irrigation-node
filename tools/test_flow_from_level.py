# SPDX-License-Identifier: Apache-2.0
"""Lock the worked examples printed in docs/flow-from-level.md."""

from flow_from_level import (
    cipoletti_cfs,
    cubic_feet_to_us_gallons,
    cfs_day_to_acre_feet,
    head_ft_from_range,
    parshall_cfs,
    v_notch_90_cfs,
)


def main() -> None:
    q_v = v_notch_90_cfs(0.5)
    if round(q_v, 3) != 0.446:
        raise SystemExit(q_v)
    # 10 mm of extra head at a 0.5 ft starting head.
    q_v_plus = v_notch_90_cfs(0.5 + 10 / 304.8)
    if round(q_v_plus, 3) != 0.523:
        raise SystemExit(q_v_plus)
    if round(q_v_plus - q_v, 3) != 0.076:
        raise SystemExit(q_v_plus - q_v)

    q_c = cipoletti_cfs(2.0, 0.5)
    if round(q_c, 3) != 2.381:
        raise SystemExit(q_c)
    q_c_low = cipoletti_cfs(1.0, 0.2)
    if round(q_c_low, 3) != 0.301:
        raise SystemExit(q_c_low)

    q_p = parshall_cfs("1 ft", 0.5)
    if round(q_p, 3) != 1.349:
        raise SystemExit(q_p)

    if round(cfs_day_to_acre_feet(1.0), 3) != 1.983:
        raise SystemExit(cfs_day_to_acre_feet(1.0))
    if round(cubic_feet_to_us_gallons(1.0), 3) != 7.481:
        raise SystemExit(cubic_feet_to_us_gallons(1.0))
    if round(cubic_feet_to_us_gallons(43560), 0) != 325851:
        raise SystemExit(cubic_feet_to_us_gallons(43560))

    # Sensor 400 mm above the crest, water 247.6 mm below the sensor -> 0.5 ft.
    head = head_ft_from_range(400.0, 400.0 - 0.5 * 304.8)
    if abs(head - 0.5) > 1e-9:
        raise SystemExit(head)
    print("flow ok")


if __name__ == "__main__":
    main()
