import { boardFrame, outline, placements } from "./layout";
import { Interfaces } from "./interfaces";
import { DedicatedInput } from "./rear-dock";
import { Power } from "./power";
import { boardPropsFromRules, groundPourPropsFromRules, keepoutPropsFromRules, netPropsFor, pcbRules } from "./lib/replicator-pcb";

// Pin numbers are JP4 physical contacts, per Orange Pi V1.2 sheet 18.
// The host provides the low-current 3.3 V IO domain. The regulated host output is separate from the native DP/data port.
// The lower compute board faces upward. The hand-soldered socket is fitted
// from below; pin 1 must land on the right end of the +Y row. JP4 contacts 2 and 4 share the regulated 5 V supply.
const host: Record<string,string> = {
  1:"V3V3_PI",2:"HOST_5V",4:"HOST_5V",3:"SDA",5:"SCL",6:"GND",9:"GND",11:"RDY",12:"BCLK",
  13:"NRST",14:"GND",15:"KEY_N",16:"LCD_COM",17:"V3V3_PI",18:"EXT_SELECTED",
  19:"SPI3_MOSI",20:"GND",22:"DISP_CMD",23:"SPI3_CLK",24:"SPI3_CS0",
  25:"GND",30:"GND",34:"GND",35:"WS",36:"SYS_PG",38:"MIC_SD",39:"GND",40:"AMP_DIN",37:"CHG_STAT_N"
};
const hostPins=Array.from({length:40},(_,i)=>"P"+(i+1));
const hostGroundPins = hostPins.filter((_, i) => host[i + 1] === "GND");
const unused=Array.from({length:40},(_,i)=>i+1).filter(i=>!host[i]).map(i=>"P"+i);
export default () => <board width={boardFrame.width} height={boardFrame.height} center_x={boardFrame.centerX} center_y={boardFrame.centerY} outline={outline} {...boardPropsFromRules()}>
  {Object.keys(pcbRules.nets).map(n=><net key={n} name={n} {...netPropsFor(n)}/>)}
  {keepoutPropsFromRules().map(k => <keepout {...k}/>)}
  {groundPourPropsFromRules().map(p=><copperpour key={p.name} {...p}/>)}
  {["DC input","Source selection","Battery charger","5 V regulator","LCD interface","Pi dock","Touch and audio"].map(n=><schematicsection key={n} name={n}/>)}
  {[[30,2.5],[-32.2,3.5]].map(([x,y],i)=><hole key={i} name={"H_PWR"+i} pcbX={x} pcbY={y} diameter="2.4mm"/>)}
  {[-29,29].map(x=><hole key={x} name={x<0?"H_REAR_L":"H_REAR_R"} pcbX={x} pcbY={46} diameter="2.4mm"/>)}
  <chip name="J_HOST" layer="bottom" footprint="vendor:KiCad_PinSocket_2x20_P2.54mm_GenericH8"
    cadModel={{stepUrl:"./source/models/generic_40pin-nominal.step",modelOriginPosition:{x:-1.27,y:-24.13,z:0},modelUnitToMmScale:1,modelBoardNormalDirection:"z+"}}
    pinLabels={Object.fromEntries(hostPins.map((n,i)=>["pin"+(i+1),n]))}
    schPinArrangement={{
      leftSide: hostPins.filter((pin, i) => i % 2 === 0 && !hostGroundPins.includes(pin)),
      rightSide: hostPins.filter((pin, i) => i % 2 === 1 && !hostGroundPins.includes(pin)),
      bottomSide: hostGroundPins,
    }}
    connections={Object.fromEntries(Object.entries(host).map(([k,n])=>["P"+k,"net."+n]))}
    noConnect={unused} pinAttributes={{P1:{providesPower:true,providesVoltage:3.3},P2:{requiresPower:true,requiresVoltage:5},P4:{isPassive:true},P17:{isPassive:true},P6:{providesGround:true},P16:{isOutput:true},P12:{isOutput:true},P35:{isOutput:true},P40:{isOutput:true},P23:{isOutput:true},P19:{isOutput:true},P22:{isOutput:true},P24:{isOutput:true}}}
    {...placements.J_HOST} schSectionName="Pi dock"/>
  <DedicatedInput/><Power/><Interfaces/>
</board>;
