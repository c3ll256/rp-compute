from portcut import port_cut
width=param("case_width",76)
depth=param("case_depth",115)
deck=param("deck_height",18)
radius=param("outer_corner",7)
wall=param("wall_thickness",2)
base_t=param("removable_floor",1.8)
floor_drop=param("lower_shell_extra_depth",2.0)
floor_skin=base_t+param("lower_cover_extra_skin",.2)
floor_outer=-floor_drop
floor_top=floor_outer+floor_skin
seam=param("floor_seam",0.2)
front=param("screen_front_y",-5.05)
deck_edge=param("deck_edge_radius",1.2)
pod_span=width-2*deck_edge
pod_rear=depth/2-deck_edge
pod_corner=radius-deck_edge
def profile(inset):
    return RectangleRounded(width-2*inset,depth-2*inset,radius-inset)
# The rear wall rises to enclose the whole charging port. The front deck stays level.
rear_rim_rise=param("rear_rim_rise",4.4)
rim_gradient=rear_rim_rise/(pod_rear-front)
def rim_z(y):
    return deck+max(0,y-front)*rim_gradient
def below_rim(offset):
    ymin=-depth/2-2
    ymax=depth/2+2
    zmin=floor_outer-2
    section=Polygon((ymin,zmin),(ymax,zmin),(ymax,rim_z(ymax)+offset),
                    (front,deck+offset),(ymin,deck+offset),align=None)
    return Plane.YZ*extrude(section,width,both=True)
outer=Pos(0,0,floor_top+seam)*extrude(profile(0),rim_z(depth/2)+1-floor_top-seam)
outer=outer & below_rim(0)
outer=chamfer(outer.edges().group_by(Axis.Z)[0],0.7)
# A shallow rear lower edge keeps the internal PCB pocket hidden at the floor seam.
base_z=floor_top+seam
heel=Pos(0,0,base_z)*extrude(profile(0),.72)
heel=chamfer(heel.edges().group_by(Axis.Z)[0],.15)
rear_y=depth/2
transition=Polygon((rear_y-4,base_z+.71),(rear_y-1.4,base_z),(rear_y+1,base_z),(rear_y+1,base_z+.72),(rear_y-4,base_z+.72),align=None)
outer+=heel & (Plane.YZ*extrude(transition,width,both=True))
rim_edges=[edge for edge in outer.edges() if all(abs(v.Z-rim_z(v.Y))<0.001 for v in edge.vertices()) and not all(abs(v.Y-front)<0.001 for v in edge.vertices())]
outer=fillet(rim_edges,deck_edge)
void_start=floor_outer-.1
cavity=Pos(0,0,void_start)*extrude(profile(wall),rim_z(depth/2)-void_start)
body=outer-(cavity & below_rim(-wall))
mouth_d=pod_rear-front-2*wall
body-=Pos(0,front+wall+mouth_d/2,deck-wall-0.5)*extrude(RectangleRounded(pod_span-2*wall,mouth_d,pod_corner-wall),wall+rear_rim_rise+1)
# Board +Y points out through the rear panel.
host_x=param("rear_board_offset_x",0)
host_setback=param("rear_socket_setback",0.0)
host_y=depth/2-host_setback-17.05
host_top=param("right_host_top",16.25)
host_t=param("host_laminate_t",1.2)
lower_component_face=param("lower_component_face",3.39)
host_pose=Pos(host_x,0,lower_component_face+host_top-host_t)*Rot(0,180,0)
host_face_y=host_y+17.05
host_axis_z=lower_component_face+1.6
peripheral_x=host_x-9  # Both rear Type-C receptacles share the same horizontal datum.
upper_board_z=param("upper_board_seat",15.12)
io_z=upper_board_z+1.73
charge_recess=param("peripheral_face_setback",1.0)
charge_y=depth/2-charge_recess
board_tip=charge_y+.30
peripheral_tongue_w=param("peripheral_tongue_width",12.3)
# Both native mouths sit on the flat rear face. A blind pocket admits the board edge.
rear_face=depth/2
for x,kind in [(host_x-9,"usb_c"),(host_x+20.1,"mini_hdmi")]:
    body-=port_cut(kind,at=(x,rear_face,host_axis_z),facing="+Y",depth=wall+1,clearance=.50)
