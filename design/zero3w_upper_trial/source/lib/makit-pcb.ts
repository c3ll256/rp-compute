import pcbConfig from "../pcb.config.json";

const mm = (value: number) => `${value}mm`;
const pcbRules = pcbConfig;

export const silkscreenRules = {
  minTextHeightMm: 0.8,
  minLineWidthMm: 0.15,
  minPadClearanceMm: 0.15,
  sourceTextFontSizeMm: 0.8,
} as const;

export function silkscreenTextProps() {
  return { fontSize: mm(silkscreenRules.sourceTextFontSizeMm) };
}

export function silkscreenGraphicProps() {
  return { strokeWidth: mm(silkscreenRules.minLineWidthMm) };
}

export type PcbNetClass = keyof typeof pcbRules.netClasses;
export type PcbNetRule = {
  class: PcbNetClass;
  nominalWidthMm?: number;
  minimumWidthMm?: number;
  clearanceMm?: number;
  rationale?: string;
  referencePlaneNet?: string;
  escape?: {
    widthMm: number;
    clearanceMm: number;
    maxLengthMm: number;
    componentRefs: string[];
    rationale: string;
  };
};

const netRules = pcbRules.nets as Record<string, PcbNetRule>;

export function ruleForNet(netName: string): PcbNetRule {
  const rule = netRules[netName];
  if (!rule) throw new Error(`Unclassified PCB net: ${netName}`);
  return rule;
}

export function boardPropsFromRules() {
  const manufacturing = pcbRules.manufacturing;
  const absoluteClearance = manufacturing.absoluteMinimumCopperClearanceMm;
  return {
    routingDisabled: true,
    // Layer count reaches the board here and nowhere else: tscircuit turns it
    // into pcb_board.num_layers, which is what gives the generated KiCad file
    // its layer table and its vias the right layer span.
    layers: manufacturing.layers,
    thickness: mm(manufacturing.finishedThicknessMm),
    defaultTraceWidth: mm(manufacturing.defaultTraceWidthMm),
    nominalTraceWidth: mm(manufacturing.defaultTraceWidthMm),
    minTraceWidth: mm(
      Math.min(
        manufacturing.absoluteMinimumTraceWidthMm,
        ...Object.values(pcbRules.netClasses).map((rule) => rule.minimumWidthMm),
        ...Object.values(netRules).flatMap((rule) => [
          rule.minimumWidthMm ?? pcbRules.netClasses[rule.class].minimumWidthMm,
          ...(rule.escape ? [rule.escape.widthMm] : []),
        ]),
      ),
    ),
    minTraceToPadEdgeClearance: mm(absoluteClearance),
    minPadEdgeToPadEdgeClearance: mm(absoluteClearance),
    minViaEdgeToPadEdgeClearance: mm(absoluteClearance),
    minViaHoleEdgeToViaHoleEdgeClearance: mm(absoluteClearance),
    minPlatedHoleDrillEdgeToDrillEdgeClearance: mm(absoluteClearance),
    minBoardEdgeClearance: mm(manufacturing.copperToBoardEdgeMm),
    minViaPadDiameter: mm(manufacturing.via.diameterMm),
    minViaHoleDiameter: mm(manufacturing.via.drillMm),
    pcbStyle: {
      viaPadDiameter: mm(manufacturing.via.diameterMm),
      viaHoleDiameter: mm(manufacturing.via.drillMm),
      silkscreenFontSize: mm(silkscreenRules.sourceTextFontSizeMm),
    },
  };
}

export function netPropsFor(netName: string) {
  const rule = ruleForNet(netName);
  const classRule = pcbRules.netClasses[rule.class];
  return {
    nominalTraceWidth: mm(rule.nominalWidthMm ?? classRule.nominalWidthMm),
    isPowerNet: rule.class === "power" || rule.class === "high_current",
    isGroundNet: rule.class === "ground",
  };
}

export function tracePropsFor(netName: string, options?: { useEscape?: boolean }) {
  const rule = ruleForNet(netName);
  const classRule = pcbRules.netClasses[rule.class];
  const width = options?.useEscape
    ? rule.escape?.widthMm
    : rule.nominalWidthMm ?? classRule.nominalWidthMm;
  if (width === undefined) throw new Error(`No declared escape rule for ${netName}`);
  return { width: mm(width) };
}

