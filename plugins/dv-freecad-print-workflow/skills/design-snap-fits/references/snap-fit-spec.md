# SnapFitSpec v1

One record describes one matched design and its instances. Use stable joint IDs and an ordered pair of part IDs. Keep the model revision and measurement frame with every handoff. Use mm for distances, degrees for drawing angles, N for forces, MPa for moduli and dimensionless strain fractions. State both datum and sense for angles. Declare per-side, radial or diametral values explicitly.

## Record

| Block | Producer | Contents |
|---|---|---|
| `context` | Assembly owner | Revision, part IDs, units, coordinate frame, closed pose, allowed zones per part, protected functions and trajectory |
| `requirements` | Designer | Disassembly action, force targets, direction, cycles, temperature and dwell, material and print settings per part, deviations and their sources |
| `design` | Designer | Mechanism, applicable fields below, common drivers, instance overrides, clearances, stops and parameter bounds |
| `prediction` | Designer | Method, travel by phase and member, minimum overlap, strain, allowable limits, forces, assumptions and unresolved checks |
| `asBuiltCAD` | CAD agent | Revision, actual dimensions after editing, placements, number of pairs, wall minima, clearances, first/critical contact and interference checks |
| `test` | Physical trial | Specimen identity, measured sizes, loads, cycles, residual set and failures. Leave empty pending a trial. |

## Shared clip parameters

Keep these names when available. Map existing editable inputs by meaning. Mark derived values and avoid adding a second driver for a dimension. Use only applicable fields.

| Parameter | Definition |
|---|---|
| `ClipStyle`, `ClipOwner`, `FlexDirection` | Cantilever or another justified integral form, owning part and working flex direction. |
| `BeamFreeLength`, `BeamWidth` | Unrestrained beam length and width. |
| `BeamRootThickness`, `BeamTipThickness` | Thickness distribution; derive tip thickness from a taper ratio if that is the selected driving mode. |
| `HookProjection`, `HookEngagement` | Hook protrusion and effective overlap with the catch when assembled. |
| `EntryRampAngle`, `ReleaseFaceAngle` | Lead-in and release/retaining face inclinations, with their angular datums declared. |
| `CatchOpeningSize`, `CatchLocation`, `CatchWallThickness` | Receiving window/ledge geometry and retained material. |
| `FreeFlexGap`, `OvertravelStopGap` | Space for working motion and an optional limit against excess deflection. |
| `ClipRootRadius`, `HookEdgeRadius` | Flexible root and hook treatments, selected for the clip geometry and material. |
| `ClipCount`, `ClipPositions` | Number and locations. |
| `ReleaseAccessWidth`, `ReleaseAccessDepth` | Finger/tool access where the clip must be reusable. |
| `RetainedPreload` | Intended assembled deflection; zero or nonzero must be deliberate and checked for creep. |

- For a beam, measure length to the contact force line. Track changes of that line through closure. Document root and tip widths separately for width taper. Measure projection from the arm, effective engagement from the seated contact edges and residual deflection from the unloaded shape. Express `RetainedPreload` as displacement here. Store force separately.
- Give `ClipPositions` a signed local frame and stable per-pair IDs. Derive count from explicit positions, or generate positions from count, start and spacing. For overrides use an instance ID, parameter, local value and reason. Change the matched receiver with its hook.
- Extend the record as needed with U-leg lengths and bend radius, torsion axis and bar/lever dimensions, or ring diameters, end distance and sector slots. See [mechanics](mechanics.md).
- Distinguish a specified target from predictions and actual readings. Record evidence such as a source page, measurement, assumed prototype value or coupon ID. For unknown results use `null` and the missing input. Never convert unmeasured values to zero.

## Example handoff for two identical hooks

Illustrative geometry in a closed-lid frame. This is a preliminary sizing record for a new design. Positions are centres along X. Motion is along negative Z. A section study supplied the worst travel and minimum overlap independently. The example assumes a rigid receiver and a straight constant section.

```json
{
  "schema": "SnapFitSpec/1",
  "context": {
    "revision": "demo-r1",
    "parts": ["base", "lid"],
    "frame": "closed lid, origin at front seam midpoint, +X right, +Y inward, +Z up",
    "path": "slide along -Z to the seated stop",
    "units": "mm, deg, N, MPa, strain fraction",
    "zones": {"base": ["root-L", "root-R"], "lid": ["lip-L", "lip-R"]},
    "protected": ["locator pins", "seat"]
  },
  "requirements": {
    "release": "finger push inward before lifting",
    "process": "FDM, coupon pending",
    "cyclesTarget": 100,
    "material": null
  },
  "design": {
    "ClipStyle": "constant rectangular cantilever",
    "ClipOwner": "base",
    "FlexDirection": "+Y",
    "ClipPositions": {"L": -18, "R": 18},
    "ClipCount": 2,
    "BeamFreeLength": 20, "BeamWidth": 6,
    "BeamRootThickness": 1.6, "BeamTipThickness": 1.6,
    "ClipRootRadius": 0.8,
    "HookProjection": 1.0, "HookEngagement": 0.6,
    "FreeFlexGap": 1.4, "RetainedPreload": 0,
    "sideGapEach": 0.25, "CatchOpeningSize": {"width": 6.5}
  },
  "prediction": {
    "source": "illustrative section envelopes, not measured",
    "entryTravelMax": 1.0, "releaseTravelMax": 0.9,
    "engagementMin": 0.4, "nominalPeakStrain": 0.00597,
    "allowableStrain": null, "entryForce": null,
    "pending": ["release access and angle", "process limits", "secant modulus", "friction"]
  },
  "asBuiltCAD": null,
  "test": null
}
```

Check the width relation 6 + 2 × 0.25 = 6.5 mm and nominal beam strain 1 × 1.6 / (0.67 × 20²) ≈ 0.00597. Complete the missing geometry and zones before editing. If a revision, material, position, orientation or contact changes, invalidate dependent results and remeasure before reusing the record.
