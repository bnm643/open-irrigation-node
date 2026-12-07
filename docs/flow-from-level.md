# Flow from a water level

Where a ditch or a headgate has a standard weir or a Parshall flume and no
meter, measure the head and apply the free-flow rating. The ratings below
are transcribed from the USBR Water Measurement Manual. They are not a
calibration of your structure. If the concrete does not match the manual's
dimensions, the equation does not apply, and the right next step is a
current-meter check or a different structure, not a fudge factor in
software.

The manual's home page is
<https://www.usbr.gov/tsc/techreferences/mands/wmm/>.

Discharge in this chapter is cubic feet per second. Heads and crest lengths
are feet. The functions in `tools/flow_from_level.py` match the worked
examples, and `tools/test_flow_from_level.py` locks the rounded numbers.

## Where the sensor goes

The sensor measures distance down to the water. Head is that reading
subtracted from the distance you surveyed when the water was at the zero
of the device:

```text
head_ft = (mount_above_zero_mm - range_mm) / 304.8
```

304.8 mm is the international foot. A US survey foot differs in the sixth
digit, which is smaller than the ±1 cm accuracy of the budget ultrasonic
in the bill of materials. Use 304.8 and spend the care on the survey.

Put the sensor at the **head-measuring station** the manual specifies for
that device, not over the crest and not in the throat. For the Cipoletti
weir and the 90-degree V-notch, the sections cited below both say the head
is measured at least four measuring heads upstream from the crest. For a
Parshall flume, use the station in chapter 8, section 10, for that throat
width. This page does not restate flume station dimensions that were not
copied in full.

A stilling well, when you have one, is where the manual already expects
the head to be read. A sensor over a rough water surface will move around.
Average several ranges, and throw out a range that is inside the sensor's
blind zone.

## 90-degree V-notch, fully contracted

Source: USBR Water Measurement Manual, chapter 7, section 11,
<https://www.usbr.gov/tsc/techreferences/mands/wmm/chap07_11.html>.

The Cone equation, their equation 7-6:

```text
Q = 2.49 * h^2.48
```

`h` is head on the weir in feet. `Q` is cubic feet per second.

Worked example, calculated, not a lab measurement: `h = 0.5` ft gives
`Q = 0.446` when rounded to three decimals (unrounded 0.446318...).

The same section limits this weir to discharges between 0.05 and
4.25 ft³/s, requires full contraction (the plate edges and the notch point
at least two maximum heads away from the approach boundaries), and points
to a crest bevel and a maximum edge thickness of 0.08 in. Heads often near
the bottom of the range want a sharper bevel; the manual says 60 degrees
in that case. The Kindsvater-Shen method is mentioned there as a way to
extend the limits. This repository does not implement Kindsvater-Shen.

### Why a centimeter matters

The A02YYUW page states accuracy of ±1 cm, which is not the same as its
1 mm resolution. At a true head of 0.5 ft, adding 10 mm of head
(`10 / 304.8` ft) changes the Cone equation from 0.446 to **0.523** ft³/s,
a difference of **0.076** ft³/s, about 17 percent. Calculated from
equation 7-6, not from a flume test. A MaxBotix MB7389, a staff gauge, or
both, is the check. Do not treat ±1 cm as a billing-grade head.

## Cipolletti (Cipoletti) weir

The manual spells it **Cipoletti**. Cipolletti is the same trapezoidal weir:
sides sloping 1 horizontal to 4 vertical, fully contracted.

Source: chapter 7, section 12,
<https://www.usbr.gov/tsc/techreferences/mands/wmm/chap07_12.html>.

Their equation 7-7, neglecting velocity of approach:

```text
Q = 3.367 * L * h^1.5
```

`L` is crest length in feet. `h` is head on the crest in feet.

Worked examples, calculated:

- `L = 2` ft, `h = 0.5` ft → `Q = 2.381` ft³/s to three decimals.
- `L = 1` ft, `h = 0.2` ft → `Q = 0.301` ft³/s to three decimals. 0.2 ft is
  the manual's approximate lower limit ("should not be used for heads less
  than about 0.2 ft").

The section says the accuracy of the discharge coefficient is 5 percent
(the plain-text copy shows a plus sign in front of the 5; read the
original page), and that this is considerably less accurate than a
suppressed rectangular weir or a V-notch, citing Shen, 1959. It also says:

- Crest height above the approach floor at least twice the maximum head.
- Distance from the notch sides to the channel sides at least twice the
  maximum head.
- Head not greater than one-third of the crest length, unless you have a
  calibration for that weir beyond that range.
- Head measured at least four measuring heads upstream.

Approach conditions in the manual's chapter 2 apply. They are not
summarized here.

## Parshall flume, free flow

