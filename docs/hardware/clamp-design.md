# Clamp design

The clamp is a hood that clips over a meter dial or totalizer and holds a
small camera above the glass. It does not replace the register, and it
does not need a hole drilled in the meter. A person standing at the meter
can still read the dial through a slot.

The OpenSCAD file [clamp.scad](clamp.scad) is a parametric starter. Default
dimensions are a clearance guess. **No meter was test-fit, and no part was
printed for this repository.** Print a short section of the ring, try it
on the housing, and change the numbers at the top of the file.

## What the hood has to do

- Grip the housing without tools left behind in the meter body. The
  starter uses a split ring and two lugs. A zip tie or an M4 screw across
  the lugs supplies the closing force, so the plastic itself is not the
  spring.
- Keep the lens at a chosen distance from the glass. Close-up focus is a
  lens adjustment, not a software setting. On a typical ESP32-CAM the lens
  is threaded; the AI-on-the-edge-device documentation walks through
  focusing an OV2640 on a dial. Do that on the bench, with the same
  standoff you plan to print, before you close the hood.
- Shade the glass. Direct sun washes the digits out. The skirt is a light
  shield with one viewing slot, facing the opening, so a manual read still
  works.
- Let water leave. The cable cut is at the lower edge of the skirt. Do not
  add a sealed hole on the top face that can hold a puddle over the lens.
- Make an opened lid obvious. The lid switch in the bill of materials
  (SS-5GL, or any SPDT lever you actually fit) should change state when the
  hood is lifted. The firmware stub treats that as a latched flag. Where
  the plunger bears on the printed part is a detail to add after the first
  print. The starter has no switch boss. **Switch fit is unverified.**
- Survive sun and a closed box. PLA often softens in a hot enclosure in
  full sun. Prefer a filament the manufacturer rates for outdoors, such as
  ASA or PETG, and use that datasheet for temperature and UV. This file
  does not set a nozzle temperature or a glass-transition number.

## Parameters

All units in the file are millimeters.

| Name | Default | Meaning |
| --- | --- | --- |
| `body_od` | 90 | Outside diameter the ring grips. Measure the metal, not the glass. |
| `grip_height` | 16 | How tall the ring is. |
| `gap_deg` | 70 | Opening angle so the ring can spread onto the housing. |
| `standoff` | 45 | Distance from the lens plane area to the dial. Refocus for this. |
| `hood_id` | 76 | Inside diameter at the top of the light shield. The bottom of the shield matches the clip bore and tapers to this diameter. |
| `view_slot` | 28 | Width of the slot you look through. |
| `board_length` | 42 | Camera pocket length. Clearance, not a measured board. |
| `board_width` | 29 | Camera pocket width. |
| `board_thickness` | 8 | Pocket depth above the lid. |
| `lens_hole` | 10 | Hole in front of the lens. |
| `wall` | 2.6 | Printed wall. |
| `lug_hole` | 4.4 | Zip-tie or M4 clearance. |
| `cable_d` | 5 | Cable exit. |

The pocket defaults are larger than a bare Seeed XIAO ESP32S3 Sense
(21 × 17.8 mm on the product page) and are in the neighborhood of an
ESP32-CAM outline. Tinytronics lists one ESP32-CAM at 40 × 27 × 12 mm
including headers and without the camera. **A printed fit on either board
is unverified.** Change `board_length`, `board_width`, and
`board_thickness` to the board in your hand, with a millimeter or two of
clearance, before a full print.

## How to print a trial

1. Measure the housing diameter and set `body_od`. If the register is a
   bowl rather than a cylinder, this ring is the wrong shape and the file
   needs a different grip. Say so in an issue, with dimensions and no
   location.
2. Render `clamp.scad` in OpenSCAD. The file is one solid group: ring,
   lugs, shield, pocket.
3. Print only the ring and the lugs first, in the filament you will use
   outdoors. The ring's inner diameter is `body_od + 0.8` mm, a small
   clearance that may be tight or loose depending on your printer.
   **That 0.8 mm is a starting clearance, not a measured shrink factor.**
4. When the ring clips on and comes off by hand with the fastener removed,
   print the full hood.
5. Focus the lens at `standoff` on a sample dial under sun and under the
   hood. If the digits are soft, change `standoff` or the lens, then
   reprint. Do not chase focus by stacking tape on a meter you do not want
   to mark.

## What the starter does not model

Gasket grooves, a hinged door, a battery tray, a drip shield over the
cable, and a tamper-switch pad are left out so the first file stays
printable and obvious. Add them as separate parameters when a trial ring
fits. Heat-set inserts are a better thread than a screw into bare plastic
if you go past the zip tie; insert choice is **unverified** here.

The file is CC-BY-4.0, like the rest of the hardware notes. Keep the
SPDX line when you share a modified script, and note that you changed it.
