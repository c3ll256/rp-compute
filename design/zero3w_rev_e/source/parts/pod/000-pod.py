import math
b=part("body")
slope=param("screen_angle",25)
rise=param("screen_front_rise",1.67)
depth=param("screen_face_depth",52.48)
wall=param("pod_wall",2)
lip=param("glass_lip",1.5)
a=math.radians(slope)
front=b.front
rear=b.pod_rear
cy=front+depth*math.cos(a)/2
cz=b.deck+rise+depth*math.sin(a)/2
facepose=Pos(0,cy,cz)*Rot(slope,0,0)
foot_depth=rear-front
def foot(inset,z):
    mid=(rear+front)/2
    incline=Plane(origin=(0,mid,z+b.rim_gradient*(mid-front)),x_dir=(1,0,0),z_dir=(0,-b.rim_gradient,1))
    return incline*RectangleRounded(b.pod_span-2*inset,(foot_depth-2*inset)*math.sqrt(1+b.rim_gradient**2),b.pod_corner-inset)
def face(inset):
    return facepose*RectangleRounded(b.pod_span-2*inset,depth-2*inset,8.65-inset)
outer=loft([foot(0,b.deck),face(0)],ruled=True)
edges=[e for e in outer.edges() if all(abs(v.Z-cz-(v.Y-cy)*math.tan(a))<0.001 for v in e.vertices())]
outer=fillet(edges,0.6)
inner=loft([foot(wall,b.deck-2),face(wall)],ruled=True)
clip=facepose*Pos(0,0,-50-wall)*Box(200,200,100)
host=outer-(inner & clip)
window=RectangleRounded(59.4,35.88,0.35)
host-=facepose*extrude(window,12,both=True)
host-=facepose*Pos(0,-1.77,-lip)*extrude(Rectangle(63.4,43.42),-12)
ring=RectangleRounded(69.4,45.88,5.35)-window
paint=facepose*extrude(ring,0.02)
logo_width=param('logo_width',12)
font_size=param('brand_font_height',5.7)
rear_brand_logo_commands=[[[0.143062029401219,0.2689135891000359,0],[0.24883470778056646,0.2689135891000359,0]],[[0.24883470778056646,0.2689135891000359,0],[0.2611625923963443,0.2664245229883055,0],[0.2716027249910362,0.25941197561850127,0]],[[0.2716027249910362,0.25941197561850127,0],[0.4904983865184655,0.04069558981713874,0]],[[0.4904983865184655,0.04069558981713874,0],[0.49754530987419004,0.03017267913475118,0],[0.5,0.017748296880602327,0]],[[0.5,0.017748296880602327,0],[0.5,-0.23664395840803157,0]],[[0.5,-0.23664395840803157,0],[0.49054844399669745,-0.2594620330967333,0],[0.4677303693079957,-0.2689135891000359,0]],[[0.4677303693079957,-0.2689135891000359,0],[0.3592685550376479,-0.2689135891000359,0]],[[0.3592685550376479,-0.2689135891000359,0],[0.34694067042187,-0.2664245229883054,0],[0.3365005378271783,-0.2594119756185014,0]],[[0.3365005378271783,-0.2594119756185014,0],[0.1301541771244174,-0.05306561491574045,0]],[[0.1301541771244174,-0.05306561491574045,0],[0.1182993130089981,-0.0506390450036757,0],[0.11168877733954816,-0.06077447113660807,0]],[[0.11168877733954816,-0.06077447113660807,0],[0.11168877733954816,-0.23664395840803157,0]],[[0.11168877733954816,-0.23664395840803157,0],[0.10223722133624562,-0.2594620330967333,0],[0.07941914664754385,-0.2689135891000359,0]],[[0.07941914664754385,-0.2689135891000359,0],[-0.028863391896737225,-0.2689135891000359,0]],[[-0.028863391896737225,-0.2689135891000359,0],[-0.04128777415088618,-0.2664588989742259,0],[-0.051810684833273536,-0.2594119756185014,0]],[[-0.051810684833273536,-0.2594119756185014,0],[-0.25815704553603447,-0.05306561491574045,0]],[[-0.25815704553603447,-0.05306561491574045,0],[-0.2698651562633208,-0.05083550890560959,0],[-0.27644316959483684,-0.06077447113660807,0]],[[-0.27644316959483684,-0.06077447113660807,0],[-0.27644316959483684,-0.23664395840803157,0]],[[-0.27644316959483684,-0.23664395840803157,0],[-0.2858947255981394,-0.2594620330967333,0],[-0.30871280028684117,-0.2689135891000359,0]],[[-0.30871280028684117,-0.2689135891000359,0],[-0.4677303693079957,-0.2689135891000359,0]],[[-0.4677303693079957,-0.2689135891000359,0],[-0.49054844399669745,-0.2594620330967333,0],[-0.5,-0.23664395840803157,0]],[[-0.5,-0.23664395840803157,0],[-0.5,-0.025098601649336683,0]],[[-0.5,-0.025098601649336683,0],[-0.49054844399669756,-0.002280526960634915,0],[-0.4677303693079957,0.0071710290426676235,0]],[[-0.4677303693079957,0.0071710290426676235,0],[-0.302438149874507,0.0071710290426676235,0]],[[-0.302438149874507,0.0071710290426676235,0],[-0.2846907584499611,0.01452223926745843,0],[-0.2773395482251703,0.03226963069200431,0]],[[-0.2773395482251703,0.03226963069200431,0],[-0.2773395482251703,0.23664395840803157,0]],[[-0.2773395482251703,0.23664395840803157,0],[-0.26788799222186777,0.2594620330967333,0],[-0.245069917533166,0.2689135891000359,0]],[[-0.245069917533166,0.2689135891000359,0],[-0.13929723915381856,0.2689135891000359,0]],[[-0.13929723915381856,0.2689135891000359,0],[-0.12696935453804079,0.2664245229883055,0],[-0.11652922194334887,0.25941197561850127,0]],[[-0.11652922194334887,0.25941197561850127,0],[0.09250627465041238,0.050376479024740094,0]],[[0.09250627465041238,0.050376479024740094,0],[0.10421438537769873,0.048146373014609334,0],[0.1107923987092147,0.05808533524560771,0]],[[0.1107923987092147,0.05808533524560771,0],[0.1107923987092147,0.23664395840803157,0]],[[0.1107923987092147,0.23664395840803157,0],[0.12024395471251724,0.2594620330967333,0],[0.143062029401219,0.2689135891000359,0]]]
brand_edges=[]
for command in rear_brand_logo_commands:
 pts=[Vector(p)*logo_width for p in command]
 brand_edges.append(Edge.make_line(*pts) if len(pts)==2 else Edge.make_three_point_arc(*pts))
