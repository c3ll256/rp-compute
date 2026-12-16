import { placements } from "./layout";

const net = (name: string) => "net." + name;
const hidden = { silkscreenTextVisibility: "hidden" } as const;

function pinout(labels: string, nets: (string | null)[]) {
  const names = labels.split(" ");
  return {
    pinLabels: Object.fromEntries(names.map((name, i) => ["pin" + (i + 1), name])),
    connections: Object.fromEntries(names.flatMap((_, i) => nets[i] ? [["pin" + (i + 1), net(nets[i]!)]] : [])),
    noConnect: names.filter((_, i) => nets[i] === null),
  };
}

// Passive identities are the exact supplier variants used in the BOM.
const resistors = [
  ["R_QUAL_T", "187k", "C22896", "0603WAF1873T5E", "REAR_VBUS", "PD_SENSE"],
  ["R_QUAL_B", "10k", "C98220", "RC0603FR-0710KL", "PD_SENSE", "GND"],
  ["R_QUAL_O1", "33.2k", "C23003", "0603WAF3322T5E", "REAR_VBUS", "PD_INHIBIT"],
  ["R_QUAL_O2", "22.1k", "C25961", "0603WAF2212T5E", "PD_INHIBIT", "GND"],
  ["R_QUAL_PU", "10k", "C98220", "RC0603FR-0710KL", "REAR_VBUS", "EXT_ILIM"],
  ["R_GATE_PD", "100k", "C25803", "0603WAF1003T5E", "EXT_ILIM", "GND"],
  ["R_ILIM_BAT", "90.9k", "C23129", "0603WAF9092T5E", "MUX_ILIM", "GND"],
  ["R_ILIM_EXT", "100k", "C25803", "0603WAF1003T5E", "MUX_ILIM", "ILIM_SW"],
  ["R_EXT_PU", "10k", "C98220", "RC0603FR-0710KL", "V3V3_PI", "EXT_SELECTED"],
  ["R_CHG_I", "78.7k", "C23109", "0603WAF7872T5E", "CHG_ISET", "GND"],
  ["R_TS_T", "4.32k", "C23158", "0603WAF4321T5E", "CHG_REGN", "CHG_TS"],
  ["R_TS_B", "21k", "C22956", "0603WAF2102T5E", "CHG_TS", "GND"],
  ["R_STAT_PU", "10k", "C98220", "RC0603FR-0710KL", "V3V3_PI", "CHG_STAT_N"],
  ["R_FSW", "49.9k", "C23184", "0603WAF4992T5E", "SYS_FSW", "GND"],
  ["R_UV_T", "51k", "C23196", "0603WAF5102T5E", "SYS_IN", "SYS_UVLO"],
  ["R_UV_B", "28.7k", "C22928", "0603WAF2872T5E", "SYS_UVLO", "GND"],
  ["R_FB_T", "100k", "C25803", "0603WAF1003T5E", "HOST_5V", "SYS_FB"],
  ["R_FB_B", "30.9k", "C23022", "0603WAF3092T5E", "SYS_FB", "GND"],
  ["R_COMP", "13k", "C22797", "0603WAF1302T5E", "SYS_COMP", "SYS_COMP_RC"],
  ["R_PG_PU", "10k", "C98220", "RC0603FR-0710KL", "V3V3_PI", "SYS_PG"],
  ["R_KEY_PU", "10k", "C98220", "RC0603FR-0710KL", "V3V3_PI", "KEY_N"],
] as const;

