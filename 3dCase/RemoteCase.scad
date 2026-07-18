$fn=32;

translate([0, 21, 0])
import("Lib/key_switch_tester_2x2.stl", convexity=10);

translate([22, 0, -5])
union() {
    difference() {
        main_case();
        translate([100, 30, 3])
        led_hole();
    }
    battery_place();
    translate([62, 0, 0])
    rpzero_case();
}
module battery_place() {
    difference() {
        cube([64, 39, 10], center=false);
        translate([2, 2, 0])
        cube([60, 35, 28], center=false);
    }
}

module rpzero_case() {
    difference() {
        cube([34, 24, 10], center=false);
        translate([2, 2, 0])
        cube([30, 20, 28], center=false);
    }
}

module led_hole() {
    translate([0, 0, 5])
    rotate([0, 90, 0])
    cylinder(d=2.51, h=10, center=true);
}

module main_case() {
        difference() {
        cube([100, 39, 20], center=false);
        translate([2, 2, 3])
        cube([96, 35, 21], center=false);
    }
}