import { placements } from "./layout";

// Dedicated power receptacle. Native TYPEC24 on the SBC has no connection to this sheet.
const section = "DC input";
function pinout(labels: string[], nets: Record<string,string>) {
  return {
    pinLabels: Object.fromEntries(labels.map((name,i) => ["pin"+(i+1),name])),
    connections: Object.fromEntries(Object.entries(nets).map(([pin,net]) => [pin,"net."+net]))
  };
}
export function DedicatedInput() {
  return <>
    <chip name="J_DC_IN" pinAttributes={{VBUS_L:{providesPower:true},VBUS_R:{isPassive:true},GND_L:{isPassive:true},GND_R:{isPassive:true}}} manufacturerPartNumber="TYPE-C 16PIN 3MD(385)" footprint="vendor:SHOU_HAN_16PIN_3MD_385"
      cadModel={{
        stepUrl: "./source/models/C2858270.step",
        modelOriginPosition: {x: 0, y: 0, z: 0},
        positionOffset: {x: 0, y: 1.075, z: 0},
        rotationOffset: {x: 0, y: 0, z: 180},
        modelUnitToMmScale: 1, modelBoardNormalDirection: "z+",
      }}
      supplierPartNumbers={{jlcpcb:["C2858270"]}} {...placements.J_DC_IN} schSectionName={section}
      {...pinout(["GND_L","VBUS_L","SBU2","CC1","DM2","DP1","DM1","DP2","SBU1","CC2","VBUS_R","GND_R","SH1","SH2","SH3","SH4"],{
        GND_L:"GND",GND_R:"GND",SH1:"GND",SH2:"GND",SH3:"GND",SH4:"GND",
        VBUS_L:"REAR_VBUS",VBUS_R:"REAR_VBUS",CC1:"REAR_CC1",CC2:"REAR_CC2",
        DP1:"DC_DP",DP2:"DC_DP",DM1:"DC_DM",DM2:"DC_DM"})} noConnect={["SBU1","SBU2"]}/>
    <chip name="U_DC_PD" manufacturerPartNumber="HUSB238_002DD" footprint="jlcpcb:C7471904"
      supplierPartNumbers={{jlcpcb:["C7471904"]}} {...placements.U_DC_PD} schSectionName={section}
      {...pinout(["VIN","DP","DM","CC1","CC2","SDA","SCL","VSET","ISET","GATE","GND"],{
        VIN:"REAR_VBUS",DP:"DC_DP",DM:"DC_DM",CC1:"REAR_CC1",CC2:"REAR_CC2",
        VSET:"DC_VSET",ISET:"DC_ISET",GND:"GND"})} noConnect={["SDA","SCL","GATE"]}/>
    <resistor name="R_DC_VSET" resistance="6.04k" manufacturerPartNumber="0603WAF6041T5E" footprint="jlcpcb:C25977"
      supplierPartNumbers={{jlcpcb:["C25977"]}} {...placements.R_DC_VSET} schSectionName={section}
      pcbStyle={{silkscreenTextVisibility:"hidden"}} connections={{pin1:"net.DC_VSET",pin2:"net.GND"}}/>
    <resistor name="R_DC_ISET" resistance="22.6k" manufacturerPartNumber="0603WAF2262T5E" footprint="jlcpcb:C22959"
      supplierPartNumbers={{jlcpcb:["C22959"]}} {...placements.R_DC_ISET} schSectionName={section}
      pcbStyle={{silkscreenTextVisibility:"hidden"}} connections={{pin1:"net.DC_ISET",pin2:"net.GND"}}/>
    <capacitor name="C_DC_PD" capacitance="1uF" manufacturerPartNumber="CL10A105KB8NNNC" footprint="jlcpcb:C15849"
      supplierPartNumbers={{jlcpcb:["C15849"]}} {...placements.C_DC_PD} schSectionName={section}
      pcbStyle={{silkscreenTextVisibility:"hidden"}} connections={{pin1:"net.REAR_VBUS",pin2:"net.GND"}}/>
  </>;
}
