b=part("deck")
over=param("port_overhang",1.26)
# Connector envelope gauges only: vertical dimensions pending physical board.
def gauge(x,y,z,w,l,h):
    return Pos(x,y-l/2,z)*Rot(90,0,0)*extrude(RectangleRounded(w,h,.65),l/2,both=True)
a=b.pi_cy+15
mouths=[gauge(b.xhd,a+over,b.hd_z,11.3,7.6,4.1),gauge(b.xusb,a+over,b.data_z,7.8,5.8,2.8),gauge(-21.5,a+.48,b.data_z,7.8,5.8,2.8)]
faces=Compound(children=[t-Pos(t.bounding_box().center().X,t.bounding_box().max.Y,t.bounding_box().center().Z)*Box(t.bounding_box().size.X-1,4,t.bounding_box().size.Z-.9) for t in mouths])
faces.color=srgb("#848888")
publish("port_mouths",faces,"树莓派三个插座估算包络",role="reference",material="steel")