export function groundPourPropsFromRules() {
  if (!pcbRules.copperPours.enabled) return [];
  return Object.entries(netRules)
    .filter(([, rule]) => rule.class === "ground")
    .flatMap(([netName]) =>
      pcbRules.copperPours.groundLayers.map((layer) => ({
        name: `${netName}_POUR_${layer.toUpperCase()}`,
        connectsTo: `net.${netName}`,
        layer,
        clearance: mm(pcbRules.copperPours.clearanceMm),
        padMargin: mm(pcbRules.copperPours.padMarginMm),
        traceMargin: mm(pcbRules.copperPours.traceMarginMm),
        boardEdgeMargin: mm(pcbRules.copperPours.boardEdgeMarginMm),
        cutoutMargin: mm(pcbRules.copperPours.cutoutMarginMm),
        removeIslands: pcbRules.copperPours.removeIslands,
      })),
    );
}

export function keepoutPropsFromRules() {
  return pcbRules.keepouts.map((keepout) =>
    keepout.shape === "circle"
      ? {
          key: keepout.name,
          shape: "circle" as const,
          pcbX: keepout.xMm,
          pcbY: keepout.yMm,
          radius: mm(keepout.radiusMm),
          layers: [...keepout.layers],
          allowPlacements: true,
        }
      : {
          key: keepout.name,
          shape: "rect" as const,
          pcbX: keepout.xMm,
          pcbY: keepout.yMm,
          pcbRotation: keepout.rotationDeg ?? 0,
          width: mm(keepout.widthMm),
          height: mm(keepout.heightMm),
          layers: [...keepout.layers],
          allowPlacements: true,
        },
  );
}

export type PcbPlacementProps = {
  pcbX?: number | string;
  pcbY?: number | string;
  pcbLeftEdgeX?: number | string;
  pcbRightEdgeX?: number | string;
  pcbTopEdgeY?: number | string;
  pcbBottomEdgeY?: number | string;
  pcbRotation?: number;
  layer?: "top" | "bottom";
};

export type PlacementSide = "left" | "right" | "top" | "bottom";
export type RowAlign = "center" | "top" | "bottom";
export type ColumnAlign = "center" | "left" | "right";

const signedOffset = (offsetMm?: number) => {
  if (!offsetMm) return "";
  return offsetMm > 0 ? ` + ${offsetMm}mm` : ` - ${Math.abs(offsetMm)}mm`;
};

const withCommonPlacement = (
  base: PcbPlacementProps,
  options?: { rotation?: number; layer?: "top" | "bottom" },
): PcbPlacementProps => ({
  ...base,
  ...(options?.rotation !== undefined ? { pcbRotation: options.rotation } : {}),
  ...(options?.layer !== undefined ? { layer: options.layer } : {}),
});

/** Snap a millimeter coordinate to a clean placement grid (default 0.5 mm). */
export function snapToGrid(valueMm: number, stepMm = 0.5): number {
  return Math.round(valueMm / stepMm) * stepMm;
}

/**
 * Place a component beside another named component's edge using tscircuit's
 * compiled copper/body bounds. Standard KiCad courtyards extend ~0.25-0.5 mm
 * past copper on each side, so the default gapMm (1.6 mm) leaves ~0.6-1.1 mm
 * of clear courtyard-to-courtyard space; raise to 2.0-3.0 mm when traces or
 * vias must pass between parts.
 */
export function placeBeside(
  anchorRef: string,
  side: PlacementSide,
  options?: {
    gapMm?: number;
    align?: "center" | "min" | "max" | "left" | "right" | "top" | "bottom";
    offsetMm?: number;
    rotation?: number;
    layer?: "top" | "bottom";
  },
): PcbPlacementProps {
  const gapMm = options?.gapMm ?? 1.6;
  const align = options?.align ?? "center";
  const offset = signedOffset(options?.offsetMm);

  if (side === "right" || side === "left") {
    const xProp: PcbPlacementProps =
      side === "right"
        ? { pcbLeftEdgeX: `calc(${anchorRef}.maxX + ${gapMm}mm)` }
        : { pcbRightEdgeX: `calc(${anchorRef}.minX - ${gapMm}mm)` };
    const yProp: PcbPlacementProps =
      align === "bottom" || align === "min"
        ? { pcbBottomEdgeY: `calc(${anchorRef}.minY${offset})` }
        : align === "top" || align === "max"
          ? { pcbTopEdgeY: `calc(${anchorRef}.maxY${offset})` }
          : { pcbY: `calc(${anchorRef}.y${offset})` };
    return withCommonPlacement({ ...xProp, ...yProp }, options);
  }

  const yProp: PcbPlacementProps =
    side === "top"
      ? { pcbBottomEdgeY: `calc(${anchorRef}.maxY + ${gapMm}mm)` }
      : { pcbTopEdgeY: `calc(${anchorRef}.minY - ${gapMm}mm)` };
  const xProp: PcbPlacementProps =
    align === "left" || align === "min"
      ? { pcbLeftEdgeX: `calc(${anchorRef}.minX${offset})` }
      : align === "right" || align === "max"
        ? { pcbRightEdgeX: `calc(${anchorRef}.maxX${offset})` }
        : { pcbX: `calc(${anchorRef}.x${offset})` };
  return withCommonPlacement({ ...xProp, ...yProp }, options);
}

