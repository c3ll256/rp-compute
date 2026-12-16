p=part("pod")
window_width=param("clear_width",59.8)
window_depth=param("clear_depth",36.5)
tail_cut=param("tail_relief",18.4)
outer=Pos(0,p.ret_y)*RectangleRounded(p.ret_w,p.ret_d,1.2)
ring=Pos(0,0,p.ret_bot)*extrude(outer-RectangleRounded(window_width,window_depth,.5),p.ret_t)
# Extend the left end of the entry to clear the Rev E speaker header.
speaker_relief=param("speaker_side_extra",4.0)
opening=tail_cut+param("entry_side_relief",3.2)+speaker_relief
ring-=Pos(-speaker_relief/2,-22,p.ret_bot+p.ret_t/2)*Box(opening,9,p.ret_t+1)
for side in (-1,1):
    x=side*p.ret_sx
    ear=Pos(x,p.ret_sy,p.ret_bot)*extrude(Circle(2.7),p.ret_t)
    ear+=Pos(x,(p.ret_sy+18.5)/2,p.ret_bot+p.ret_t/2)*Box(5.4,p.ret_sy-18.5,p.ret_t)
    tab=Pos(side*p.front_pin_x,(p.front_tip-16.8)/2,p.ret_bot+p.ret_t/2)*Box(p.front_tab_w,-16.8-p.front_tip,p.ret_t)
    tab+=Pos(side*32.05,-16.65,p.ret_bot+p.ret_t/2)*Box(3.55,1.45,p.ret_t)
    ring=ring+ear+tab
for cut in p.ret_cuts:ring-=cut
# Leave underside clearance for the lengthwise computer board under the front rail.
b=part("body")
clearance=Pos(b.host_x,b.host_y,b.host_top-2.2)*Box(32.8,65.8,5.1)
ring-=p.facepose.inverse()*clearance
# The upper right pan head runs just under the fixed rear face of the retainer.
mx,my=part("bottom").upper_front[1]
tool=Pos(mx,my,b.board_top-1.0)*extrude(Circle(2.65),3.12)
tool=fillet(tool.edges().group_by(Axis.Z)[-1],.80)
ring-=p.facepose.inverse()*tool
ring.color=srgb("#e7e1d3")
publish("screen_retainer",p.facepose*ring,"直插屏线压框",material="pla",process="fdm",print_up=(0,-.422618,.906308))