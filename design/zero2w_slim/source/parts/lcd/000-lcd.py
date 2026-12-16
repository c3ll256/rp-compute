p=part("visor")
t=param("glass",1.8)
gap=param("foam",.18)
img=p.facepose*Pos(0,0,-p.lip-gap)
panel=img*Pos(0,-1.77,-t/2)*Box(62.8,42.82,t)
panel.color=srgb("#bac3b2")
publish("panel",panel,"记忆液晶屏",role="reference")
# Display artwork only.
fg=param("text_size",4.15)
def caption(s,x,y,size):
    txt=Text(s,size,font="Menlo",font_style=FontStyle.BOLD)
    return Pos(x-txt.bounding_box().min.X,y)*txt
prompt=caption("pi@zero:~ $",-26.4,6.45,fg)
status=caption("SSH",-26.4,14.35,3)
clock=caption("09:41",-4.6,14.35,3)
bars=[Pos(15.9+i*1.14,13.35+i*.245)*Rectangle(.72,.64+.49*i) for i in range(4)]
charge=Pos(23.8,14)*(RectangleRounded(4.8,2.6,.38)-Rectangle(4,1.8))
marks=[prompt,status,clock,Pos(prompt.bounding_box().max.X+2.8,6.5)*Rectangle(2.1,3.5),Pos(0,11.25)*Rectangle(53,.28),*bars,charge,Pos(23.5,14)*Rectangle(2.86,1.18),Pos(26.55,14)*Rectangle(.44,1.05)]
ink=Compound(children=[img*extrude(m,.025) for m in marks])
ink.color=srgb("#27312b")
publish("pixels",ink,"终端画面示意",role="reference")