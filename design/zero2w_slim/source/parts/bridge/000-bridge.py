b=part("deck")
p=part("pi")
side=param("pin_square",.64)
tip=param("tip",.6)
pitch=param("pitch",2.54)
y=b.pi_cy-11.5
z=b.pi_z-p.t-tip
h=b.pcb_z+tip-z
pins=Compound(children=[Pos((i-9.5)*pitch,y+j*pitch/2,z+h/2)*Box(side,side,h) for i in range(20) for j in [-1,1] if i!=6])
pins.color=srgb("#c2a55e")
publish("pins",pins,"双排直焊连接 · 27 和 28 空位",role="reference",material="brass")
spacer=Pos(0,y,b.pi_z+1.37)*Box(50.8,5.08,2.54)
spacer-=pins
spacer.color=srgb("#242723")
publish("comb",spacer,"低位排针绝缘体",role="reference",material="nylon")