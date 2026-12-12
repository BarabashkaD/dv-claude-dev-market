# Motion and edit checks

## Distinguish interference and travel

1. Register the actual physical parts. Exclude construction tools, Binders, hidden originals and alternate configurations from the physical collision set. See [collision scope](../../freecad-headless-analysis/references/collision-scope.md).
2. Sample the real assembly path from open through first contact, peak stroke, crest crossing, return and full seating. For a hinged lid rotate the lid about its existing pivot including the receiver. Use finer steps near contact changes and report the sampling resolution. Discrete samples alone cannot prove collision-free continuous travel.
3. Separate intended contact on the ramp from blocked motion at walls, tools or contents. Measure required local clearance at each event. A rigid overlap at entry identifies where compliance is needed. To claim passage, check a justified deflected envelope or a tested trajectory. Moving a whole Body sideways does not simulate beam bending.
4. At the stop measure actual working overlap, residual flex, lateral, axial and end gaps, root clearance and material supporting the catch. Apply the real release action and follow the reverse path through full opening. Check access, finger or tool stroke, stop limits and any remaining preload. Repeat on credible tight and loose tolerance combinations. Report the controlling pose and pair.
5. Return actual values and bounds to the design record. If the nominal surface differs from the intended shape or alignment, rerun affected engineering checks.

## Edit and regression sequence

During each local edit check the affected geometry, interfaces and allowed zones. At round closure or when a complete validation is requested, use a disposable parameter-test copy.

- Set one common width and confirm all matching openings update with the correct per-side allowance.
- Move only the right station. Check its two centres, the unmodified left pair and the changed areas at both old and new right positions.
- Adjust one pair's width, a parent wall and, where relevant, pattern count. Change one independent input at a time. Check both Tips, sketch state, support links, solid count and unintended cross-body dependencies after each rebuild.
- Restore nominal values. Save a candidate and reopen it via the applicable route. Confirm no broken expressions, unexpected placements, missing instances or extra solids. Recheck the critical section and motion. Verify physical output bodies, scale and closed meshes for requested exports.

For an organizer with a hinged lid, check hinge centre and full range, feet, outside envelope, clearance around each tool and its extraction path. Test closed retention and unlocking independently from the hinge's own retention. Keep numerical checks separate from visual review, slicing and printed endurance. Report every unperformed check as NOT RUN.
