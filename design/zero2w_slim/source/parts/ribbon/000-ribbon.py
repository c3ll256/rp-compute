from math import radians,cos,sin,pi
p=part("visor")
b=part("deck")
length=param("active_flex_length",13.7)
width=param("native_tail_width",5.5)
thick=param("native_tail_nominal_thickness",.30)
tip_y=part("carrier").lz-2.55+param("socket_insertion_depth",2.7)
slot_z=b.pcb_z+1.25
root=(p.facepose*Pos(0,-23.18,-2.51)).position
t=radians(180+p.angle)
arc=2*pi-t
a=cos(t)-1
c=sin(t)
coef=-sin(t)-arc
rhs_y=tip_y-root.Y-length
rhs_z=slot_z-root.Z
det=a*a-coef*c
lead=(rhs_y*a-coef*rhs_z)/det
radius=(a*rhs_z-c*rhs_y)/det
assert lead>=.8 and radius-thick/2>=.45 and lead+arc*radius<=6
stations=[(root.Y,root.Z,cos(t),sin(t))]
start_y=root.Y+lead*cos(t)
start_z=root.Z+lead*sin(t)
for i in range(41):
    ang=t+arc*i/40
    stations.append((start_y+radius*(sin(ang)-sin(t)),start_z+radius*(cos(t)-cos(ang)),cos(ang),sin(ang)))
stations.append((part("carrier").lz-2.55,slot_z,1,0))
high=[(y-dz*thick/2,z+dy*thick/2) for y,z,dy,dz in stations]
low=[(y+dz*thick/2,z-dy*thick/2) for y,z,dy,dz in stations]
# The first 0.8 mm has an 8.64 mm shoulder. Slot insertion is analytical only.
tail=extrude(Plane.YZ*Polygon(*(high+list(reversed(low))),align=None),amount=width/2,both=True)
shoulder=param("shoulder_width",8.74)
tail+=p.facepose*Pos(0,-23.58,-2.51)*Box(shoulder,.8,thick)
tail.color=srgb("#ca9551")
publish("flex",tail,"原生屏线至插口",role="reference")