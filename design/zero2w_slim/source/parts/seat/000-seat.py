p=part("visor")
t=part("lcd").gap
width=param("foam_width",62.55)
rim=Pos(0,-1.77)*RectangleRounded(width,42.6,.55)-RectangleRounded(59.8,36.2,.5)
rim-=Pos(0,-22)*Rectangle(12,8)
o=p.facepose*Pos(0,0,-p.lip-t)*extrude(rim,t)
o.color=srgb("#383736")
publish("foam",o,"前侧贴合垫",material="rubber",role="reference")