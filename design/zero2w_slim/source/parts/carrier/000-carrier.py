b=part("deck")
w=param("board_width",67)
d=param("board_depth",30)
y=param("board_position",8.5)
sw=param("tongue_width",14)
end=param("tongue_end",55.55)
gpio_half=param("gpio_half",26.1)
fy=b.pi_cy-11.5
front=y-d/2
back=y+d/2
z=b.low
x=b.charge
edge=fy+param("spine_depth",6.5)
outline=[(-w/2,front),(w/2,front),(w/2,back),(gpio_half,back),(gpio_half,edge),(x+sw/2,edge),(x+sw/2,end),(x-sw/2,end),(x-sw/2,edge),(-gpio_half,edge),(-gpio_half,back),(-w/2,back)]
sk=Polygon(*outline,align=None)
sk=fillet(sk.vertices(),1.0)
pcb=Pos(0,0,z)*extrude(sk,b.pcb_t)
dcy=param("usb_anchor",53.02)+1.1055
lh=param("header_housing_x",-29.35)
gr=param("grove_housing_x",30.6)
lz=param("screen_connector_y",7.75)
holes=[]
for side in [-1,1]:
    for n in range(20):
        if n==6: continue
        holes.append(Pos((n-9.5)*2.54,fy+side*1.27,z)*Cylinder(.52,4))
    for k in range(4):
        holes.append(Pos(lh+4.88+1.27*side,b.io_y+(k-1.5)*2.54,z)*Cylinder(.51,4))
    for off,l in [(-.0305,1.4),(-4.1805,1.7)]:
        holes.append(Pos(x+side*4.32,dcy+off,z)*extrude(SlotOverall(l,.6,rotation=90),2,both=True))
    holes.append(Pos(x+side*2.89,dcy-3.6805,z)*Cylinder(.325,4))
fixes=[(-19,1.6),(19,1.6),(-30,20),(30,20)]
for hx,hy in fixes:
    holes.append(Pos(hx,hy,z)*Cylinder(1.23,4))
for x1,y1,dx,dia in [(-2.3,-3.45,4.6,1.15),(-9.6,-3.9,3.6,.6),(11,-3.6,3.6,.6),(27.45,-2,3.6,.6)]:
    for x2 in [x1,x1+dx]:
        holes.append(Pos(x2,y1,z)*Cylinder(dia/2,4))
holes.append(Pos(-31,-1.2,z)*Cylinder(.275,4))
pcb=pcb.cut(*holes)
pcb.color=srgb("#25564a")
publish("ctrl",pcb,"Slim 专用基板试配轮廓",role="reference")