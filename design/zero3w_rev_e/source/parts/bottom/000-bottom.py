b=part("body")
inset=param("base_inset",0.55)
base=Pos(0,0,b.floor_outer)*extrude(RectangleRounded(b.width-2*inset,b.depth-2*inset,b.radius-inset),b.floor_skin)
base=chamfer(base.edges().group_by(Axis.Z)[0],0.6)
pack_w=param("whole_pack_width",35)
pack_l=param("whole_pack_length",66)
pack_h=param("whole_pack_height",10)
pack_x=param("right_pack_center_x",2.4)
pack_y=param("pack_center_y",-27.1)
pad=param("removable_adhesive_stack",0.8)
side_clear=param("guide_clearance",0.6)
rib=param("guide_width",1.1)
rail_h=param("guide_rise",1)
def stop(x,y,w,l,h):
    return Pos(x,y,b.floor_top-0.12)*extrude(RectangleRounded(w,l,min(w,l)*0.44),h+0.12)
# The battery lies across the front, between the two PCB islands.
for sign in (-1,1):
    for dx in ((-23,0) if sign<0 else (-23,23)):
        base+=stop(pack_x+dx,pack_y+sign*(pack_w/2+.65+.50),6,1.0,1.05)
base+=stop(pack_x-pack_l/2-.95,pack_y,0.8,12,1.05)
joint_x=param("crosswise_xt30_x",20)
joint_y=param("crosswise_xt30_y",-48.85)
# Split the two guide rails at the speaker, leaving the harness wire exits open.
base+=stop(joint_x,-45.18,14,.66,2.7)
base+=stop(joint_x+8.1,-52.60,4.7,.70,2.7)
for cut in b.lid_cuts:
    base=base-cut
# Battery tape and harness guides reference the inner surface of the new cover.
pack_well=0
# The upper board lands on two floor pillars and two removable inter-board rails.
from screwjoint import make_screw_joint_v1, BossSpecV1
upper_front=[(-32.2,3.5),(30,2.5)]
front_radius=param("pcb_pillar_radius",2.55)
for i,(x,y) in enumerate(upper_front):
    h=b.board_bottom-b.floor_top
    pillar=Pos(x,y,b.floor_top-.08)*Cylinder(front_radius,h+.08,align=(Align.CENTER,Align.CENTER,Align.MIN))
    pillar+=Pos(x,y,b.floor_top-.08)*Cone(front_radius+1.1,front_radius,2.2,align=(Align.CENTER,Align.CENTER,Align.MIN))
    upper_pad=Pos(x,y,b.board_bottom)*extrude(Circle(3),b.board_t)
    # Use the receiver core below the integral 0.65 mm collar for the joint calculation.
    core=split(pillar,bisect_by=Plane.XY.offset(b.board_bottom-0.65),keep=Keep.BOTTOM)
    joint=make_screw_joint_v1(size="M2",at=Pos(x,y,b.board_top),through=[(upper_pad,b.board_t)],available_depth=core.bounding_box().size.Z,seat="surface",head="pan",strategy="self_forming",lengths=[4],engage_depth=3,termination="blind",material="PLA",boss=BossSpecV1(extend_to=0.65),label="upper_front")
    base+=(pillar-joint.engage_cuts)
    publish("pcb_front_fix_"+str(i),joint.hardware,"基板前部 M2 × 4 盘头螺钉",material="steel",role="fastener")
# Each lower screw passes through the cover, a locating seat, and an existing SBC hole.
sbc=part("compute_reference")
rail_width=param("interboard_rail_width",5.2)
seat_radius=param("compute_hole_seat_radius",2.50)
host_bottom=b.lower_component_face-b.host_t
rail_pilots={}
for side in (-1,1):
    cuts=[]
    for index,dy in enumerate((-sbc.hole_pitch_y/2,sbc.hole_pitch_y/2)):
        x=b.host_x+side*sbc.hole_pitch_x/2
        y=b.host_y+dy
        seat=Pos(x,y,b.floor_top-.08)*extrude(Circle(seat_radius),host_bottom-b.floor_top+.08)
        base+=seat
        floor_stack=Pos(x,y,b.floor_outer)*extrude(Circle(seat_radius),host_bottom-b.floor_outer)
        board_pad=Pos(x,y,host_bottom)*extrude(Circle(3),b.host_t)
        receiver=Pos(x,y,b.lower_component_face)*extrude(Rectangle(rail_width,rail_width),8)
        # Use the receiver core below the integral 0.65 mm collar for the joint calculation.
        core=split(receiver,bisect_by=Plane.XY.offset(b.lower_component_face+0.65),keep=Keep.TOP)
        joint=make_screw_joint_v1(size="M2.5",at=Pos(x,y,b.floor_outer)*Rot(180,0,0),through=[(floor_stack,host_bottom-b.floor_outer),(board_pad,b.host_t)],available_depth=core.bounding_box().size.Z,seat="countersink",strategy="self_forming",lengths=[10],engage_depth=4.3,termination="blind",material="PLA",boss=BossSpecV1(extend_to=0.65),label="board_stack")
        base-=joint.through_cuts[0]
        cuts.append(joint.engage_cuts)
        publish("stack_fix_"+("l" if side<0 else "r")+str(index),joint.hardware,"穿过底盖和计算板的 M2.5 × 10 沉头螺钉",material="steel",role="fastener")
    rail_pilots[side]=cuts
base.color=srgb("#e2ded5")
publish("base",base,"带电池定位及线束槽的底盖",material="pla",process="fdm",print_up=(0,0,1))