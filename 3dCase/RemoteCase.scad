$fn=32;

// include <Lib/cherryVoid.scad>
// translate([0, 21, 0])
// import("Lib/key_switch_tester_2x2.stl", convexity=10);

translate([0, 0, -5])
union() {
    difference() {
        main_case();
        translate([110, 30, 3])
        led_hole();
        translate([3.5, 30, 11])
        heat_insert_m2_l3_od3();
        translate([3.5, 10, 11])
        heat_insert_m2_l3_od3();
        translate([106, 20, 11])
        #heat_insert_m2_l3_od3();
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
    cylinder(d=2.51, h=20, center=true);
}

module main_case() {
        difference() {
        cube([110, 39, 20], center=false);
        translate([7, 2, 3])
        cube([96, 35, 21], center=false);
    }
}

module heat_insert_m2_l3_od3() {
    translate([0, 0, 5])
    cylinder(d=1.9, h=10, center=true);
}