/**
 * Return the CCW `pcbRotation` (degrees) that aims a standard 2-pin SMD
 * passive's `pin1` (assumed on `-X` at `0°`) either inward toward the anchor
 * (`inward`, default) or outward away from it (`outward`) on `side`.
 */
export function radialRotationForSide(
  side: PlacementSide,
  pin1Facing: "inward" | "outward" = "inward",
  layer: "top" | "bottom" = "top",
): number {
  const baseDeg =
    side === "right"
      ? 0
      : side === "left"
        ? 180
        : side === "top"
          ? 90
          : 270;
  const facingOffset = pin1Facing === "outward" ? 180 : 0;
  const layerOffset = layer === "bottom" ? 180 : 0;
  return (baseDeg + facingOffset + layerOffset) % 360;
}

/**
 * Place a decoupling cap, pull-up, or series passive directly outside a
 * specific pin/pad of a chip or connector. Default gapMm (1.4 mm) keeps
 * decoupling caps close to the pin while clearing both courtyards with room
 * for fanout. Pass `radial: true` (or `"inward"` / `"outward"`) to orient a
 * 2-pin passive radially toward the pin so its pad connects with zero jog, or
 * `selfRef` + `alignPin` to align a specific pad directly to the anchor pin.
 */
export function placeBesidePin(
  anchorRef: string,
  pinName: string,
  side: PlacementSide,
  options?: {
    gapMm?: number;
    offsetMm?: number;
    fromPinEdge?: boolean;
    radial?: boolean | "inward" | "outward";
    selfRef?: string;
    alignPin?: string;
    rotation?: number;
    layer?: "top" | "bottom";
  },
): PcbPlacementProps {
  const gapMm = options?.gapMm ?? 1.4;
  const offset = signedOffset(options?.offsetMm);
  const edgeTarget = options?.fromPinEdge ? `${anchorRef}.${pinName}` : anchorRef;
  const resolvedRotation =
    options?.rotation !== undefined
      ? options.rotation
      : options?.radial
        ? radialRotationForSide(
            side,
            options.radial === "outward" ? "outward" : "inward",
            options.layer ?? "top",
          )
        : undefined;
  const placementOptions = { ...options, rotation: resolvedRotation };
  const selfRef = options?.selfRef;
  const alignPin = options?.alignPin;
  const alignX =
    selfRef && alignPin
      ? `calc(${anchorRef}.${pinName}.x - (${selfRef}.${alignPin}.x - ${selfRef}.x)${offset})`
      : `calc(${anchorRef}.${pinName}.x${offset})`;
  const alignY =
    selfRef && alignPin
      ? `calc(${anchorRef}.${pinName}.y - (${selfRef}.${alignPin}.y - ${selfRef}.y)${offset})`
      : `calc(${anchorRef}.${pinName}.y${offset})`;

  if (side === "top") {
    return withCommonPlacement(
      {
        pcbX: alignX,
        pcbBottomEdgeY: `calc(${edgeTarget}.maxY + ${gapMm}mm)`,
      },
      placementOptions,
    );
  }
  if (side === "bottom") {
    return withCommonPlacement(
      {
        pcbX: alignX,
        pcbTopEdgeY: `calc(${edgeTarget}.minY - ${gapMm}mm)`,
      },
      placementOptions,
    );
  }
  if (side === "right") {
    return withCommonPlacement(
      {
        pcbLeftEdgeX: `calc(${edgeTarget}.maxX + ${gapMm}mm)`,
        pcbY: alignY,
      },
      placementOptions,
    );
  }
  return withCommonPlacement(
    {
      pcbRightEdgeX: `calc(${edgeTarget}.minX - ${gapMm}mm)`,
      pcbY: alignY,
    },
    placementOptions,
  );
}

