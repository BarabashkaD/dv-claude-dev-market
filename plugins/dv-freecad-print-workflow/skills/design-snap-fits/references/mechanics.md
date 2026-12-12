# Mechanism selection and sizing

Use mm, N, MPa (N/mm²), strain as a fraction and degrees for annotated angles. Convert to radians for trig functions and twist equations. Use the section's actual line of action. The [guide](bayer/Plastic_Snap_fit_design.md#p03) supplies preliminary models for plastics. Separate calculated estimates, approximate readings from charts, chosen targets and measured performance.

## Choose a load path

| Mechanism | Section and controls | Check first |
|---|---|---|
| Straight beam, constant or tapered | Length to load, root width and thickness, tip section, root radius, hook and lip | Available span and bending direction. See pp. 8–17, Table 1. |
| U-shaped arm | Two free leg lengths, bend radius, leg gap, root and return sections | Check closing of the gap, twist and root loading. Use a curved-beam analysis or a measured force–travel curve. Adding leg lengths is insufficient. Fig. 15. |
| Torsion rocker | Bar axis, active length and radius, number of bars, contact and release levers | Reserve rotational sweep and check end restraints. Figs. 5 and 21. |
| Continuous ring | Interface diameter, hub OD, shaft bore, bead, groove and end distance | Determine which side expands or contracts, hoop strain and entry alignment. Figs. 22–28. |
| Interrupted ring | Slot length, slot-end radius, sector angle, finger sections and engagement order | Use beam methods only where finger bending dominates. Check adjacent fingers, residual hoop coupling and slot-end stress. Fig. 4. |
| Mixed joint | Fixed hooks, guides, stops and active clips | Establish constraint order and which hooks carry service load. Keep locating and release functions distinct. Figs. 2, 3 and 7. |

## Derive the travel before sizing

1. Move the rigid mating profiles from open to seated and back, including the release actuator. For each pose solve the smallest motion along the permitted flex direction that clears the intended contact. For pivoted motion use the true hinge centre. Report any other collisions independently.
2. Evaluate the maximum required travel independently for entry and release across feasible tolerance combinations. At the seated stop measure the effective overlap in the disengagement direction, residual deflection and side, end and axial gaps. A bevel, offset or hinge arc changes the travel. Never substitute hook projection or overlap for the measured path.
3. Require positive minimum overlap for a positive lock and adequate free travel along the complete bending shape. Include process and alignment margins. If using a stop, allow intended travel before contact and engage it before the validated damage limit. Re-evaluate at the worst stop tolerance.
4. For two compliant members, solve $y_1+y_2=y$ and $P_1(y_1)=P_2(y_2)$ in the common normal coordinate. In the linear case $y_1=y k_2/(k_1+k_2)$ and $y_2=y-y_1$. Equal shares require equal stiffness. Count the common force once. See [Fig. 29](bayer/Plastic_Snap_fit_design.md#fig-29).

## Straight rectangular cantilever

Use the preliminary end-load model for a slender, elastically bending beam with a supported root. Let $L$ reach the load line, $h$ be root thickness along bending, $b$ root width, and $y$ this arm's share. Select $C$ from [Table 1](bayer/Plastic_Snap_fit_design.md#p09).

| Profile from root to tip | $C$ |
|---|---:|
| Constant rectangle | 0.67 |
| Thickness tapers linearly to $h/2$, constant width | 1.09 |
| Width tapers linearly to $b/4$, constant thickness | 0.86 |

$$
\varepsilon_\mathrm{req}=\frac{yh}{C L^2},\quad
y_\mathrm{allow}=\frac{C\varepsilon_\mathrm{allow}L^2}{h},\quad
L_\mathrm{min}=\sqrt{\frac{yh}{C\varepsilon_\mathrm{allow}}},\quad
h_\mathrm{max}=\frac{C\varepsilon_\mathrm{allow}L^2}{y}.
$$

Apply inverse limits only for positive travel and a justified positive allowable strain. A thinner beam may fail retention or printing. Compare the resulting thickness range against both constraints. At the calculated strain use the corresponding secant modulus $E_s$ and transverse force

$$
P=\frac{bh^2 E_s\varepsilon_\mathrm{req}}{6L}.
$$

Report nominal strain. Inspect the root blend, support compliance and peak strain separately. Use Fig. 9 for trends. A sharp corner, a short thick arm, large rotation, anisotropy or an unlisted taper requires a more appropriate model or representative test. For sector or irregular roots use the [table interpretation](bayer/Snap_fit_engineering_notes.md#tables), $Z=I/c$ and the actual tensile fibre. For Fig. 10 take $K_1$ on the concave tensile side and $K_2$ on the convex side. Cross-check Fig. 11 against the section properties.

## Torsion and rings

- For identical solid circular bars, let $a$ denote the contact lever, $r$ bar radius and $L_t$ active bar length. With the geometry of [Fig. 21](bayer/Plastic_Snap_fit_design.md#fig-21), use $\varphi=\arcsin(y/a)$, $\gamma=r\varphi/L_t$ and $T=nG(\pi r^4/2)\varphi/L_t$. Use the perpendicular lever arm for $P=T/a_\perp$. Reject an unreachable stroke. Confirm shear properties for the printed orientation before converting strain into torque.
- For an annular joint, record diametral interference $y$ and radial overlap $y/2$. Split **diametral** travel between compliant sides before calculating $\varepsilon_i=y_i/d$. For a near-end groove use $P=y_i d E_{s,i} X_i$ with the matching hub or shaft factor in the [ring equations](bayer/Snap_fit_engineering_notes.md#sizing). The remote-groove threshold on p. 22 is ambiguous. Report uncertainty and verify by analysis or test when the groove location matters. Never apply a blanket force multiplier.

## Forces and failure modes

For sliding insertion, measure effective ramp angle $\alpha$ from the local direction of travel. For a positive denominator and a justified friction coefficient $\mu$, use
$$
W=P\frac{\mu+\tan\alpha}{1-\mu\tan\alpha}.
$$

For a sliding release use its own contact, return angle and load. If the denominator is zero or negative, flag possible self-locking and assess the independent release action. Check each phase of simultaneous clips, including varying moment arms and contact timing. Calculate handle torque from the forces about the hinge. Evaluate lip bending, wall tear-out, hook shear, creep and fatigue separately from insertion force.

## Reference checks

Use [checked examples](bayer/Snap_fit_engineering_notes.md#checks) to distinguish graph precision from calculation precision.

- Page 16, 2A. With $L=19$, $b=9.5$, $y=2.4$, $\varepsilon=0.02$ and $E_s=1815$, obtain $h=3.2791$ mm. Using 3.28 mm gives about 32.5 N. The printed rounded multiplier 1.8 gives 58.5 N with the rounded force.
- Page 17. Both routes give about 2.1 mm. Check the factor assignment before copying arithmetic.
- Page 23. A 200 mm interface with 2 mm diametral interference shared equally gives 1 mm per member, 0.5% strain and 0.5 mm radial movement per member. The example uses $X=0.0017$ and $E_s=2200$ MPa for 748 N and about 1346 N using the printed multiplier.
