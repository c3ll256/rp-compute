b=part("deck")
seat=param("top_model_seat",0.985)
pose=Pos(-100,124.525,b.pcb_z-seat)
def fitted():
    group=asset("design/zero2w_slim/source/assets/09b36c71b84565ca5a7cf344f1e3c24ab24125f8164fdd68f07cb0c9c5694974.step").children
    board=[item for item in group if "board_PCB" in item.label]
    assert len(board)==1 and abs(board[0].bounding_box().size.Y-62.05)<.01
    # Bottom connectors, inductors and flat flex sockets are mounted separately.
    assert len(group)==103 and "HDR-TH" in group[98].label
    top=[i for i,dev in enumerate(group[:95]) if "FPC-SMD" not in dev.label and "IND-SMD" not in dev.label]
    assert len(top)==91, (len(top),[dev.label for i,dev in enumerate(group) if i not in top])
    caps=[i for i in top if group[i].label.startswith("C0") or group[i].label.startswith("C1")]
    res=[i for i in top if group[i].label.startswith("R")]
    chips=[i for i in top if i not in caps+res]
    joint=param("solder_seat",0.03)
    for indices,key,title,tint in [(caps,"caps","基板电容","#c0996c"),(res,"resistors","基板电阻与排阻","#555657"),(chips,"active","电源、静电保护、音频与触觉器件","#292d30")]:
        devs=Pos(0,0,joint)*pose*Compound([s for i in indices for s in group[i].solids()])
        devs.color=srgb(tint)
        publish(key,devs,title,role="reference")
fitted()