edge_stop=host_y+16+.25
body-=Pos(host_x,(edge_stop+host_y+11)/2,lower_component_face-host_t/2)*Box(65.55,edge_stop-host_y-11,host_t+.6)
charge_cut=port_cut("usb_c",at=(peripheral_x,rear_face,io_z),facing="+Y",depth=wall+2,clearance=.40)
body-=charge_cut
speaker_x=param("right_variant_speaker_x",16)
mic_x=param("right_variant_mic_x",-17)
audio_z=param("front_sound_center_height",8.7)
slot=param("speaker_slot_length",7.5)
for j in range(5):
    body-=Pos(speaker_x+(j-2)*2.2,-depth/2,audio_z)*Rot(90,0,0)*extrude(SlotOverall(slot,1.05,rotation=90),wall+1,both=True)

skin=param("touch_skin",0.48)
touch_y=param("touch_center_y",-30.9)
touch_land=Pos(0,touch_y,deck-skin)*extrude(RectangleRounded(44.5,41.5,1.5),-wall)
body-=touch_land
for j in range(4):
    vent_plane=Plane(origin=(-width/2,-23+j*4,9.1),x_dir=(0,-1,0),z_dir=(-1,0,0))
    body-=vent_plane*extrude(SlotOverall(7,1.5,rotation=90),wall+1,both=True)
# Right-side power region of the single custom baseboard, mechanical interface only.
from screwjoint import make_screw_joint_v1, BossSpecV1
board_t=param("power_board_thickness",1.0)
board_top=io_z-1.73  # GCT USB4105 p1: plug axis above seating plane.
board_bottom=board_top-board_t
# Side access. Centres reference the same underside as the stacking connector.
io_y=param("io_row_centre_y",20.45)
io_x=param("io_hole_array_x",-23.90)
io_pitch=param("io_pitch",2.54)
grove_y=param("grove_centre_y",19.35)
grove_x=param("grove_array_x",29.15)
io_w=param("dupont_opening_width",12.0)
io_h=param("dupont_opening_height",6.6)
gv_w=param("grove_opening_width",12.8)
gv_h=param("grove_opening_height",6.65)
edge_bevel=param("side_lead_in",0.43)
for sign,cy,cz,w,h in [(-1,io_y,board_bottom-2.5,io_w,io_h),(1,grove_y,board_bottom-2.6,gv_w,gv_h)]:
    face=Plane(origin=(sign*width/2,cy,cz),x_dir=(0,sign,0),z_dir=(sign,0,0))
    aperture=face*RectangleRounded(w,h,.86)
    throat=face.offset(-edge_bevel)*RectangleRounded(w,h,.86)
    lip=face.offset(.12)*RectangleRounded(w+2*(edge_bevel+.12),h+2*(edge_bevel+.12),.86+edge_bevel+.12)
    body-=extrude(aperture,-wall-1)+loft([throat,lip])
# Recessed index mark for the pair nearest the front, and discrete side pickup.
mic_side_y=param("mic_side_exit",11.6)
body-=Pos(-width/2,mic_side_y,12.78)*Rot(0,90,0)*Cylinder(.74,wall*3)
body-=Pos(-width/2,io_y-3.81,board_bottom+2.34)*Rot(0,90,0)*Cylinder(.64,.82)
# Two-wire mark on the Grove side
for dz in [-.72,.72]:
    pf=Plane(origin=(width/2+.02,grove_y-9,board_bottom-2.60+dz),x_dir=(0,1,0),z_dir=(1,0,0))
    body-=pf*extrude(SlotOverall(2.5,.68),-.40)
