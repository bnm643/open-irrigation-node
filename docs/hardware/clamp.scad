// SPDX-License-Identifier: CC-BY-4.0
// Open Irrigation Node — parametric clip-on hood for a meter dial.
// Starter geometry only. No meter was test-fit. Change the numbers,
// print a short trial of the grip, and expect to revise it.
//
// The hood sits above the dial. A person can still see the dial through
// the viewing slot. A zip tie or an M4 screw across the lugs closes the clip.
// The camera pocket is a clearance box, not a measured board outline.

/* [Meter] */
body_od = 90;        // outside diameter the clip grips, mm
grip_height = 16;    // height of the clip ring, mm
gap_deg = 70;        // opening so the clip can spread onto the housing

/* [Hood] */
standoff = 45;       // lens-to-dial distance, mm. Refocus the lens for this.
hood_id = 76;        // inside diameter at the top of the shield, mm
view_slot = 28;      // width of the slot a person reads the dial through, mm

/* [Camera pocket] */
board_length = 42;   // clearance, mm. Not a measured ESP32-CAM outline.
board_width = 29;
board_thickness = 8;
lens_hole = 10;

/* [Walls and hardware] */
wall = 2.6;
lug_hole = 4.4;      // zip tie or M4 clearance
cable_d = 5;

$fn = 64;

outer_d = body_od + 2 * wall;
inner_d = body_od + 0.8;

module clip_ring() {
    difference() {
        cylinder(h = grip_height, d = outer_d);
        translate([0, 0, -1])
            cylinder(h = grip_height + 2, d = inner_d);
        // A triangular slice removes the thin wall across gap_deg.
        translate([0, 0, -1])
            linear_extrude(grip_height + 2)
                polygon([
                    [0, 0],
                    [outer_d * cos(-gap_deg / 2), outer_d * sin(-gap_deg / 2)],
                    [outer_d * cos(gap_deg / 2), outer_d * sin(gap_deg / 2)]
                ]);
    }
}

// Lugs sit on the rim beside the opening, not across the dial.
module lug() {
    translate([body_od / 2 + wall / 2, 0, 0])
        difference() {
            cylinder(h = grip_height, d = lug_hole + 8);
            translate([0, 0, -1])
                cylinder(h = grip_height + 2, d = lug_hole);
        }
}

module shield() {
    // Overlap the ring and the lid by a fraction of a millimeter so the
    // union is one solid. Faces that only touch can stay as two volumes.
    skirt_h = standoff - grip_height + 0.4;
    translate([0, 0, grip_height - 0.2])
        difference() {
            cylinder(h = skirt_h, d = outer_d);
            // Taper the bore toward hood_id so the top shades the glass.
            translate([0, 0, -1])
                cylinder(h = skirt_h + 2, d1 = inner_d, d2 = hood_id);
            // Slot through the wall so a person can read the dial.
            translate([inner_d / 2 - 1, -view_slot / 2, skirt_h * 0.25])
                cube([wall + 6, view_slot, skirt_h * 0.5]);
            // Cable leaves through the lower edge of the skirt.
            translate([-outer_d / 2 - 1, -cable_d / 2, 1])
                cube([wall + 6, cable_d, cable_d]);
        }
    translate([0, 0, standoff - 0.2])
        difference() {
            cylinder(h = wall + 0.2, d = outer_d);
            translate([0, 0, -1])
                cylinder(h = wall + 2, d = lens_hole);
        }
}

module camera_pocket() {
    translate([-board_length / 2 - wall, -board_width / 2 - wall, standoff + wall - 0.2])
        difference() {
            cube([board_length + 2 * wall, board_width + 2 * wall, board_thickness + wall]);
            translate([wall, wall, wall])
                cube([board_length, board_width, board_thickness + 1]);
            translate([
                wall + board_length / 2,
                wall + board_width / 2,
                -1
            ])
                cylinder(h = wall + 2, d = lens_hole);
        }
}

clip_ring();
rotate([0, 0, gap_deg / 2 + 10]) lug();
rotate([0, 0, -gap_deg / 2 - 10]) lug();
shield();
camera_pocket();
