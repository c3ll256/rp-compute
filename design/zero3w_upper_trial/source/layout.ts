// Enclosure XY coordinates in mm. Origin is the case centre. +Y is rear.
// The forward edge clears the display latch while following the front mounting pair.
// The tapered outer ends clear the floor screw posts during withdrawal.
// The charge connector tongue retains its original seating datum.
const outlinePoints = [
  [-35.55, -1.85],
  [-35.5108, -2.1476],
  [-35.3959, -2.425],
  [-35.2132, -2.6632],
  [-34.975, -2.8459],
  [-34.6976, -2.9608],
  [-34.4, -3],
  [34.4, -3],
  [34.6976, -2.9608],
  [34.975, -2.8459],
  [35.2132, -2.6632],
  [35.3959, -2.425],
  [35.5108, -2.1476],
  [35.55, -1.85],
  [35.55, 48.85],
  [35.5108, 49.1476],
  [35.3959, 49.425],
  [35.2132, 49.6632],
  [34.975, 49.8459],
  [34.6976, 49.9608],
  [34.4, 50],
  [31.7, 50.55],
  [30.6, 51.65],
  [30.6, 53.8],
  [29.85, 54.55],
  [-2.85, 54.55],
  [-2.85, 56.8],
  [-15.15, 56.8],
  [-15.15, 54.55],
  [-29.85, 54.55],
  [-30.6, 53.8],
  [-30.6, 51.65],
  [-31.7, 50.55],
  [-34.4, 50],
  [-34.6976, 49.9608],
  [-34.975, 49.8459],
  [-35.2132, 49.6632],
  [-35.3959, 49.425],
  [-35.5108, 49.1476],
  [-35.55, 48.85],
] as const;

export const outline = outlinePoints.map(([x, y]) => ({ x, y }));
export const boardFrame = {
  width: Math.max(...outline.map(p => p.x)) - Math.min(...outline.map(p => p.x)),
  height: Math.max(...outline.map(p => p.y)) - Math.min(...outline.map(p => p.y)),
  centerX: 0,
  centerY: (Math.max(...outline.map(p => p.y)) + Math.min(...outline.map(p => p.y))) / 2,
};


type Placement = { pcbX: number; pcbY: number; pcbRotation: number };
const at = (pcbX: number, pcbY: number, pcbRotation = 0): Placement => ({ pcbX, pcbY, pcbRotation });
const near = (p: Placement, dx: number, dy: number, rotation = 0) =>
  at(p.pcbX + dx, p.pcbY + dy, rotation);

const pd = at(-11, 44, 180);
const qualifier = at(-8, 36, 180);
const charge = at(1.0, 47.0, 180);
const mux = at(9.5, 36.25, 180);
const rail = at(18.5, 41.75);
const amp = at(-18, 18, 180);
const lcd = at(0, 7.81);

export const placements: Record<string, Placement> = {
  J_DC_IN: at(-9, 52.815, 180), J_HOST: at(0, 28.45, 270),
  J_LCD: lcd, J_TP: at(-21, 9.75), J_SPK: at(-26, 16, 90),
  U_MIC: at(-32, 15), J_BAT_WIRE: at(26, 34, 90),
  J_KEY: at(-20.25, 42), J_CHG_NTC: at(-27.25, 21, 180),

  U_DC_PD: pd, C_DC_PD: near(pd, 2.55, 2.75, 90),
  R_DC_ISET: near(pd, 3.8, 0.15), R_DC_VSET: near(pd, 3.8, -1.8),
  U_QUAL: qualifier, C_QUAL: near(qualifier, -3.2, 0, 90),
  R_QUAL_T: near(qualifier, 3.85, 1), R_QUAL_B: near(qualifier, 3.85, -1),
  R_QUAL_O1: near(qualifier, -3, -3.05), R_QUAL_O2: near(qualifier, 0.5, -3.05),
  R_QUAL_PU: near(qualifier, 0, 3.4), R_GATE_PD: near(qualifier, 3.5, 3.4),

  U_CHG: charge, L_CHG: near(charge, 5.8, -2),
  C_CHG_BOOT: near(charge, 4.15, 1.6), C_CHG_PM: near(charge, 6, 3.95, 180),
  C_CHG_IN: near(charge, -1, 6, 180), C_CHG_REGN: near(charge, 1.25, 3.6),
  C_BAT: near(charge, 0.45, -3.75), R_CHG_I: near(charge, -6.75, -0.15, 180),
  R_STAT_PU: near(charge, -4.1, 2.0, 90), R_TS_T: near(charge, -1.05, -6.15),
  R_TS_B: near(charge, -1.55, -8.2, 180),

  U_MUX: mux, C_MUX_EXT: near(mux, -1.6, -2.9), C_MUX_BAT: near(mux, 0.5, 3.2),
  C_MUX_SS: near(mux, 3.3, 4.8, 90), Q_ILIM: near(mux, -5.45, -2.35),
  R_ILIM_EXT: near(mux, -3.7, 0.65, 180), R_ILIM_BAT: near(mux, -3.8, 5, 180),
  R_EXT_PU: near(mux, -4.3, 2.75),

  U_SYS: rail, L_SYS: near(rail, 0, 7.4),
  C_SYS_BOOT1: near(rail, -1.25, 3.2), C_SYS_BOOT2: near(rail, 1.25, 3.2, 180),
  C_SYS_HF: near(rail, -1.25, -3.05), C_OUT_HF: near(rail, 1.25, -3.05, 180),
  C_SYS1: near(rail, -3.3, -5.55), C_SYS2: near(rail, -3.3, -9.25),
  C_SYS_VCC: near(rail, 5.6, 3.3),
  C_OUT1: near(rail, 3.15, -5.55, 180), C_OUT2: near(rail, 3.15, -9.25, 180),
  C_OUT3: near(rail, 10.7, -12.35), C_HOST: at(21.59, 22, 270),
  R_FB_T: near(rail, 4.667, -2.25, 90), R_FB_B: near(rail, 10.6, -0.85),
  R_COMP: near(rail, 8.5, 1.25), C_COMP_HF: near(rail, 4.9, -0.05),
  C_COMP: near(rail, 12.1, 1.25), R_FSW: near(rail, -4, -2.8, 180),
  R_UV_T: near(rail, -5.5, 6), R_UV_B: near(rail, -5.5, 8, 180),
  C_UV: near(rail, -8.2, 6.85, 90), R_PG_PU: at(-19, 34),

  R_KEY_PU: at(-20.25, 45.5), U_AMP: amp,
  C_AMP_HF: near(amp, -0.8, -3.3), C_AMP_BULK: near(amp, 5.25, -6.5),
  R_GAIN: near(amp, 3.5, 0, 90), R_SPK_P: at(-21.3, 22.75, 180), R_SPK_N: at(-12.75, 22.7),
  C_MIC: at(-32, 18.3), R_MIC_SD: at(-32, 11.55),
  R_TP_SDA: at(-24, 2.75, 90), R_TP_SCL: at(-22, 2.75, 90),
  R_TP_RST: at(-20, 2.75, 90), R_TP_RDY: at(-18, 2.75, 90),
  RN_LCD: near(lcd, 1.5, 5.94), R_OFF_DISP: at(-6, 15, 90),
  C_LCD_A: at(-2.3, 11.95, 180), C_LCD_D: at(-2.3, 16.8, 180),
};
