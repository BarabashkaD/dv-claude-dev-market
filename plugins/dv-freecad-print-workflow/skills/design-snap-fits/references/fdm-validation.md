# Print-aware validation

## Establish the manufacturing envelope

- Identify the actual filament and condition, orientation per part, nozzle, extrusion width, layers, wall paths, chamber or post-process effects and test temperature. A resin name alone cannot supply a printed allowable strain. Fibre fill changes stiffness and directionality. Keep unverified PETG-CF properties unknown.
- Orient the arm so continuous roads run along the main bending span and through the root where practical. Examine tension across layers, seams on the tensile side, short paths at the tooth, support scars, bridges over the receiving window and first-layer growth at the lip.
- Check the thinnest printed root, tip, ledge and wall behind the receiver in the eventual toolpaths. Include free deflection space and the path to remove supports. Use material- and orientation-specific calibration instead of deriving fit from nozzle diameter alone.
- For a general enclosure, [package FDM defaults](../../cad-print-workflow/references/enclosure/references/fdm-defaults.md) give provisional starting dimensions. Reuse measured corrections throughout a design. Keep nominal CAD, process bias and observed scatter separate.

## Evaluate the tolerance corners

Determine actual ranges by axis and direction. For symmetric lateral centring use minimum side gap = (minimum opening − maximum feature width) / 2 − worst centre offset. For asymmetric faces evaluate each side independently. Use relative tolerances once and keep correlated dimensions coupled.

Example with independent bounds in mm. A 6.50 ± 0.10 opening, 6.00 ± 0.10 hook and 0.08 maximum lateral offset yield (6.40 − 6.10) / 2 − 0.08 = 0.07 minimum side gap. This checks only lateral clearance. Independently try the tight corner for insertion, the loose corner for retention, maximum wall loss, stop position and release access. For a travel shortfall, state the geometric deficit first. For example, 1.15 mm of room for a 1.25 mm release stroke leaves a 0.10 mm deficit before adding any margin. Base additional clearance on measured process and alignment variation. Label a proposed trial margin as provisional when measurements are missing. Check whether residual load will relax or creep at the service temperature.

## Diagnose one mechanism at a time

| Observation | Isolate | Next trial |
|---|---|---|
| Root cracks or whitens | Required travel, local radius, notch, layer plane and seam | Increase effective span or reduce interference, then check the blend and print orientation |
| Hard to close | Excess stroke, rubbing sides, ramp angle, contact roughness or simultaneous hooks | Test one pair and compare the force trace to first contact and seating |
| Comes loose | Stop touches early, loss of overlap, bending lip, wear or creep | Measure the seated gap and receiver deflection before enlarging the hook |
| Cannot reopen | Blocked finger path, self-locking return angle or stop prevents required release | Provide controlled actuator travel and check release before applying pull load |

## Calibrate and report

Print a small paired coupon preserving the same root restraint, wall, hook, ledge, stroke, orientation and support conditions. Vary one independent dimension per series. Record nominal and measured dimensions, print profile, sample count, temperature, loading direction, insertion force, pull retention, intended release force, cycles and residual set after dwell. Inspect root and lip after early cycles and at the requested life. A long wall or a hinged path can invalidate a flat coupon result. Repeat in the assembly before claiming service performance.

Report calculation, CAD section, motion, toolpath and physical evidence separately. Pass a criterion only with supporting evidence against the requirement. Use NOT RUN for a missing check and STALE for one invalidated by edits. Identify the next measurement that resolves each material uncertainty.