Source: chapter 8, section 10,
<https://www.usbr.gov/tsc/techreferences/mands/wmm/chap08_10.html>.

Free-flow equation 8-3:

```text
Q = C * ha^n
```

`ha` is the measuring head in feet. `C` and `n` depend on throat width and
are **not** a single formula you can scale. The manual says different
sizes are not geometrically similar. A 12 ft flume is not three copies of
a 4 ft flume.

Table 8-6, transcribed into `tools/flow_from_level.py`:

| Throat | C | n |
| --- | --- | --- |
| 1 in | 0.338 | 1.55 |
| 2 in | 0.676 | 1.55 |
| 3 in | 0.992 | 1.55 |
| 6 in | 2.06 | 1.58 |
| 9 in | 3.07 | 1.53 |
| 1 ft | 3.95 | 1.55 |
| 2 ft | 8.00 | 1.55 |
| 3 ft | 12.00 | 1.57 |
| 4 ft | 16.00 | 1.58 |
| 5 ft | 20.00 | 1.59 |
| 6 ft | 24.00 | 1.59 |
| 7 ft | 28.00 | 1.60 |
| 8 ft | 32.00 | 1.61 |
| 10 ft | 39.38 | 1.60 |
| 12 ft | 46.75 | 1.60 |
| 15 ft | 57.81 | 1.60 |
| 20 ft | 76.25 | 1.60 |
| 25 ft | 94.69 | 1.60 |
| 30 ft | 113.13 | 1.60 |
| 40 ft | 150.00 | 1.60 |
| 50 ft | 186.88 | 1.60 |

Worked example: 1 ft throat, `ha = 0.5` ft → `Q = 1.349` ft³/s to three
decimals (`3.95 * 0.5^1.55`).

The section says a standard flume, built and operated as specified, can
measure free-flow discharge to within 3 to 5 percent, plus head-detection
error. The plain-text copy of the page mangled the plus-or-minus signs.
Read the original before you quote a tolerance on a decree.

The same section says free-flow discharge is not reduced until the
submergence ratio `hb / ha` exceeds:

| Throat | Submergence ratio where free flow ends |
| --- | --- |
| 1, 2, and 3 in | 50 percent |
| 6 and 9 in | 60 percent |
| 1 ft through 8 ft | 70 percent |

Larger throats continue on that page. Their limits were not transcribed,
so this repository will not compute a free-flow discharge for them once
you are near submergence. If you do not know `hb`, do not assume free flow.

The manual says designing a Parshall flume to operate submerged is no
longer considered good practice, because a long-throated flume can be
designed for high submergence with one head measurement. Submergence
corrections are not implemented here. A Montana flume is a Parshall with
the downstream section omitted; the manual says submergence corrections
cannot be applied to it, because `hb` was measured on the full flume. If
your structure is a Montana flume, use only the free-flow equation, and
only when you are sure it is not submerged.

Small Parshall sizes in the manual use 0.2 ft as a practical minimum head
because of measurement precision and surface tension. Stay above that
unless you have a reason written down from the manual's own table.

## From cubic feet per second to acre-feet and gallons

These conversions are definitions, applied to a discharge you already
trust. They do not add accuracy.

- 1 acre-foot = 43,560 cubic feet (one acre, one foot deep; an acre is
  43,560 square feet).
- 1 day = 86,400 seconds.
- So 1 ft³/s running for one day is `86400 / 43560 = 1.983` acre-feet,
  to three decimals (unrounded 1.983471...).
- 1 US gallon = 231 cubic inches, and 1 cubic foot = 1,728 cubic inches,
  so 1 cubic foot = `1728 / 231 = 7.481` US gallons to three decimals
  (unrounded 7.480519...).
- 1 acre-foot = `43560 * 1728 / 231 = 325,851` US gallons when rounded to
  the nearest gallon (unrounded 325,851.43).

`cfs_day_to_acre_feet` and `cubic_feet_to_us_gallons` in the Python module
use that arithmetic. A water right that defines its own acre-foot or its
own miner's inch is a local legal definition. This page does not convert
miner's inches, because the inch is not the same quantity in every state.

## What the node should sign

Sign **millimeters of head** (`source = level_head`, `unit = millimeters`).
Let the endpoint compute cubic feet per second with the throat or the crest
length you wrote down next to the public key. If someone later finds the
throat was mis-measured, the historical heads are still good and the flows
can be recomputed. A node that signs only `milli_cfs` has baked the rating
into the record.

Check the zero: with flow stopped, or against the staff gauge, the head
you compute should match the gauge within the sensor's stated accuracy.
Write that comparison on the install sheet. A sensor that reads 2 cm off
zero will be 2 cm off at every flow, and the V-notch example shows what
that does to `Q`.
