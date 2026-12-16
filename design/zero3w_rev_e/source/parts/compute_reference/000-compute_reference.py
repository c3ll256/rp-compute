b=part("body")
width=param("pcb_width",65.0)
depth=param("pcb_depth",32.0)
thickness=b.host_t
cy=b.host_y
top_z=b.host_top
hole_pitch_x=param("hole_pitch_x",58.0)
hole_pitch_y=param("hole_pitch_y",23.0)
hole_d=param("hole_diameter_reference",2.7)
usb_height=param("usb_shell_height_reference",3.2)
hdmi_height=param("hdmi_shell_height_reference",3.2)
port_overhang=param("port_overhang_reference",1.05)
header_h=param("header_height_reference",8.4)
rear=cy+depth/2
z0=top_z-thickness
component_z=z0
pcb=Pos(0,cy,z0)*extrude(RectangleRounded(width,depth,2.0),thickness)
for x in (-hole_pitch_x/2,hole_pitch_x/2):
    for dy in (-hole_pitch_y/2,hole_pitch_y/2):
        pcb-=Pos(x,cy+dy,z0)*extrude(Circle(hole_d/2),thickness)
pcb.color=srgb("#20557f")
publish("opi_pcb",b.host_pose*pcb,"Zero 3W V1.2 主板定位参考",role="reference")
# XY taken from top artwork rotated 180 degrees; populated heights are design envelopes.
for name,label,x,start,end,w,h in [
    ("opi_usb","主板数据 USB-C",-9.0,7.7,-port_overhang,9.1,usb_height),
    ("opi_hdmi","主板 Mini HDMI",20.1,8,-port_overhang,11.1,hdmi_height)]:
    shell=Pos(-x,rear-(start+end)/2,component_z-h/2)*Box(w,start-end,h)
    # Nominal socket mouths identify the assembled interfaces from the side.
    mouth=Plane(origin=(-x,rear-end+.01,component_z-h/2),x_dir=(1,0,0),z_dir=(0,1,0))
    pocket=param("socket_visual_depth",2.5) if name=="opi_usb" else 2.5
    if name=="opi_hdmi":
        outline=Polygon((-4.8,-1.0),(4.8,-1.0),(4.8,.28),(3.9,1.04),(-3.9,1.04),(-4.8,.28),align=None)
    else:
        shell=fillet(shell.edges().filter_by(Axis.Y),1.35)
        outline=RectangleRounded(8.35,2.55,1.24)
    shell-=mouth*extrude(outline,-pocket)
    shell+=mouth*Pos(0,0,-pocket+.80)*Box(6.25,.52,1.72)
    shell.color=srgb("#bdc3c6")
    publish(name,b.host_pose*shell,label,material="steel",role="reference")
for name,label,x,dy,w,d,h in [
    ("opi_cpu","A733 芯片包络",5.8,3.0,15.4,15.4,1.5),
    ("opi_ram","内存包络",-10.1,-0.3,12.8,15.5,1.4),
    ("opi_gpio","JP4 排针绝缘座",0,-12,50.8,5.1,2.54)]:
    rect=Pos(-x,cy+dy,component_z-h/2)*Box(w,d,h)
    rect.color=srgb("#30363b")
    publish(name,b.host_pose*rect,label,role="reference")