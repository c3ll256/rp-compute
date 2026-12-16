b=part("body")
span=param("heatsink_square",14)
height=param("heatsink_height",6.5)
base=param("base_thickness",2)
pad=param("thermal_tape_thickness",0.25)
pitch=param("estimated_pin_pitch",3.6)
diam=param("estimated_pin_diameter",1.6)
cx=-5.8
cy=b.host_y+3
z=b.host_top-b.host_t-1.5
tape=Pos(cx,cy,z-pad/2)*Box(span,span,pad)
cooler=Pos(cx,cy,z-pad-base/2)*Box(span,span,base)
for row in range(4):
    for col in range(4):
        cooler+=Pos(cx+(col-1.5)*pitch,cy+(row-1.5)*pitch,z-pad-base-(height-base)/2)*Cylinder(diam/2,height-base)
cooler.color=srgb("#454849")
tape.color=srgb("#cfdbdb")
publish("cooler",b.host_pose*cooler,"Fischer ICK S 14 × 14 × 6.5 占位",role="reference")
publish("thermal_tape",b.host_pose*tape,"3M 8810 导热双面胶",role="reference")