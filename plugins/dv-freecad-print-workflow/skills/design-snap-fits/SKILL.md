---
name: design-snap-fits
description: Select, size, check or troubleshoot plastic snap-fit joints for printed parts in any CAD system. Use for snap hooks, cantilever tabs, torsion latches, annular beads, breakage, hard closure, loose retention, защёлки, язычки, ответные карманы and замки крышек. Cover both mating parts, tolerances, FDM and release. Works without FreeCAD.
---

# Design a snap-fit pair

Give the user the smallest useful result for the request. For an assessment, measure or calculate without editing. For a design, produce dimensions for both parts and identify what still needs testing. A hinge, locating pin or bolted cover alone is no reason to add a latch.

## Start from the assembly

1. Identify the revision, moving part, closed stop, insertion path and whether release uses a finger, tool, reverse slide or destructive removal. Default to a releasable proposal if disassembly is likely. Confirm one-way retention before making it permanent.
2. Reuse known dimensions, material, orientation, printer profile, force targets, service temperature, time under load and cycle count. Prioritize missing facts that change the mechanism or fit. Record unknowns and proceed with bounded geometric work.
3. For a retrofit, reserve local add and cut zones on each part. Protect datums, hinge travel, clearances, existing supports, contents and access. Prefer moving or changing the latch over disturbing accepted features. Report the specific conflict before any out-of-scope edit.
4. Draw or describe a section through the path of contact. Identify the root, load point, flex direction, lead-in, retaining face, receiving edge, stop and release access. Use the real arc on a pivoted lid.

## Size and iterate

- Select the mechanism and calculate using [mechanics](references/mechanics.md). Check the worst interference and minimum retained overlap separately. Allocate travel if both parts flex. Check the entire envelope of deflection, including release and spring return.
- Use the [shared specification and example](references/snap-fit-spec.md) for parameter names, provenance and handoff. Keep the ordered part pair and joint ID stable. For a simple answer give the relevant fields inline. Transfer a versioned record when an agent or revision changes.
- Review [FDM and test guidance](references/fdm-validation.md). If the allowable strain, secant modulus or friction is unknown, report which outputs are conditional and give a practical coupon test. Never present molded data as a printed material qualification.
- For requested FreeCAD edits, pass the current specification to [freecad-snap-fits](../freecad-snap-fits/SKILL.md). Compare its measured return with the assumed section. Recalculate only affected cases. Close with the selected dimensions, remaining limits, predicted forces where justified, and evidence still needed.

## Offline source guide

Consult only relevant sections of [Bayer, Snap-Fit Joints for Plastics](references/bayer/Plastic_Snap_fit_design.md). Search for `id="p16"` or `id="fig-19"` and stop at the next page marker. Use pp. 3–7 for selection, 8–17 for beams, 18–19 for torsion, 20–23 for rings, 24 for shared travel and 25 for notation.

Use the [figure index](references/bayer/README.md), [original page views](references/bayer/Original_pages.md) and [engineering notes](references/bayer/Snap_fit_engineering_notes.md) for measured plots, equations and checks. Read [source discrepancies](references/bayer/Snap_fit_engineering_notes.md#issues) before using a disputed equation. Cite page, figure or table, units and assumptions. Preserve printed arithmetic when reproducing an example and label any recalculation separately.