# Blind seating space beneath the peripheral socket. The bottom is open for assembly.
relief_start=rear_face-wall-.3
relief_end=board_tip+.20
body-=Pos(peripheral_x,(relief_start+relief_end)/2,(board_bottom+board_top)/2)*Box(peripheral_tongue_w+.6,relief_end-relief_start,board_t+.40)
# Concealed bottom cover screws pass through the removable floor.
floor_blank=Pos(0,0,floor_outer)*extrude(profile(0.55),floor_skin)
rear_lid_x=param("rear_floor_screw_x",34.8)
rear_lid_y=param("rear_floor_screw_y",49.0)
lid_fix=[(-4.7,-54.3),(-29,-54.3),(-rear_lid_x,rear_lid_y),(rear_lid_x,rear_lid_y)]
lid_cuts=[]
floor_engagement=[]
for i,(x,y) in enumerate(lid_fix):
    if i<2:
        inner_y=-depth/2+wall
        post=Pos(x,(y+inner_y)/2,floor_top+3.0)*Box(5.8,abs(inner_y-y)+4.7,6)
    else:
        side=1 if x>0 else -1
        inner_x=side*(width/2-.85)
        post=Pos(x,y,floor_top)*extrude(Circle(2.05),6)
        post+=Pos((x+inner_x)/2,y,floor_top+3.0)*Box(abs(inner_x-x),4.1,6)
    post=post & Pos(0,0,floor_top)*extrude(profile(0),deck-floor_top)
    # Use the receiver core below the integral 0.65 mm collar for the joint calculation.
    core=split(post,bisect_by=Plane.XY.offset(floor_top+0.65),keep=Keep.TOP)
    joint=make_screw_joint_v1(size="M2",at=Pos(x,y,floor_outer)*Rot(180,0,0),through=[(floor_blank,floor_skin)],available_depth=core.bounding_box().size.Z,seat="countersink",lengths=[6],engage_depth=6-floor_skin,termination="blind",strategy="self_forming",material="PLA",boss=BossSpecV1(extend_to=0.65),label="floor")
    body=body+(post-joint.engage_cuts)
    floor_engagement.append(joint.engage_cuts)
    lid_cuts.append(joint.through_cuts[0])
    publish("floor_screw_"+str(i+1),joint.hardware,"底盖沉头螺丝",material="stainless_steel",role="fastener")
for cut in floor_engagement[2:]:
    body-=cut
# Clearance below the screen pod for the native flex at its first bend.
tail_relief_w=param("tail_entry_width",9)
tail_relief_d=param("tail_entry_depth",1.05)
body-=Pos(0,front+wall-tail_relief_d/2+.15,deck-wall/2)*Box(tail_relief_w,tail_relief_d+.30,wall+1)
# Rear exterior is continuous. The socket and laminate slide behind it from below.
socket_relief_end=charge_y+.20
socket_relief_top=board_top+3.31+.55
socket_relief_bottom=board_top-.12
socket_start=charge_y-7.35-.30
body-=Pos(peripheral_x,(socket_start+socket_relief_end)/2,(socket_relief_bottom+socket_relief_top)/2)*Box(10.1,socket_relief_end-socket_start,socket_relief_top-socket_relief_bottom)
# Raised rear-panel symbols.
icon_relief=param("rear_port_relief",.40)
icon_scale=param("rear_icon_scale",1.0)
stem=Rectangle(4.8,.58)
upper_branch=Polygon((-1.54,-.10),(-.58,.98),(.28,.98),(.28,1.56),(-.83,1.56),(-2.18,.07),align=None)
lower_branch=Polygon((-.88,-.09),(.40,-1.53),(1.40,-1.53),(1.40,-.95),(.67,-.95),(-.28,.08),align=None)
arrow=Polygon((1.93,-.83),(3.28,0),(1.93,.83),align=None)
usb=stem+upper_branch+lower_branch+arrow
usb+=Pos(-2.42,0)*Circle(.65)
usb+=Pos(.32,1.27)*Circle(.49)
usb+=Pos(1.37,-1.24)*Rectangle(.94,.94)
assert len(usb.faces())==1 and usb.faces()[0].normal_at().Z>0
bolt=Polygon((.95,2.03),(-1.28,-.22),(-.23,-.22),(-.79,-1.98),(1.44,.50),(.36,.50),align=None)
monitor=RectangleRounded(4.7,2.85,.35)-RectangleRounded(3.55,1.75,.18)
monitor+=Pos(0,-1.72)*Rectangle(.7,.85)
monitor+=Pos(0,-2.12)*Rectangle(2.35,.48)
for symbol,x,z in [(usb,peripheral_x+10,host_axis_z),(monitor,peripheral_x+16.4,host_axis_z),(bolt,peripheral_x+10,io_z-2.0),(scale(monitor,by=.82),host_x+31.1,host_axis_z)]:
    mark=extrude(scale(symbol,by=icon_scale),icon_relief+.08)
    mark=chamfer(mark.edges().group_by(Axis.Z)[-1],.09)
    rear_plane=Plane(origin=(x,rear_face-.08,z),x_dir=(-1,0,0),z_dir=(0,1,0))
    body+=rear_plane*mark
body.color=srgb("#ebe7dd")
publish("upper",body,"暖白触控上壳",material="pla",process="fdm",print_up="-z")