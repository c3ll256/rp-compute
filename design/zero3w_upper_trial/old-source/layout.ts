import type { PcbPlacementProps } from "./lib/makit-pcb";
import movablePlacements from "./placements.json";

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


const at = (pcbX: number, pcbY: number, pcbRotation = 0): PcbPlacementProps => ({
  pcbX,
  pcbY,
  pcbRotation,
});

// Case, cable, harness and acoustic datums, in enclosure coordinates.
const fixed = {
  J_DC_IN: { ...at(-9, 52.815, 180), layer: "top" },
  J_HOST: { ...at(0, 28.45, 270), layer: "bottom" },
  J_LCD: { ...at(0, 7.81), layer: "top" },
  J_TP: { ...at(-21, 9.75), layer: "top" },
  J_SPK: { ...at(-12, 3.6), layer: "top" },
  J_KEY: { ...at(-22, 45), layer: "top" },
  J_CHG_NTC: { ...at(6.8, 44.65), layer: "top" },
  U_MIC: { ...at(-32, 15), layer: "top" },
} satisfies Record<string, PcbPlacementProps>;

// USB input, charger and source selector are behind the host socket.
// The 5 V converter is ahead of its right end, with the bootstrap capacitors
// alongside the two switch connections. Keep both front FPC openings accessible.
export const placements: Record<string, PcbPlacementProps> = {
  ...movablePlacements,
  ...fixed,
};
