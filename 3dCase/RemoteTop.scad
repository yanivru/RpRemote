
include <Lib/cherryVoid.scad>

// import("Lib/key_switch_tester_2x2.stl", convexity=10);

difference() {
    cube([110, 39, 2], center=false);

    translate([93, 20, 0])
    cherry_switch_void();

    translate([75, 10, 0])
    cherry_switch_void();

    translate([75, 27, 0])
    cherry_switch_void();

    translate([3.5, 30, -1])
    heat_insert_m2_l3_od3();
    translate([3.5, 10, -1])
    heat_insert_m2_l3_od3();
    translate([106, 20, -1])
    heat_insert_m2_l3_od3();
}

module heat_insert_m2_l3_od3() {
    translate([0, 0, 5])
    cylinder(d=1.9, h=10, center=true);
}   