const capacitors = [
  ["C_QUAL", "100nF", "C14663", "CC0603KRX7R9BB104", "REAR_VBUS", "GND"],
  ["C_MUX_EXT", "1uF", "C15849", "CL10A105KB8NNNC", "REAR_VBUS", "GND"],
  ["C_MUX_BAT", "1uF", "C15849", "CL10A105KB8NNNC", "BAT_RAW", "GND"],
  ["C_MUX_SS", "100nF", "C14663", "CC0603KRX7R9BB104", "MUX_SS", "GND"],
  ["C_CHG_IN", "2.2uF", "C377773", "CL21A225KBQNNNE", "REAR_VBUS", "GND"],
  ["C_CHG_PM", "10uF", "C15850", "CL21A106KAYNNNE", "CHG_PMID", "GND"],
  ["C_CHG_BOOT", "47nF", "C1622", "CL10B473KB8NNNC", "CHG_BOOT", "CHG_SW"],
  ["C_CHG_REGN", "2.2uF", "C377773", "CL21A225KBQNNNE", "CHG_REGN", "GND"],
  ["C_BAT", "10uF", "C15850", "CL21A106KAYNNNE", "BAT_RAW", "GND"],
  ["C_SYS1", "22uF", "C309062", "CL32B226KAJNNNE", "SYS_IN", "GND"],
  ["C_SYS2", "22uF", "C309062", "CL32B226KAJNNNE", "SYS_IN", "GND"],
  ["C_SYS_HF", "100nF", "C77014", "GRM155R71E104KE14D", "SYS_IN", "GND"],
  ["C_SYS_BOOT1", "100nF", "C77014", "GRM155R71E104KE14D", "SYS_BOOT1", "SYS_SW1"],
  ["C_SYS_BOOT2", "100nF", "C77014", "GRM155R71E104KE14D", "SYS_BOOT2", "SYS_SW2"],
  ["C_SYS_VCC", "10uF", "C15850", "CL21A106KAYNNNE", "SYS_VCC", "GND"],
  ["C_OUT_HF", "100nF", "C77014", "GRM155R71E104KE14D", "HOST_5V", "GND"],
  ["C_OUT1", "22uF", "C309062", "CL32B226KAJNNNE", "HOST_5V", "GND"],
  ["C_OUT2", "22uF", "C309062", "CL32B226KAJNNNE", "HOST_5V", "GND"],
  ["C_OUT3", "22uF", "C309062", "CL32B226KAJNNNE", "HOST_5V", "GND"],
  ["C_HOST", "22uF", "C309062", "CL32B226KAJNNNE", "HOST_5V", "GND"],
  ["C_COMP", "10nF", "C100042", "CC0603KRX7R9BB103", "SYS_COMP_RC", "GND"],
  ["C_COMP_HF", "120pF", "C107035", "CC0603JRNPO9BN121", "SYS_COMP", "GND"],
  ["C_UV", "10nF", "C100042", "CC0603KRX7R9BB103", "SYS_UVLO", "GND"],
] as const;

