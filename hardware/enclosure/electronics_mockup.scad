// SPDX-License-Identifier: GPL-3.0-or-later
// OpenVO2 v0.5 – unpowered electronics fit-check mockup; NOT a finished case.
// Dimensions in mm. No battery, gas path, mask or powered closed enclosure.
// Export with: openscad -D 'part="tray"' -o tray.stl electronics_mockup.scad
part = "tray"; // tray | base | lid
$fn = 24;
box_l=165; box_w=110; box_h=48;
wall=3; floor_h=3; corner=5;
tray_l=box_l-32; tray_w=box_w-32; tray_h=3;
tray_z=8; lid_h=3;
clearance_d=3.6;
post_d=10;
lid_edge=9;
tray_edge=6;
slot_length=12;
slot_width=3.6;
assert(box_l >= 140 && box_w >= 95 && box_h >= 35,"mockup must retain mounting clearances");
assert(wall>=2.5 && floor_h>=2.5 && tray_h>=2.5,"minimum chosen model wall/base thickness");
assert(tray_z > floor_h && lid_h>=2.5,"invalid tray/lid dimensions");
module rounded_rectangle(l,w,r) {
    hull() for(x=[-l/2+r,l/2-r],y=[-w/2+r,w/2-r])
        translate([x,y]) circle(r=r);
}
module corner_set(l,w,e) {
    for(x=[-l/2+e,l/2-e],y=[-w/2+e,w/2-e])
        translate([x,y,0]) children();
}
module through_hole(h) {translate([0,0,-0.1]) cylinder(d=clearance_d,h=h+0.2);}
module slot(h) {
    translate([0,0,-0.1]) hull()
        for(x=[-(slot_length-slot_width)/2,(slot_length-slot_width)/2])
            translate([x,0,0]) cylinder(d=slot_width,h=h+0.2);
}
module tray() {
    difference() {
        linear_extrude(tray_h) rounded_rectangle(tray_l,tray_w,3);
        corner_set(tray_l,tray_w,tray_edge) through_hole(tray_h);
        // Generic slots, NOT model-specific PCB mounting holes.
        for(x=[-42,-21,0,21,42],y=[-24,-8,8,24])
            translate([x,y,0]) slot(tray_h);
    }
}
module base() {
    difference() {
        union(){
            difference(){
                linear_extrude(box_h) rounded_rectangle(box_l,box_w,corner);
                translate([0,0,floor_h]) linear_extrude(box_h-floor_h+0.1)
                    rounded_rectangle(box_l-2*wall,box_w-2*wall,max(1,corner-wall));
            }
            // Four full-height lid posts; through bolts only for unpowered fit checks.
            corner_set(box_l,box_w,lid_edge) cylinder(d=post_d,h=box_h);
            // Tray resting plane; matching through holes for removable fasteners.
            corner_set(tray_l,tray_w,tray_edge) cylinder(d=post_d,h=tray_z);
        }
        corner_set(box_l,box_w,lid_edge) through_hole(box_h);
        corner_set(tray_l,tray_w,tray_edge) through_hole(tray_z);
    }
}
module lid() {
    difference(){
        linear_extrude(lid_h) rounded_rectangle(box_l,box_w,corner);
        corner_set(box_l,box_w,lid_edge) through_hole(lid_h);
    }
}
if(part=="tray") tray();
else if(part=="base") base();
else if(part=="lid") lid();
else assert(false,"part must be tray, base or lid");
