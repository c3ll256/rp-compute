offset=param("pcb_origin_to_finished_top",0.9498)
def mount():
    b=part("body")
    raw=asset("design/zero3w_rev_e/source/assets/6b8c4ed789048310c3df1b542a953c476012ad9f5877fad497341829a4272463.step")
    pose=Pos(-100,100,b.board_top-offset)
    items=raw.children
    assert len(items)==96 and "USB-C" in items[49].label and "10P-P0" in items[53].label
    groups=items[53].solids()
    assert len(groups)==5 and abs(groups[3].bounding_box().size.X-10.6)<0.01
    def show_ref(key,obj,title,colour):
        obj.color=srgb(colour)
        publish(key,pose*obj,title,role="reference")
    # The final solid is laminate. The intermediate copper and mask layers are omitted for the mechanical model.
    pcb=items[-1].solids()[0]
    assert abs(pcb.bounding_box().size.X-71.1)<.02
    show_ref("upper_rev_e",pcb,"Rev E · 扩展基板","#195048")
    # J_IO and J_GROVE use the corresponding individually imported component assets.
    devices=[s for i,v in enumerate(items[:92]) if i not in (49,53,10,23,39,40,33,57,80,89,91) for s in v.solids()]
    show_ref("rev_e_components",Compound(devices),"板上器件 · 含触觉驱动","#41444a")
    for idx,key,name,clr in [(10,"c_chg_pm","C_CHG_PM","#bb946c"),(23,"r_comp","R_COMP","#434344"),(39,"c_sys2","C_SYS2","#bf926a"),(40,"c_comp_hf","C_COMP_HF","#b18c64"),(33,"l_chg","L_CHG","#524e51"),(57,"l_sys","L_SYS","#514e51"),(80,"u_sys","U_SYS · 最大包络","#322d32")]:
        show_ref(key,Compound(items[idx].solids()),name,clr)
    show_ref("charge_usb",Compound(items[49].solids()),"Rev E 充电 USB-C","#b5bbbe")
    show_ref("lcd_socket",Compound([v for i,v in enumerate(groups) if i!=3]),"Rev E 十芯屏座","#ded4b9")
    show_ref("lcd_latch",groups[3],"屏座滑锁 · 闭合","#403834")
mount()