export function Power() {
  return <>
    {/* The two open-drain comparators use the same PD voltage threshold.
        OUTB enables both the adapter channel and charging, OUTA raises the
        source selector current limit only when adapter voltage is present. */}
    <chip name="U_QUAL" footprint="jlcpcb:C2868382" manufacturerPartNumber="TLV6700DDCR"
      supplierPartNumbers={{jlcpcb:["C2868382"]}} {...placements.U_QUAL} schSectionName="Source selection"
      {...pinout("OUTA GND INA INB VDD OUTB", ["EXT_ILIM","GND","PD_SENSE","PD_SENSE","REAR_VBUS","PD_INHIBIT"])}
      pinAttributes={{OUTA:{isOutput:true,canUseOpenDrain:true,isUsingOpenDrain:true},OUTB:{isOutput:true,canUseOpenDrain:true,isUsingOpenDrain:true}}}/>
    <chip name="Q_ILIM" footprint="jlcpcb:C7420339" manufacturerPartNumber="BSS138"
      supplierPartNumbers={{jlcpcb:["C7420339"]}} {...placements.Q_ILIM} schSectionName="Source selection"
      {...pinout("G S D", ["EXT_ILIM","GND","ILIM_SW"])}/>
    <chip name="U_MUX" footprint="jlcpcb:C485916" manufacturerPartNumber="TPS2121RUXR"
      supplierPartNumbers={{jlcpcb:["C485916"]}} {...placements.U_MUX} schSectionName="Source selection"
      {...pinout("OUT1 IN2 CP2 OV2 OV1 PR1 IN1 OUT2 ST ILM SS GND",
        ["SYS_IN","BAT_RAW","GND","GND","PD_INHIBIT","GND","REAR_VBUS","SYS_IN","EXT_SELECTED","MUX_ILIM","MUX_SS","GND"])}
      pinAttributes={{OUT1:{providesPower:true},OUT2:{isPassive:true},ST:{isOutput:true,canUseOpenDrain:true,isUsingOpenDrain:true}}}/>
    <chip name="U_CHG" footprint="jlcpcb:C2842775" manufacturerPartNumber="BQ25303JRTER"
      supplierPartNumbers={{jlcpcb:["C2842775"]}} {...placements.U_CHG} schSectionName="Battery charger"
      {...pinout("VBUS REGN STAT ICHG POL EN TS NC VSET BAT GND1 GND2 SW1 SW2 BTST PMID EP",
        ["REAR_VBUS","CHG_REGN","CHG_STAT_N","CHG_ISET",null,"PD_INHIBIT","CHG_TS",null,"GND","BAT_RAW","GND","GND","CHG_SW","CHG_SW","CHG_BOOT","CHG_PMID","GND"])}
      pinAttributes={{STAT:{isOutput:true,canUseOpenDrain:true,isUsingOpenDrain:true},PMID:{providesPower:true},REGN:{providesPower:true}}}/>
    <inductor name="L_CHG" footprint="jlcpcb:C370436" manufacturerPartNumber="SPH4018H2R2MT"
      supplierPartNumbers={{jlcpcb:["C370436"]}} inductance="2.2uH" {...placements.L_CHG} schSectionName="Battery charger"
      connections={{pin1:net("CHG_SW"),pin2:net("BAT_RAW")}}/>
    {/* EXTVCC floats to select internal bias. VCC only needs its local decoupling capacitor. */}
    <chip name="U_SYS" footprint="jlcpcb:C19272254" manufacturerPartNumber="TPS552892RYQR"
      supplierPartNumbers={{jlcpcb:["C19272254"]}} {...placements.U_SYS} schSectionName="5 V regulator"
      {...pinout("EN MODE PG CC DITH FSW VIN SW1 PGND SW2 VOUT ISP ISN FB COMP CDC AGND VCC BOOT2 BOOT1 EXTVCC",
        ["SYS_UVLO","GND","SYS_PG",null,"GND","SYS_FSW","SYS_IN","SYS_SW1","GND","SYS_SW2","HOST_5V","HOST_5V","HOST_5V","SYS_FB","SYS_COMP",null,"GND","SYS_VCC","SYS_BOOT2","SYS_BOOT1",null])}
      pinAttributes={{VCC:{providesPower:true},VIN:{requiresPower:true},VOUT:{providesPower:true,providesVoltage:5},PG:{isOutput:true,canUseOpenDrain:true,isUsingOpenDrain:true}}}/>
    <inductor name="L_SYS" footprint="jlcpcb:C357169" manufacturerPartNumber="TMPC0503H-4R7MG-D"
      supplierPartNumbers={{jlcpcb:["C357169"]}} inductance="4.7uH" {...placements.L_SYS} schSectionName="5 V regulator"
      connections={{pin1:net("SYS_SW1"),pin2:net("SYS_SW2")}}/>
    {resistors.map(([name, resistance, code, manufacturerPartNumber, a, b]) =>
      <resistor key={name} name={name} resistance={resistance} footprint={"jlcpcb:" + code}
        manufacturerPartNumber={manufacturerPartNumber} supplierPartNumbers={{jlcpcb:[code]}}
        {...placements[name]} pcbStyle={hidden} schSectionName={sectionFor(name)} connections={{pin1:net(a),pin2:net(b)}}/>)}
    {capacitors.map(([name, capacitance, code, manufacturerPartNumber, a, b]) =>
      <capacitor key={name} name={name} capacitance={capacitance} footprint={"jlcpcb:" + code}
        manufacturerPartNumber={manufacturerPartNumber} supplierPartNumbers={{jlcpcb:[code]}}
        {...placements[name]} pcbStyle={hidden} schSectionName={sectionFor(name)} connections={{pin1:net(a),pin2:net(b)}}/>)}
    <connector name="J_BAT_WIRE" pcbStyle={hidden} footprint="kicad:Connector_Wire/SolderWire-0.5sqmm_1x02_P4.6mm_D0.9mm_OD2.1mm"
      {...placements.J_BAT_WIRE} schSectionName="Battery charger"
      {...pinout("BAT_POS BAT_NEG", ["BAT_RAW","GND"])}
      pinAttributes={{BAT_POS:{providesPower:true},BAT_NEG:{isPassive:true}}}/>
    <connector name="J_CHG_NTC" pcbStyle={hidden} footprint="kicad:Connector_Wire/SolderWire-0.1sqmm_1x02_P3.6mm_D0.4mm_OD1mm"
      {...placements.J_CHG_NTC} schSectionName="Battery charger" {...pinout("TS RETURN", ["CHG_TS","GND"])}/>
    <connector name="J_KEY" footprint="kicad:Connector_Wire/SolderWire-0.1sqmm_1x02_P3.6mm_D0.4mm_OD1mm"
      {...placements.J_KEY} schSectionName="Pi dock" {...pinout("KEY RETURN", ["KEY_N","GND"])}/>
  </>;
}

function sectionFor(ref: string) {
  if (/^[RC]_(CHG|STAT|TS|BAT)/.test(ref)) return "Battery charger";
  if (/^[RC]_(QUAL|MUX|ILIM|EXT)/.test(ref)) return "Source selection";
  return ref === "R_KEY_PU" ? "Pi dock" : "5 V regulator";
}