/**
 * Place a component at a fixed edge margin from one side of the board.
 */
export function placeFromBoardEdge(
  edge: PlacementSide,
  marginMm: number,
  crossCoordMm: number | string,
  options?: { rotation?: number; layer?: "top" | "bottom" },
): PcbPlacementProps {
  if (edge === "left") {
    return withCommonPlacement(
      { pcbLeftEdgeX: `calc(board.minX + ${marginMm}mm)`, pcbY: crossCoordMm },
      options,
    );
  }
  if (edge === "right") {
    return withCommonPlacement(
      { pcbRightEdgeX: `calc(board.maxX - ${marginMm}mm)`, pcbY: crossCoordMm },
      options,
    );
  }
  if (edge === "top") {
    return withCommonPlacement(
      { pcbX: crossCoordMm, pcbTopEdgeY: `calc(board.maxY - ${marginMm}mm)` },
      options,
    );
  }
  return withCommonPlacement(
    { pcbX: crossCoordMm, pcbBottomEdgeY: `calc(board.minY + ${marginMm}mm)` },
    options,
  );
}

/**
 * Chain a list of named components into one evenly spaced, aligned horizontal
 * row. The first item takes `start`; each subsequent item anchors to the
 * previous item's compiled copper edge. Default gapMm (1.6 mm) leaves clear
 * courtyard-to-courtyard breathing room; use 2.0-2.5 mm when tracks or vias
 * need to pass between parts.
 */
export function placeRow<T extends string>(
  names: readonly T[],
  options: {
    start: PcbPlacementProps;
    direction?: "right" | "left";
    gapMm?: number;
    align?: RowAlign;
    rotation?: number;
    layer?: "top" | "bottom";
  },
): Record<T, PcbPlacementProps> {
  const direction = options.direction ?? "right";
  const gapMm = options.gapMm ?? 1.6;
  const align = options.align ?? "center";
  const result = {} as Record<T, PcbPlacementProps>;
  const first = names[0];
  if (!first) return result;

  result[first] = withCommonPlacement(options.start, options);
  for (let index = 1; index < names.length; index += 1) {
    const prev = names[index - 1]!;
    const name = names[index]!;
    const xProp: PcbPlacementProps =
      direction === "right"
        ? { pcbLeftEdgeX: `calc(${prev}.maxX + ${gapMm}mm)` }
        : { pcbRightEdgeX: `calc(${prev}.minX - ${gapMm}mm)` };
    const yProp: PcbPlacementProps =
      align === "bottom"
        ? { pcbBottomEdgeY: `calc(${first}.minY)` }
        : align === "top"
          ? { pcbTopEdgeY: `calc(${first}.maxY)` }
          : { pcbY: `calc(${first}.y)` };
    result[name] = withCommonPlacement({ ...xProp, ...yProp }, options);
  }
  return result;
}

/**
 * Chain a list of named components into one evenly spaced, aligned vertical
 * column. The first item takes `start`; each subsequent item anchors to the
 * previous item's compiled copper edge. Default gapMm (1.6 mm) leaves clear
 * courtyard-to-courtyard breathing room.
 */
export function placeColumn<T extends string>(
  names: readonly T[],
  options: {
    start: PcbPlacementProps;
    direction?: "down" | "up";
    gapMm?: number;
    align?: ColumnAlign;
    rotation?: number;
    layer?: "top" | "bottom";
  },
): Record<T, PcbPlacementProps> {
  const direction = options.direction ?? "down";
  const gapMm = options.gapMm ?? 1.6;
  const align = options.align ?? "center";
  const result = {} as Record<T, PcbPlacementProps>;
  const first = names[0];
  if (!first) return result;

  result[first] = withCommonPlacement(options.start, options);
  for (let index = 1; index < names.length; index += 1) {
    const prev = names[index - 1]!;
    const name = names[index]!;
    const yProp: PcbPlacementProps =
      direction === "down"
        ? { pcbTopEdgeY: `calc(${prev}.minY - ${gapMm}mm)` }
        : { pcbBottomEdgeY: `calc(${prev}.maxY + ${gapMm}mm)` };
    const xProp: PcbPlacementProps =
      align === "left"
        ? { pcbLeftEdgeX: `calc(${first}.minX)` }
        : align === "right"
          ? { pcbRightEdgeX: `calc(${first}.maxX)` }
          : { pcbX: `calc(${first}.x)` };
    result[name] = withCommonPlacement({ ...xProp, ...yProp }, options);
  }
  return result;
}

export { pcbRules };
