b=part("deck")
length=param("pi_length",65)
width=param("pi_width",30)
t=param("pi_thickness_assumed",1.6)
mount=param("mount_diameter",2.75)
cy=b.pi_cy
z=b.pi_z
card=Pos(0,cy,0)*b.rr(length,width,3,z-t,t)
for x in (-29,29):
    for y in (-11.5,11.5):
        card-=Pos(x,y+cy,z)*Cylinder(mount/2,t*3)
plated=param("gpio_bore",.96)
bore=[Pos((i-9.5)*2.54,cy-11.5+sg*1.27,z-t/2)*Cylinder(plated/2,t+2) for i in range(20) for sg in [-1,1]]
card=card.cut(*bore)
card.color=srgb("#276653")
publish("pi_board",card,"Zero 2 W 板形与孔位",role="reference")
pads=Compound(children=[Pos((i-9.5)*2.54,cy-11.5+side*1.27,z)*extrude(Circle(.85)-Circle(plated/2),.07) for i in range(20) for side in (-1,1)])
pads.color=srgb("#d9ac57")
publish("gpio",pads,"低位连接区示意",role="reference",material="brass")