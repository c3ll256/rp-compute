w=param("width",76)
d=param("depth",115)
h=param("deck_height",14)
cr=param("corner_radius",7)
wall=param("wall",1.7)
lid=param("base_height",1.65)
reveal=param("seam_height",0.32)
z0=lid+reveal
face_y=param("hood_front",-5.05)
edge=param("edge_round",1.2)
ivory="#ebe7dd"
def rr(x,y,r,z,t):
    return Pos(0,0,z)*extrude(RectangleRounded(x,y,r),t)
s=rr(w,d,cr,z0,h-z0)
s=fillet(s.edges().group_by(Axis.Z)[-1],edge)
s=chamfer(s.edges().group_by(Axis.Z)[0],.38)
s-=rr(w-2*wall,d-2*wall,cr-wall,z0-1,h-wall-z0+1)
tx=param("touch_width",44.6)
ty=param("touch_depth",41.6)
skin=param("touch_cover",.9)
tcy=param("touch_centre",-29)
s-=Pos(0,tcy,0)*rr(tx,ty,1.3,h-wall-.2,wall+.2-skin)
# Rear edge. RP-008358-DS, ports facing +Y
xhd=65/2-12.4
xusb=65/2-41.4
charge=param("charge_x",4)
from portcut import port_cut
pi_z=param("pi_top_nominal",5.45)
pi_cy=param("pi_rear_datum",40.6)
hd_z=pi_z+param("mini_height",2.05)
data_z=pi_z+param("otg_height",1.4)
pcb_z=param("carrier_top",11.12)
pcb_t=param("board_thickness",1.0)
low=pcb_z-pcb_t
cz=low-1.70
dc_front=param("dc_mouth",57.25)
for kind,x,z,gap in [("mini_hdmi",xhd,hd_z,.88),("micro_usb",xusb,data_z,.57),("usb_c",charge,cz,.52)]:
    s-=port_cut(kind,at=(x,d/2,z),facing="+Y",depth=wall+1,clearance=gap)
    s-=port_cut(kind,at=(x,d/2,z),facing="+Y",depth=.68 if kind!="usb_c" else .33,clearance=gap+(.28 if kind=="mini_hdmi" else .59))
relief=param("power_inset",.56)
s-=Pos(charge,d/2+.1,cz)*Rot(90,0,0)*extrude(RectangleRounded(13.25,7.4,1.15),relief+.1)
# Blind relief behind the sealed power inlet.
s-=port_cut("micro_usb",at=(-21.5,d/2-wall,data_z),facing="-Y",depth=.74,clearance=.55)
io_y=param("expansion_position",8.8)
io_z=low-2.55
def side(x,y,z,a,b,t):
    return Pos(x,y,z)*Rot(0,90,0)*extrude(RectangleRounded(b,a,1.05),t,both=True)
for sign,ow in [(-1,12.3),(1,13.35)]:
    s-=side(sign*w/2,io_y,io_z,ow,6.9,wall+1)
    s-=side(sign*w/2,io_y,io_z,ow+.9,7.7,.44)
s-=Pos(-w/2,io_y-10,io_z)*Rot(0,90,0)*Cylinder(.78,wall*3)
spkx=param("acoustic_center",15.5)
sl=param("grille_length",6.15)
for i in range(-2,3):
    s-=Pos(spkx+2.25*i,-d/2,7.75)*Rot(90,0,0)*extrude(SlotOverall(sl,1.08,rotation=90),wall+1,both=True)
s-=Pos(0,25,0)*rr(w-9,53.5,4,h-wall-1,wall+2)
s-=Pos(0,.55,0)*rr(14,8.1,1.3,h-wall-1,wall+2)
# Extend the touch recess locally to meet the connector bed without a thin ridge
s-=Pos(-20.15,-8.25,h-wall-.2)*rr(4.1,2.65,.5,0,wall+.2-skin)
tp_skin=param("flex_socket_skin",.68)
# Retain the socket ledge and thin only the flat, bed-supported patch over the latch.
socket_x=param("flex_center_x",-23.7)
s-=Pos(socket_x,-2.95,11.8)*rr(10.75,9.6,1.2,0,h-tp_skin-11.8)
latch_skin=param("latch_roof",.45)
s-=Pos(socket_x,-3.72,11.8)*rr(7.36,7.94,.58,0,h-latch_skin-11.8)
# Side-hugging screw towers and flush underside screws
from screwjoint import make_screw_joint_v1, BossSpecV1
seat_depth=param("spk_recess",.74)
s-=Pos(spkx,-53.92,h-wall-.1)*rr(16.25,3.7,.5,0,seat_depth+.1)
lidfix=[(-27,-52.9),(27,-52.9),(-34.8,43),(34.8,43)]
blank=rr(w-1.06,d-1.06,cr-.53,0,z0)
lidholes=[]
for i,(x,y) in enumerate(lidfix):
    if i<2:
        post=Pos(x,y-.46,z0+3.45)*Box(5.7,6.5,6.9)
    else:
        sg=1 if x>0 else -1
        post=Pos(x,y,z0)*extrude(Circle(2.02),6.9)
        post+=Pos(x+sg*1.1,y,z0+3.45)*Box(2.35,4.04,6.9)
    j=make_screw_joint_v1(size="M2",at=Pos(x,y,0)*Rot(180,0,0),through=[(blank,z0)],into=post,seat="countersink",lengths=[6],engage_depth=6-z0,termination="blind",strategy="self_forming",material="PLA",boss="none",label="cover")
    s=(s+post)-j.engage_cuts
    lidholes.append(j.through_cuts[0])
    publish("lid_screw"+str(i+1),j.hardware,"底盖沉头螺丝",role="fastener",material="steel")
# Keep the perimeter hard stop flush. The two tape beds sit under the hood walls.
bond_x=param("hood_tape_offset",35.92)
bond_l=param("hood_tape_length",40)
bond_d=param("hood_tape_depth",.10)
bond_w=param("hood_tape_width",1.3)
for sign in [-1,1]:
    s-=Pos(sign*bond_x,25.5,h)*Box(bond_w+.27,bond_l+1,2*bond_d)
s.color=srgb(ivory)
publish("shell",s,"一体触控前台",process="fdm",print_up="-z",material="pla")