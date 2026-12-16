v=part("visor")
g=part("lcd")
depth=param("ring_depth",41.45)
width=param("ring_width",67.8)
t=param("retainer_thickness",1.3)
slot=param("flex_relief",15)
land=param("land_width",1.8)
bond=param("bond_line",.1)
level=-v.lip-2*g.gap-g.t
seat=Pos(0,-1.20)*RectangleRounded(width,depth,6.1)-RectangleRounded(59.8,36.2,2.4)-Pos(0,-23)*Rectangle(slot,10)
ring=Pos(0,0,level)*extrude(seat,-t)
for side in [-1,1]:
    pad=Pos(side*(width/2-land/2),-.8,level)
    ring+=pad*extrude(RectangleRounded(land,31,.65),-level-v.rim-bond)
ring=v.facepose*ring
ring.color=srgb("#ede8de")
publish("retainer",ring,"背压框 · 两侧限高粘接",process="fdm",print_up=(0,-.42261826,.90630779),material="pla")