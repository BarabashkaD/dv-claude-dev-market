# Editable joint construction

## One interface frame

Reuse existing driving dimensions, units and named datums. Place the interface frame in the seated pose. Record its origin, insertion tangent, flex direction and transverse axis. For a hinged cover, store hinge axis and centre separately. Keep assembly transforms distinct from the coordinate system used to print individual parts.

Use the existing Spreadsheet or a [VarSet](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Std_VarSet.md) for common controls, then a fully constrained master section or layout with named points for each pair. Anchor to origin planes, stable construction axes or local coordinate systems. Avoid locking design intent to a transient face/edge number. Use a [SubShapeBinder](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_SubShapeBinder.md) to bring only required upstream geometry into each Body. Verify its placement with a known point in each coordinate frame. Neither finished Body should drive the other.

| Design input | FreeCAD implementation | Check after editing |
|---|---|---|
| Pair identity and placement | Named layout positions and signed offsets. Map to each Body in its own local frame. | Same station and orientation in the seated assembly even when Body origins differ |
| Arm section and hook | Named length constraints for root, tip, span, projection and radius. Angles referenced to the stated directions. | Actual free span, remaining root and load line after blends |
| Flex space and stop | Relief pockets, a separate stop with an explicit gap and a release access cut | Stop does not obstruct entry or normal release. Verify moving envelope, including nearby components |
| Receiver | Opening dimension derived from the engaging feature and side allowance. Retaining land constrained from the assembly datum. | Available engagement, residual wall, edge distance, axial play and ability to seat |
| Derived results | Measure after rebuild and write back to the specification separately | Avoid circular expressions from a measured result to its own driver |

## Build one complete pair

1. Use sketches on stable datums. Name key constraints and fully constrain the intended degrees of freedom. Record the original Tip for each target Body.
2. For a beam use a connected Pad for the arm and hook or sketch the entire curved profile. Leave a real connection through the root. Cut slots and clearance with bounded Pockets. Keep the blended root and avoid a notch at the slot end. Confirm that a fillet, supporting rib or uncut strip has not shortened the spring.
3. Add the receiver ledge or cut a window in the other part using the same station. Build the backing wall, stop and release access. Measure the actual overlap and residual material in section. Keep the two physical parts separate.
4. For a folded arm, dimension both spans, the bend and leg gap. For a torsion rocker, model the bar axis, anchors, levers, stops and sweep. For continuous rings use concentric revolved profiles with diametral controls. For slotted rings pattern reliefs about the real axis and check the finger roots.
5. Recompute editable features, check the solver, Tip, connected solids, validity and section before repeating. Resolve failed references or narrow slivers at the source. Keep the working spring clear of screw-support defaults.

## Duplicate or vary

| Intent | Tool and boundary |
|---|---|
| Symmetric pair | [Mirrored](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_Mirrored.md) on each Body's local operations using the common plane. Check handedness and release direction. |
| Equal pitch or angular spacing | [LinearPattern](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_LinearPattern.md) or [PolarPattern](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/PartDesign_PolarPattern.md) with shared occurrence count and axis. Include the original once. Verify actual positions and full-circle spacing. |
| Combined transformations | Use MultiTransform within each Body. Check which additive, subtractive and dress-up operations can be transformed on this version. Put unsupported blends into the source profile or apply them locally afterward. |
| One station differs | Use independently placed features with shared shape expressions and a local override for the exceptional pair. Remove that station from any regular pattern without leaving duplicate geometry. |
| Removable clip is a separate part | Use an [App::Link](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Std_LinkMake.md) for a linked instance. For an integral clip repeat the relevant features inside its Body. |

### Example with two independently adjustable pairs

For two equal 6 mm hook widths, 0.25 mm per-side gap and X positions −18 and +18 mm, define these expressions using the actual internal object name. Use Length for positive sizes, Distance for signed offsets and Integer for counts. If the hook is wider than the beam, drive the receiver from the hook's maximum transverse envelope.

```text
LeftWidth   = SnapParams.BeamWidth
RightWidth  = SnapParams.BeamWidth + SnapParams.RightWidthDelta
LeftPocket  = SnapParams.LeftWidth + 2 * SnapParams.SideGap
RightPocket = SnapParams.RightWidth + 2 * SnapParams.SideGap
LeftX       = -SnapParams.HalfSpan
RightX      = SnapParams.HalfSpan + SnapParams.RightShift
```

Use each X value for both matching features. A centred feature with a corner-based placement needs X minus half its own width. With common width 7 mm both openings measure 7.5 mm. With a further right-only width delta of 0.5 mm and shift of 2 mm, the right width becomes 7.5 mm, its opening 8 mm and its centre +20 mm. Left remains 7 mm wide at −18 mm with a 7.5 mm opening. If the two bodies have different placements, convert each point through the inverse Body placement before assigning local coordinates.
