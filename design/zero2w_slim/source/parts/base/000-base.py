b=part("deck")
t=param("base_tuck",.53)
p=b.rr(b.w-2*t,b.d-2*t,b.cr-t,0,b.lid)
p=chamfer(p.edges().group_by(Axis.Z)[0],.77)
p=fillet(p.edges().group_by(Axis.Z)[-1],.22)
p+=b.rr(b.w-2.6,b.d-2.6,b.cr-1.3,b.lid,b.reveal)
for cut in b.lidholes:
    p-=cut
p-=Pos(b.spkx,-53.75,0)*b.rr(16.5,3.2,.38,1.03,1.3)
from screwjoint import make_screw_joint_v1,BossSpecV1
c=part("carrier")
host=part("pi")
def boss(bottom,stop,through,points,rad,name,caption):
    for i,(x,y) in enumerate(points):
        h=stop-bottom
        pillar=Pos(x,y,bottom-.12)*extrude(Circle(rad),h+.12)
        if h>4:
            pillar+=Pos(x,y,bottom+.78)*Cone(rad+.75,rad,1.65)
        washer=Pos(x,y,stop)*extrude(Circle(3),through)
        j=make_screw_joint_v1(size="M2",at=Pos(x,y,stop+through),through=[(washer,through)],into=p+pillar,seat="surface",head="pan",strategy="self_forming",lengths=[3 if name=="pi_bolt" else 4],engage_depth=(3 if name=="pi_bolt" else 4)-through,termination="blind",material="PLA",boss="none",label=name)
        publish(name+str(i+1),j.hardware,caption,material="steel",role="fastener")
        yield pillar,j.engage_cuts
hostfix=[(x,b.pi_cy+y) for x in [-29,29] for y in [-11.5,11.5]]
for riser,tool in boss(b.z0,b.low,b.pcb_t,c.fixes,2.5,"carrier_bolt","基板盘头螺钉"):
    p=(p+riser)-tool
for riser,tool in boss(b.z0,b.pi_z-host.t,host.t,hostfix,2.32,"pi_bolt","主机盘头螺钉"):
    p=(p+riser)-tool
p.color=srgb("#d2cfc3")
publish("base",p,"内收底盖",material="pla",process="fdm",print_up="+z")