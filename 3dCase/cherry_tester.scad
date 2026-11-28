include <Lib/cherryVoid.scad>

difference() {
    cube([20, 19, 3], center=false);

    translate([10, 10, 0])
    cherry_switch_void();
}
