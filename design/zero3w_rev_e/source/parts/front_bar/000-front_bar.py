b=part("body")
floor=part("bottom")
sbc=part("compute_reference")
from screwjoint import make_screw_joint_v1, BossSpecV1
def make_rail(side,seat_gap):
    x=b.host_x+side*sbc.hole_pitch_x/2
    front=b.host_y-sbc.hole_pitch_y/2
    rear=b.host_y+sbc.hole_pitch_y/2
    low=b.lower_component_face
    high=b.board_bottom
    upper_y=46
    half=floor.rail_width/2
    # The reliefs leave only the screw lands in contact with the two laminates.
    profile=[(front-half,low),(front+half,low),(front+half+seat_gap,low+seat_gap),
             (rear-half-seat_gap,low+seat_gap),(rear-half,low),(rear+half,low),
             (rear+half,high-1.5),(upper_y+half+1.5,high-1.5),(upper_y+half,high),
             (upper_y-half,high),(upper_y-half-1.5,high-1.5),(front-half,high-1.5)]
    rail=Pos(x-half,0,0)*(Plane.YZ*extrude(Polygon(*profile,align=None),floor.rail_width,dir=(0,0,1)))
    for cut in floor.rail_pilots[side]:
        rail-=cut
    through=Pos(x,upper_y,high)*extrude(Circle(3),b.board_t)
    # Use the receiver core below the integral 0.65 mm collar for the joint calculation.
    core=split(rail,bisect_by=Plane.XY.offset(high-0.65),keep=Keep.BOTTOM)
    joint=make_screw_joint_v1(size="M2",at=Pos(x,upper_y,b.board_top),through=[(through,b.board_t)],available_depth=core.bounding_box().size.Z,seat="surface",head="pan",strategy="self_forming",lengths=[4],engage_depth=3,termination="blind",material="PLA",boss=BossSpecV1(extend_to=0.65),label="upper_rear")
    return rail-joint.engage_cuts,joint.hardware
seat_gap=param("laminate_relief",.85)
rail,screw=make_rail(-1,seat_gap)
rail.color=srgb("#e5dece")
publish("host_front_bar",rail,"左侧板间支架",material="pla",process="fdm",print_up=(1,0,0))
publish("rear_pcb_left_fix",screw,"基板左后 M2 × 4 盘头螺钉",material="steel",role="fastener")
