import { placements } from "./layout";
export const Interfaces = () => (
  <>
    <chip pcbStyle={{ silkscreenTextVisibility: "hidden" }}
      schPinArrangement={{leftSide:["SCLK","SI","SCS","EXTCOMIN","DISP","EXTMODE"],rightSide:["VDDA","VDD","VSS","VSSA","pin11","pin12"]}}
      name="J_LCD" schRotation={180}
      pinAttributes={{VDD:{requiresPower:true,requiresVoltage:5},VDDA:{requiresPower:true,requiresVoltage:5}}}
      noConnect={["pin11", "pin12"]}
      manufacturerPartNumber="0.5-10P CTSJ-H2.0 119"
      // Downloaded JLCEDA/EasyEDA official STEP, SHA504b9584...; actual slot/latch.
      // Supplier head-to-model Y=-1.2800076mm, footprint loader recenters lands +0.35mm.
      // Use net offset -0.9300076mm; raw Z=-1mm is normalized to seating Z=0.
      cadModel={{stepUrl:"./source/models/C5373447-easyeda.step",modelOriginPosition:{x:0,y:0,z:0},positionOffset:{x:0,y:-0.9300076,z:1},rotationOffset:{x:0,y:0,z:0},modelUnitToMmScale:1,modelBoardNormalDirection:"z+"}}
      footprint="jlcpcb:C5373447"
      // Sharp back-side-up drawing p26 has terminal1 left; in display/front
      // assembly coordinates it is right. A return fold about X preserves X.
      // SHOU HAN supplier top view also has pin1 left; retain 11-panel terminal mapping.
      pinLabels={{"pin1": "VSSA", "pin2": "VSS", "pin3": "EXTMODE", "pin4": "VDD", "pin5": "VDDA", "pin6": "DISP", "pin7": "EXTCOMIN", "pin8": "SCS", "pin9": "SI", "pin10": "SCLK"}}
      connections={{pin1:"net.GND",pin2:"net.GND",pin3:"net.HOST_5V",pin4:"net.HOST_5V",pin5:"net.HOST_5V",
        pin6:"net.DISP_CMD",pin7:"net.LCD_COM",pin8:"net.SPI3_CS0",pin9:"net.SPI3_MOSI",pin10:"net.SPI3_CLK"}}
      layer="top"
      {...placements.J_LCD}
      schSectionName="LCD interface"
      supplierPartNumbers={{"jlcpcb": ["C5373447"]}} />
    <chip name="RN_LCD" footprint="jlcpcb:C192933" manufacturerPartNumber="YC164-JR-07100KL"
      supplierPartNumbers={{jlcpcb:["C192933"]}} {...placements.RN_LCD} schSectionName="LCD interface"
      connections={{pin1:"net.LCD_COM",pin2:"net.SPI3_CS0",pin3:"net.SPI3_MOSI",pin4:"net.SPI3_CLK",
        pin5:"net.GND",pin6:"net.GND",pin7:"net.GND",pin8:"net.GND"}}/>
    <resistor name="R_OFF_DISP" resistance="100k" footprint="jlcpcb:C25803"
      manufacturerPartNumber="0603WAF1003T5E" supplierPartNumbers={{jlcpcb:["C25803"]}}
      {...placements.R_OFF_DISP} schSectionName="LCD interface"
      connections={{pin1:"net.DISP_CMD",pin2:"net.GND"}}/>
    <capacitor name="C_LCD_A" capacitance="100nF"
      footprint="jlcpcb:C14663" supplierPartNumbers={{jlcpcb:["C14663"]}}
      manufacturerPartNumber="CC0603KRX7R9BB104" {...placements.C_LCD_A}
      connections={{pin1:"net.HOST_5V",pin2:"net.GND"}}
      pcbStyle={{silkscreenTextVisibility:"hidden"}} schSectionName="LCD interface"/>
    <capacitor name="C_LCD_D" capacitance="2.2uF"
      footprint="jlcpcb:C377773" supplierPartNumbers={{jlcpcb:["C377773"]}}
      manufacturerPartNumber="CL21A225KBQNNNE" {...placements.C_LCD_D}
      connections={{pin1:"net.HOST_5V",pin2:"net.GND"}}
      pcbStyle={{silkscreenTextVisibility:"hidden"}} schSectionName="LCD interface"/>
    <connector name="J_TP" schRotation={180}
      manufacturerPartNumber="FH12-6S-0.5SH(55)" supplierPartNumbers={{ jlcpcb: ["C202118"] }}
      footprint="kicad:Connector_FFC-FPC/Hirose_FH12-6S-0.5SH_1x06-1MP_P0.50mm_Horizontal" layer="top" {...placements.J_TP}
      connections={{"pin3": "net.V3V3_PI", "pin4": "net.GND", "pin1": "net.SDA", "pin2": "net.SCL", "pin5": "net.NRST", "pin6": "net.RDY"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" pinLabels={{"pin1": "SDA", "pin2": "SCL", "pin3": "VDD", "pin4": "GND", "pin5": "NRST", "pin6": "RDY"}} pinAttributes={{RDY:{isOutput:true,canUseOpenDrain:true,isUsingOpenDrain:true}}}/>
    <chip name="U_MIC"
      manufacturerPartNumber="ICS-43434" supplierPartNumbers={{ jlcpcb: ["C5656610"] }}
      // Library STEP uses the same pin-1 datum as the copper; JLC tape zero is rotated 270° here.
      cadModel={{stepUrl:"./source/models/InvenSense_ICS-43434-6_3.5x2.65mm.step", modelOriginPosition:{x:0,y:0,z:0}, modelUnitToMmScale:1, modelBoardNormalDirection:"z+"}}
      footprint="vendor:ICS43434_Acoustic_0p55" layer="top" {...placements.U_MIC}
      connections={{"pin1": "net.WS", "pin2": "net.GND", "pin3": "net.GND", "pin4": "net.BCLK", "pin5": "net.V3V3_PI", "pin6": "net.MIC_SD"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" pinLabels={{pin1:"WS",pin2:"LR",pin3:"GND",pin4:"SCK",pin5:"VDD",pin6:"SD"}} pinAttributes={{VDD:{requiresPower:true,requiresVoltage:3.3},GND:{requiresGround:true},SD:{isOutput:true},WS:{isInput:true},SCK:{isInput:true},LR:{isInput:true}}}/>
    <capacitor name="C_MIC"
      manufacturerPartNumber="CC0603KRX7R9BB104" supplierPartNumbers={{ jlcpcb: ["C14663"] }}
      footprint="jlcpcb:C14663" layer="top" {...placements.C_MIC}
      connections={{"pin1": "net.V3V3_PI", "pin2": "net.GND"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" capacitance="100nF"/>
    <connector name="J_SPK"
      manufacturerPartNumber="SM02B-SRSS-TB(LF)(SN)" supplierPartNumbers={{ jlcpcb: ["C160402"] }}
      footprint="kicad:Connector_JST/JST_SH_SM02B-SRSS-TB_1x02-1MP_P1.00mm_Horizontal" layer="top" {...placements.J_SPK}
      connections={{"pin1": "net.SPK_P", "pin2": "net.SPK_N"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" pinLabels={{"pin1": "SPKP", "pin2": "SPKN"}}/>
    <chip name="U_AMP"
      manufacturerPartNumber="MAX98357AETE+T" supplierPartNumbers={{ jlcpcb: ["C910544"] }}
      footprint="jlcpcb:C910544" layer="top" {...placements.U_AMP}
      connections={{"pin3": "net.GND", "pin11": "net.GND", "pin15": "net.GND", "pin17": "net.GND", "pin7": "net.HOST_5V", "pin8": "net.HOST_5V", "pin4": "net.HOST_5V", "pin16": "net.BCLK", "pin14": "net.WS", "pin1": "net.AMP_DIN", "pin2": "net.AMP_GAIN", "pin9": "net.OUTP", "pin10": "net.OUTN"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" pinAttributes={{"pin1": {"isInput": true, "mustBeConnected": true}, "pin2": {"isInput": true, "mustBeConnected": true}, "pin4": {"isInput": true, "mustBeConnected": true}, "pin14": {"isInput": true, "mustBeConnected": true}, "pin16": {"isInput": true, "mustBeConnected": true}, "pin7": {"requiresPower": true, "requiresVoltage": 5}, "pin8": {"requiresPower": true, "requiresVoltage": 5}, "pin9": {"isOutput": true}, "pin10": {"isOutput": true}, "pin3": {"requiresGround": true}, "pin11": {"requiresGround": true}, "pin15": {"requiresGround": true}, "pin17": {"requiresGround": true}}} noConnect={["pin5","pin6","pin12","pin13"]} pinLabels={{"pin1": "DIN", "pin2": "GAIN_SLOT", "pin3": "GND1", "pin4": "SD_MODE", "pin5": "NC5", "pin6": "NC6", "pin7": "VDD1", "pin8": "VDD2", "pin9": "OUTP", "pin10": "OUTN", "pin11": "GND2", "pin12": "NC12", "pin13": "NC13", "pin14": "LRCLK", "pin15": "GND3", "pin16": "BCLK", "pin17": "EP"}}/>
    <capacitor name="C_AMP_HF"
      manufacturerPartNumber="CC0603KRX7R9BB104" supplierPartNumbers={{ jlcpcb: ["C14663"] }}
      footprint="jlcpcb:C14663" layer="top" {...placements.C_AMP_HF}
      connections={{"pin2": "net.GND", "pin1": "net.HOST_5V"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" capacitance="100nF"/>
    <capacitor name="C_AMP_BULK"
      manufacturerPartNumber="CL31B106KOHNNNE" supplierPartNumbers={{ jlcpcb: ["C47971"] }}
      footprint="jlcpcb:C47971" layer="top" {...placements.C_AMP_BULK}
      connections={{"pin2": "net.GND", "pin1": "net.HOST_5V"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" capacitance="10uF"/>
    <resistor name="R_GAIN"
      manufacturerPartNumber="0603WAF1003T5E" supplierPartNumbers={{ jlcpcb: ["C25803"] }}
      footprint="jlcpcb:C25803" layer="top" {...placements.R_GAIN}
      connections={{"pin1": "net.HOST_5V", "pin2": "net.AMP_GAIN"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" resistance="100k"/>
    <resistor name="R_MIC_SD"
      manufacturerPartNumber="0603WAF1003T5E" supplierPartNumbers={{ jlcpcb: ["C25803"] }}
      footprint="jlcpcb:C25803" layer="top" {...placements.R_MIC_SD}
      connections={{"pin2": "net.GND", "pin1": "net.MIC_SD"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" resistance="100k"/>
    <resistor name="R_SPK_P"
      manufacturerPartNumber="25121WJ047JT4E" supplierPartNumbers={{ jlcpcb: ["C25489"] }}
      footprint="jlcpcb:C25489" layer="top" {...placements.R_SPK_P}
      connections={{"pin1": "net.OUTP", "pin2": "net.SPK_P"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" resistance="4.7"/>
    <resistor name="R_SPK_N"
      manufacturerPartNumber="25121WJ047JT4E" supplierPartNumbers={{ jlcpcb: ["C25489"] }}
      footprint="jlcpcb:C25489" layer="top" {...placements.R_SPK_N}
      connections={{"pin1": "net.OUTN", "pin2": "net.SPK_N"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" resistance="4.7"/>
    <resistor name="R_TP_RST"
      manufacturerPartNumber="RC0603FR-0710KL" supplierPartNumbers={{ jlcpcb: ["C98220"] }}
      footprint="jlcpcb:C98220" layer="top" {...placements.R_TP_RST}
      connections={{"pin1": "net.V3V3_PI", "pin2": "net.NRST"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" resistance="10k"/>
    <resistor name="R_TP_RDY"
      manufacturerPartNumber="RC0603FR-0710KL" supplierPartNumbers={{ jlcpcb: ["C98220"] }}
      footprint="jlcpcb:C98220" layer="top" {...placements.R_TP_RDY}
      connections={{"pin1": "net.V3V3_PI", "pin2": "net.RDY"}}
      pcbStyle={{ silkscreenTextVisibility: "hidden" }} schSectionName="Touch and audio" resistance="10k"/>
    {[
      ["R_TP_SDA", "SDA"], ["R_TP_SCL", "SCL"],
    ].map(([name, signal]) => <resistor key={name} name={name} resistance="4.7k"
      footprint="jlcpcb:C23162" supplierPartNumbers={{jlcpcb:["C23162"]}}
      manufacturerPartNumber="0603WAF4701T5E" {...placements[name]}
      connections={{pin1:"net.V3V3_PI",pin2:"net."+signal}}
      pcbStyle={{silkscreenTextVisibility:"hidden"}} schSectionName="Touch and audio"/>)}
  </>
);