brand_logo=Face(Wire(brand_edges))
brand_letters=Text('Makit Compute',font_size,font='Arial',font_style=FontStyle.BOLD)
brand_text_bounds=brand_letters.bounding_box()
brand_text_w=brand_text_bounds.size.X
brand_letters=Pos(-(brand_text_bounds.min.X+brand_text_bounds.max.X)/2,-(brand_text_bounds.min.Y+brand_text_bounds.max.Y)/2)*brand_letters


brand_width=logo_width+3+brand_text_w
art=Pos(-brand_width/2+logo_width/2,0)*brand_logo+Pos(brand_width/2-brand_text_w/2,0)*brand_letters
lean=(rear-(cy+depth*math.cos(a)/2))/(cz+depth*math.sin(a)/2-b.rim_z(rear))
badge_z=param("badge_height_above_deck",10)
plane=Plane(origin=(0,rear-lean*(badge_z-b.rear_rim_rise),b.deck+badge_z),x_dir=(-1,0,0),z_dir=(0,1,lean))
host=host+plane*Pos(0,0,-0.12)*extrude(art,amount=0.57,dir=(0,0,1))
badge=plane*Pos(0,0,0.45)*extrude(art,amount=0.02,dir=(0,0,1))
# Detachable screen retainer, all joint dimensions in the inclined screen plane.
from screwjoint import make_screw_joint_v1, BossSpecV1
ret_t=param("retainer_plate_t",2)
ret_top=-lip-0.18-1.8-0.18
ret_bot=ret_top-ret_t
ret_y=-1.77
ret_w=param("retainer_outer_width",63.8)
ret_d=param("retainer_outer_depth",43.4)
ret_sx=param("retainer_fix_x",23)
ret_sy=param("retainer_fix_y",22.75)
ret_cuts=[]
for side in (-1,1):
    x=side*ret_sx
    axis=Pos(x,ret_sy,ret_bot)*Rot(180,0,0)
    post=Pos(x,ret_sy,(ret_top-0.1)/2)*Cylinder(2.7,-0.1-ret_top)
    ear=Pos(x,ret_sy,ret_bot)*extrude(Circle(2.7),ret_t)
    # Use the receiver core below the integral 0.65 mm collar for the joint calculation.
    core=split(post,bisect_by=Plane.XY.offset(ret_top+0.65),keep=Keep.TOP)
    joint=make_screw_joint_v1(size="M2.5",at=axis,through=[(ear,ret_t)],available_depth=core.bounding_box().size.Z,seat="countersink",lengths=[4],engage_depth=2,termination="blind",strategy="self_forming",boss=BossSpecV1(extend_to=0.65),material="PLA",label="display_rear")
    host-=facepose*Pos(x,ret_sy,ret_top-3)*Cylinder(2.99,6)
    host=(host+facepose*post)-facepose*joint.engage_cuts
    ret_cuts.append(joint.through_cuts[0])
    publish("ret_screw_l" if side<0 else "ret_screw_r",facepose*joint.hardware,"屏幕后压框沉头螺丝",material="steel",role="fastener")
front_pin_x=param("side_capture_offset",33.1)
front_tip=-19.65
front_end=-18.45
front_tab_w=param("side_capture_tab_w",2.9)
for side in (-1,1):
    x=side*front_pin_x
    mid=(front_tip+front_end)/2
    rail=Pos(x,mid,ret_bot-.62)*Box(3.2,2.55,.9)
    rail+=Pos(side*(front_pin_x+2.18),mid,(ret_bot+ret_top)/2)*Box(.95,2.55,ret_t+1.8)
    rail+=Pos(x,mid,(ret_top+.26-.6)/2)*Box(3.2,2.55,-.6-(ret_top+.26))
    # Local pocket admits the removable tab from the rear.
    host-=facepose*Pos(x,mid,ret_bot+ret_t/2)*Box(3.75,3.7,ret_t+.42)
    host+=(facepose*rail)&outer
host.color=srgb("#e87736")
paint.color=srgb("#26282b")
badge.color=srgb("#ebe7dd")
publish("hood",host,"橙色斜屏框",material="pla",process="fdm",print_up=(0,.422618,-.906308))
publish("border",paint,"屏框内圈涂层",role="reference")
publish("badge",badge,"背标饰面",role="reference")