---
name: freecad-snap-fits
description: Measure, add, duplicate, move, repair or verify snap hooks and matching catches in a new or existing FreeCAD assembly, FCStd or imported STEP solid. Use for snap-fit retrofits, latch pairs, arrays, защёлки, язычки and ответные пазы in FreeCAD. Preserve accepted geometry, hinge travel and editability. For sizing alone use design-snap-fits.
---

# Integrate both sides of a snap in FreeCAD

Work on the requested revision and task only. A question about feasibility or motion permits measurement and reporting. Edit geometry when requested. Keep one source of engineering dimensions for both sides.

## Choose the execution route

Follow [cad-print-workflow](../cad-print-workflow/SKILL.md) for design decisions, local refinement, the handoff to printing and authorization. Check [versions and available methods](../cad-print-workflow/references/current-documentation.md) before using a new method.

- Use [headless analysis](../freecad-headless-analysis/SKILL.md) for measurements, sections and offline geometry checks. For a finished solid also follow [zone edits](../freecad-zone-edit/SKILL.md).
- For a user-facing FCStd, apply or verify and save the feature work in a [separate GUI macro run](../freecad-gui-macro/SKILL.md). A headless test file is intermediate evidence only.
- Use [MCP](../freecad-mcp-operations/SKILL.md) for live selection, unsaved edits and work that requires the user's window. Keep GUI access serialized. Never run a competing GUI macro alongside a live session.

## Execute the pair

1. **Inspect.** For an existing part, use [retrofit checks](references/retrofit.md) before editing. Record the assembly transform, part IDs, Tips, links, closed pose and actual path. Map each instance to its own permitted add and cut zones. Identify the free space needed for motion separately.
2. **Resolve geometry.** Load the [shared SnapFitSpec](../design-snap-fits/references/snap-fit-spec.md). If absent or inconsistent, give the measured envelope to [design-snap-fits](../design-snap-fits/SKILL.md). Preserve intentional manual edits and refresh stale predictions. Skip repeated sizing for a current, sufficient specification. For a source check, use the [same Bayer guide](../design-snap-fits/references/bayer/Plastic_Snap_fit_design.md) and [notes](../design-snap-fits/references/bayer/Snap_fit_engineering_notes.md#issues).
3. **Build.** Use [parametric pair construction](references/parametric-pair.md) for the common datum, beam or other compliant element, receiver, travel relief and stop. Validate one complete pair before repeating. Pattern only when both sides and their surroundings agree.
4. **Check.** Follow [motion and edit tests](references/motion-checks.md). Check both sides after every affected edit. Return measured overlap, working stroke, access, gaps, wall minima and interference events by pair. Mark unavailable results and recalculate if the actual section changes the prediction.
5. **Hand back.** List changed objects and parameters, where to adjust size and position, protected functions, deviations and remaining checks. Keep the native source editable. Export only requested physical parts after the applicable readiness checks. Preserve the design round and avoid launching a slicer after each local remark.
