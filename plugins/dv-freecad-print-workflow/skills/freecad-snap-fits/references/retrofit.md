# Retrofitting an accepted model

## Capture before changing

- Establish the authoritative file or live document, its revision and any unsaved work. Use a recoverable baseline and a separate candidate. Preserve the tree, external links, original placements, print configuration and visible part choices.
- Record the current state of the relevant features, solver messages, Tips, solids, dimensions and any pre-existing failures. In a parametric working document measure the recomputed snapshot. Avoid rebuilding accepted static assembly history merely to measure it.
- In the assembly frame mark permitted additions and removals for **each part and station**. Set explicit acceptance tolerances for geometric comparisons. Record expected volume and area changes if applying the zone method. For a moved feature include both the old site and the new site.
- Identify protected datums and constraints independently of the edit zones. Examples include the hinge axis and limits, seam, feet, outside dimensions, PCB keep-outs, tool envelope and extraction path. A void reserved for flex or access does not authorize cutting a nearby rib.

## Choose the branch

| Input | Action |
|---|---|
| Editable native Body | Reuse existing parameters and sketches where they express the intended change. Otherwise append a small named feature chain at the verified Tip. Inspect downstream links before changing earlier nodes. Recompute affected dependencies. |
| Finished BRep or STEP | Follow [zone edits](../../freecad-zone-edit/SKILL.md) on a copy. Establish baseline values and disjoint boxes, check site equivalence, replace only intended zones and retain original registration. Preserve the source separately. |
| Snapshot of an accepted assembly | Verify edited part shapes outside the snapshot. Replace only the targeted static shapes in the copy without recomputing accepted assembly history. Compare placements, visibility and shape identities after reopening. Keep the editable parts separate. |
| Linked instance | Check every use of the source. If only one instance should change, isolate the variant and redirect only the authorized instance. |
| Mesh only | Check units, scale and manifold quality. Obtain a usable solid or reconstruct the interface on a separate copy before relying on BRep operations. State any conversion uncertainty. |

## Prove locality

For each physical part compare baseline B and candidate C in the same frame. Let A be the union of its allowed addition zones and R its allowed removal zones. Compute positive and negative differences separately.

- Added outside scope = volume of (C minus B) minus A, with both subtractions applied to shapes before measuring.
- Removed outside scope = volume of (B minus C) minus R, using the same convention.

Use valid solid results and the project's volume tolerance in mm³. Report both numbers for each part. A failed Boolean, invalid shape or inconsistent frame makes this check inconclusive. Equal total volumes do not establish locality. Recheck protected surfaces and minimum walls even inside a permitted zone. On a finished solid also apply the [zone guards](../../freecad-zone-edit/references/guards.md).

When subtracting a fully contained solid gives an empty or ambiguous kernel result, cross-check by intersection volumes. For disjoint zones, let I be the valid intersection of B and C. Added material outside the allowed zones equals V(C) − V(I) − Σ[V(C ∩ Aᵢ) − V(I ∩ Aᵢ)]. Use B and the removal zones for the opposite direction. Verify operands, frame and intersections, merge overlapping zones first and flag large cancellation errors. Never treat a kernel error as proof of zero difference.

Try another station or mechanism if the flex corridor conflicts. If all options violate protected geometry, identify the exact conflict and seek the needed scope decision before changing it. Discard a failing candidate, preserve the last accepted revision and report what failed.
