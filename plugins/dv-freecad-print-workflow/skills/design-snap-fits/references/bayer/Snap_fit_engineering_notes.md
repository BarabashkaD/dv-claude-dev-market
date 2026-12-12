# Snap-fit joints for plastics — engineering notes

**Companion to Bayer MaterialScience, *Snap-Fit Joints for Plastics — A Design Guide*.** Page numbers refer to the 26-page PDF. This companion separates the guide’s recommendations, readings taken from its plots and independent calculations. The transcription preserves the printed examples, including conflicting values.

[Transcription](Plastic_Snap_fit_design.md) · [Original pages](Original_pages.md)

[Joint selection](#selection) · [Dimensions and equations](#sizing) · [Drawings and photographs](#drawings) · [Graphs](#graphs) · [Tables](#tables) · [Calculation checks](#checks) · [Source discrepancies](#issues) · [Curve samples](#samples)

<a id="selection"></a>

## 1. Joint selection

A projection clears a mating edge by elastic deformation, enters a recess and should return to a substantially stress-free state. The undercut controls the travel needed for engagement. The lead face governs insertion and the return face governs withdrawal. A release tongue can disengage a positive catch before the cover is lifted.

| Joint or variant | How the part moves | Geometry to specify | Source |
|:--|:--|:--|:--|
| Straight cantilever | A finger bends at its root under a transverse load. | Free length, root section, taper, fillet, undercut and two flank angles | pp. 5, 8–17 |
| U-shaped cantilever | A folded arm bends along a longer path in a short space. | Both legs, bend radius, section, hook travel and clearance inside the U | pp. 4, 12, Fig. 15 |
| Discontinuous annular joint | Axial slots free separate fingers to bend. Size each finger as a cantilever. | Slot length, sector angle, radii, root detail and finger count | p. 5, Fig. 4 |
| Torsion latch | A rocker twists one or two bars. Shear in the bars provides spring action. | Bar radius and active length, number of bars, two lever lengths, angle and release travel | pp. 6, 18–19 |
| Continuous annular joint | An uninterrupted wall expands or contracts around a bead. | Diameter, radial overlap, wall thickness, groove location, bead shape and flank angles | pp. 6, 20–23 |
| Mixed system | Separate clips, pressure points, pivots and a bayonet feature each perform a different job. | Locate each lock and its release path. Check how the surrounding ring distorts. | p. 7, Fig. 7 |
| Two flexible mating parts | Both members deform under the same interface force. This condition can apply to several joint families. | Individual force–travel curves and total interference | pp. 7, 23–24 |

The four named types on p. 4 are cantilever, U-shaped, torsion and annular. The guide treats the U as a cantilever variant. A **ring-segment cross section** describes the shape of one beam. A **continuous annular snap** relies on the deformation of a complete ring. Select the calculation by the load path.

<a id="sizing"></a>

## 2. Dimensions and equations

### Start with travel and strain

1. Draw the insertion and release paths in section. Measure the interference at the point the projection must clear. A single hook travels $y$. A symmetric ring has radial overlap $y/2$ on each side of a diameter.
2. Allocate the travel between the parts. For the guide’s first estimate, one part takes all of it. Equal stiffness gives half to each. For unequal stiffness use Fig. 29.
3. Select the short-term strain for the material and number of assembly cycles. Enter 2% as 0.02 in an equation. Read $E_s$ from the curve at the same strain used to size the part.
4. Calculate the transverse force $P$ and then the axial mating force $W$. Check release separately with the return angle. Allow free space for the whole motion and check that the arm can relax when seated.
5. For molded parts also check ejection, tooling and the thickness of the root junction. The guide provides no tolerance stack, fatigue-life curve or universal cycle count.

Use mm for lengths and MPa (N/mm²) for modulus. Then $I$ and $I_p$ are in mm⁴, $Z$ in mm³, torque in N·mm and forces in N. Angle labels on the drawings use degrees. The half-angle in the ring-section equations must be in radians when it occurs outside a trigonometric function.

### Cantilever sizing

Let $\ell$ be the distance from the root to the line of action of $P$, $h$ the root thickness in the bending direction and $b$ the root width. The root carries the largest bending moment. Tapering reduces material where the moment is smaller.

| Rectangular design | Tip geometry | $C$ in $y=C\varepsilon\ell^2/h$ | Travel relative to design 1 |
|:--|:--|--:|--:|
| 1 · Constant | $h,\ b$ | 0.67 | 1.00 |
| 2 · Thickness taper | $h/2,\ b$ | 1.09 | 1.63 |
| 3 · Width taper | $h,\ b/4$ | 0.86 | 1.28 |

The ratios above use the rounded coefficients in Table 1 at constant root dimensions, length and strain. The 30% tip-area illustration on p. 2 is a separate comparison. Its 17% material penalty and 46% strain penalty apply to the constant-section specimen relative to the photographed tapered specimen at matching travel and force.

**Solving for a missing dimension** gives

$$
\ell_{\min}=\sqrt{\frac{yh}{C\varepsilon_{\rm allow}}},\qquad
h_{\max}=\frac{C\varepsilon_{\rm allow}\ell^2}{y},\qquad
\varepsilon_{\rm actual}=\frac{yh}{C\ell^2}.
$$

For a prescribed travel, increasing thickness raises the strain. Width changes the force while leaving the rectangular travel equation unchanged. The root section determines the force at the chosen strain.

$$
Z=\frac{I}{c},\qquad
P=\frac{ZE_s\varepsilon}{\ell},\qquad
P_{\rm rectangular}=\frac{bh^2 E_s\varepsilon}{6\ell}.
$$

For fixed travel and a fixed secant modulus, substitution gives $P=bh^3 E_s y/(6C\ell^3)$. Re-read the modulus if the strain changes. The U-shaped variant requires a curved-beam model or a measured force–travel curve. The guide gives no correction factor that would make the sum of the two leg lengths an equivalent straight span.

### Torsion latch

For contact point $i$, use its lever length $\ell_i$ and the active length $\ell$ of **one** torsion bar. The following relationships use a solid circular section.

$$
\varphi=\arcsin(y_i/\ell_i),\quad
\gamma=\frac{r\varphi}{\ell},\quad
\gamma_{\rm pm}\approx(1+\nu)\varepsilon_{\rm pm},\quad
\varphi_{\rm pm}=\frac{\gamma_{\rm pm}\ell}{r}.
$$

These twist angles are in radians. Multiply by $180/\pi$ for the degree value printed on p. 18. The guide takes $\nu\approx0.35$, hence $\gamma_{\rm pm}\approx1.35\varepsilon_{\rm pm}$.

$$
I_p=\frac{\pi r^4}{2},\qquad
G=\frac{E_s}{2(1+\nu)},\qquad
P_i=\frac{n\gamma G I_p}{r\ell_i}.
$$

Here $n=1$ or $2$ for one or two identical active bars. At the same twist, the two lever ends have equal torque magnitudes $P_1\ell_1=P_2\ell_2$. A longer lever trades more travel for less applied force.

### Annular joint

Use $d$ at the interface, $d_o$ at the outer surface of the hub, and $d_i$ at the bore of the hollow shaft. The guide alternates between $d_o$ and $d_0$. For one flexible member, $y_{\rm pm}=\varepsilon_{\rm pm}d$. With two members use each member’s share $y_i$ to estimate $\varepsilon_i=y_i/d$ and calculate the shared force once.

| Flexible part | Ratio $q$ | Factor | If its wall is uniform |
|:--|:--|:--|:--|
| Hub or outer tube | $d_o/d$ | $X_N$ | $d_o=d+2t$ |
| Hollow shaft | $d/d_i$ | $X_W$ | $d_i=d-2t$ |

For a groove near the tube end, write the formulas on pp. 21–22 using the appropriate $q$ in each row.

$$
B(q)=0.62\sqrt{\frac{q-1}{q+1}},\qquad A(q)=\frac{q^2+1}{q^2-1}
$$

$$
X_N=\frac{B(q)}{A(q)+\nu},\qquad
X_W=\frac{B(q)}{A(q)-\nu},\qquad P=y_i d E_s X.
$$

Moving the groove inward increases the length of wall that resists radial movement. The guide gives a theoretical factor of four for a remote groove, an empirical estimate of about three for both $P$ and $W$, and a factor between one and three for intermediate positions. It gives no interpolation law. **The radical in the printed distance criterion is ambiguous.** See the [source discrepancies](#issues) before using it.

### From deflection to assembly force

The force diagram in Fig. 17 gives $\rho=\arctan\mu$. Resolve the contact force along the insertion direction.

$$
M(\alpha,\mu)=\frac{\mu+\tan\alpha}{1-\mu\tan\alpha},\qquad W=P\,M(\alpha,\mu).
$$

For a separable snap, use $\alpha'$ and the transverse force required on the release path. The sliding calculation assumes $1-\mu\tan\alpha>0$. As this denominator approaches zero the required force rises sharply. At or beyond that limit the formula cannot predict a finite positive sliding force in the assumed direction.

### Shared deflection

Solve $P_1(y_1)=P_2(y-y_1)$ with $y_2=y-y_1$. This is the construction in Fig. 29. If both responses are locally linear with stiffnesses $k_1$ and $k_2$, an independent shortcut is

$$
y_1=y\frac{k_2}{k_1+k_2},\qquad
y_2=y\frac{k_1}{k_1+k_2},\qquad
P=y\frac{k_1k_2}{k_1+k_2}.
$$

For nonlinear responses, use the curves directly. Adding the two member forces would double-count the interface force.

<a id="drawings"></a>

## 3. Drawings and photographs

The table covers the 21 numbered illustrations and force diagrams. The eight numbered graphs are in [Section 4](#graphs). Fig. 25 includes a schematic stress plot and is also discussed there.

| Fig. | PDF p. | What the drawing shows | How to use it |
|--:|--:|:--|:--|
| [1](Plastic_Snap_fit_design.md#fig-01) | [5](pages/page-05.png) | Four tapered lugs on a control module. The section changes from $h$ to $h/2$. | The hooks hold the module in a grid. Check that each finger can move during removal. |
| [2](Plastic_Snap_fit_design.md#fig-02) | [5](pages/page-05.png) | Two flexible lugs and two rigid ones on a cap. | Locate one edge with rigid lugs and let the opposite edge flex into place. |
| [3](Plastic_Snap_fit_design.md#fig-03) | [5](pages/page-05.png) | A chassis cover with two tongues, windows and mating projections. | The arrows show where to press to release a positive lock. Provide access to both tongues. |
| [4](Plastic_Snap_fit_design.md#fig-04) | [5](pages/page-05.png) | Axial slots break a cylindrical bead into fingers. | Use the free length down to the slot ends and the actual finger section. The complete-ring calculation does not apply. |
| [5](Plastic_Snap_fit_design.md#fig-05) | [6](pages/page-06.png) | Section and front view of a rocker molded into a housing. | A push $P$ rotates the rocker about the horizontal torsion bar and disengages the upper hook. |
| [6](Plastic_Snap_fit_design.md#fig-06) | [6](pages/page-06.png) | Uninterrupted bead around a lamp body. | The guide describes a semi-hermetic seal and favors single assembly. No leakage rating is specified. |
| [7](Plastic_Snap_fit_design.md#fig-07) | [7](pages/page-07.png) | Traffic-light section and disassembled parts. | Match each numbered callout to its function in the list below. |
| [8](Plastic_Snap_fit_design.md#fig-08) | [8](pages/page-08.png) | Hook, travel $y$, force $P$, lead angle $\alpha$ and detail A of the root. | The upper face is in tension and the lower in compression for the load shown. The span appears labeled $b$ here. Table 1 and Fig. 19 distinguish span $\ell$ from width $b$. |
| [12](Plastic_Snap_fit_design.md#fig-12) | [11](pages/page-11.png) | A hook, an annular bead and a ball entering a socket. | Read $y$ at the single hook and $y/2$ on one radial side of the two symmetric examples. |
| [15](Plastic_Snap_fit_design.md#fig-15) | [12](pages/page-12.png) | A folded lid catch with a rounded U and an upper bead. | The two arrows show lateral motion and rotation. Leave a gap for the moving leg. |
| [17](Plastic_Snap_fit_design.md#fig-17) | [14](pages/page-14.png) | Contact normal $N$, friction $\mu N$, resultant $R$, lead and return angles, and the $P,W$ force triangle. | The resultant is inclined by the friction angle $\rho$ from the normal. Use the flank being traversed. |
| [19](Plastic_Snap_fit_design.md#fig-19) | [16](pages/page-16.png) | Design 2A with rectangular section A–A. | Measure $\ell$ to the force line and $b$ across the section. The thickness decreases from $h$ to $h/2$. |
| [20](Plastic_Snap_fit_design.md#fig-20) | [17](pages/page-17.png) | Design 2C with a ring-sector section A–A. | Define $r_1,r_2,\theta$ and $h=r_2-r_1$. The neutral axis splits the extreme-fiber distances into $c_1,c_2$. |
| [21](Plastic_Snap_fit_design.md#fig-21) | [18](pages/page-18.png) | Rocker, opposing lever ends, angle of twist, two bars, bar length and radius. | Use $y_1,\ell_1,P_1$ or $y_2,\ell_2,P_2$ consistently. Count both bars only if both resist twist. |
| [22](Plastic_Snap_fit_design.md#fig-22) | [20](pages/page-20.png) | Separable profile (a) and inseparable shoulder (b). The sketch marks 30°–45° and $y/2$. | The inclined flank allows the bead to run out. The shoulder locks. The angle range belongs to this sketch. |
| [23](Plastic_Snap_fit_design.md#fig-23) | [20](pages/page-20.png) | Section of the lamp and enlarged detail X. | The matching profiles have 90° included angles. The small radial overlap is dimensioned 1 in the detail. Fig. 28 gives the worked dimensions. |
| [24](Plastic_Snap_fit_design.md#fig-24) | [20](pages/page-20.png) | Shaft entering a hub with an axial force $W$ and a radial step. | Identify the lead angle, diameter $d$ and overlap $y/2$ before calculating strain. |
| [25](Plastic_Snap_fit_design.md#fig-25) | [21](pages/page-21.png) | The bead presses outward with $P$ while $W$ acts axially. A stress distribution is plotted above it. | Locate the groove relative to the end by $\delta$. The highest hoop stress is near the contact. |
| [26](Plastic_Snap_fit_design.md#fig-26) | [21](pages/page-21.png) | A beam on a resilient foundation with (1) end loading or (2) loading far from an end. | End loading lets the wall bend more easily. An interior load has support on both sides. |
| [28](Plastic_Snap_fit_design.md#fig-28) | [23](pages/page-23.png) | Lamp and cover with enlarged 90° profiles, diameter 200 mm and radial interference 1 mm. | The nominal flank is 45°. The example assumes 30° effective contact because of rounding. |

### Fig. 7 in detail

| Mark | Component | Retention or motion |
|:--|:--|:--|
| 1a | Door and housing | Pivot or fulcrum |
| 1b | Hold-open lugs | Pressure point keeps the door open during bulb replacement |
| 2 | Cantilever | Door lock released through a slit |
| 3a / 3b | Reflector | Three hooks or pressure points deform the inner ring into a polygonal shape |
| 4a / 4b | Signal lens | Second molding operation or several cantilevers holding a glass lens |
| 5 | Sun visor | Bayonet-like engagement |

### Unnumbered illustrations

| PDF p. | Reading |
|:--|:--|
| 1 and 26 | The cover combines a construction drawing with a snap profile. The back shows a Volkswagen component and its ribbed interior. These images provide no dimension scale. |
| 2 | Polarized-light fringes compare a constant beam with a diminishing section. Equal travel and force allow a direct comparison of strain distribution. |
| 3–4 | Individual fingers on a round base, a folded clip, an edge latch, a cable retainer and an open enclosure illustrate different ways to provide free movement and support. |
| 6 and 18 | Closed and open views of the instrument housing show the rocker’s location and the space available to remove the cover. |
| 8, 14 and 16 | A base with upright hooks, an open two-part enclosure and a slotted-arm model show how fingers can be integrated with molded walls. |
| 19 | In the rocker photograph the indicated Y axis is the torsion axis. The caption also identifies flexure. A pure-torsion estimate neglects that extra compliance. |
| 20 | Ribbed supports carry a transverse pin opposite receiving clips. The photograph illustrates a local clip feature within the housing. |

<a id="graphs"></a>

## 4. Graphs

### Fig. 9 · Root fillet and stress concentration · p. 8

[View Fig. 9](figures/fig-09.png)

The horizontal scale is $R/h$ according to the text. The vertical scale is the stress concentration factor. The following values are approximate readings of the red curve.

| $R/h$ | 0.10 | 0.20 | 0.30 | 0.40 | 0.50 | 0.60 | 0.80 | 1.00 | 1.20 | 1.40 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Factor | 2.95 | 2.32 | 1.94 | 1.75 | 1.63 | 1.56 | 1.45 | 1.41 | 1.36 | 1.33 |

The largest improvement occurs at small radii. The guide calls out diminishing returns around $R/h=0.6$ and warns that a thick junction can cause sink marks, voids and residual stress. Its stated minimum radius is 0.015 in, or **0.381 mm**. Select the actual radius for the local wall and root geometry.

### Fig. 10 · Ring-sector deflection factors · p. 10

[View Fig. 10](figures/fig-10.png)

Both panels use $r_1/r_2$ horizontally and a logarithmic factor scale vertically. Curves are labeled by the full arc $\theta$ from 15° to 180° in 15° increments. Follow the chosen radius ratio upward to the relevant angle curve and read horizontally. Use $K_1$ for concave-side tension and $K_2$ for convex-side tension according to Table 1 note 2 and the caption. The worked point at 0.875 and 75° uses **$K_2=2.67$**. The repeated-assembly strain reduction is applied to $\varepsilon$, independently of $K$.

### Fig. 11 · Ring-sector section modulus · p. 10

[View Fig. 11](figures/fig-11.png)

The horizontal ratio and angle family are the same as in Fig. 10. The ordinate is logarithmic and dimensionless, $Z/r_2^3$. Multiply the reading by the **cube** of the outer radius. With $r_1=8.75$ mm, $r_2=10$ mm and $\theta=75^\circ$, the printed right-panel reading is approximately 0.0038. It gives $Z_2=3.8$ mm³. The figure’s side labels warrant a separate check against $I/c$ before calculating load. See [Section 7](#issues).

[Sampled curves for Figs. 10 and 11](#samples) retain the panel labels and give 60 combinations of angle and radius ratio.

### Fig. 13 · Strain limits · p. 11

[View Fig. 13](figures/fig-13.png)

| Plot | Horizontal and vertical quantities | Marked operating point |
|:--|:--|:--|
| Left, distinct yield point | Strain $\varepsilon$ and stress $\sigma$ | $0.7\varepsilon_y$ before the peak at $\varepsilon_y$ |
| Right, no distinct yield point | Strain $\varepsilon$ and stress $\sigma$ | $0.5\varepsilon_{\rm ult}$ before break |

The text distinguishes a single brief operation in partially crystalline material (nearly yield) from amorphous material (about 70% of yield strain). For glass-fiber-reinforced materials without a clear yield point it uses about half the elongation at break. These are strain fractions. The plotted stress curve is nonlinear.

### Fig. 14 · Secant modulus · p. 12

[View Fig. 14](figures/fig-14.png)

Draw the line from the origin to $(\varepsilon_1,\sigma_1)$ on the material curve. Its slope $E_s=\sigma_1/\varepsilon_1$ is lower in the drawing than the initial tangent $E_0$. The coordinates are schematic. The plot does not give numerical modulus values.

### Fig. 16 · Modulus versus strain at 23°C · p. 13

[View Fig. 16](figures/fig-16.png)

The horizontal axis runs from 0 to 5% strain. The left scale runs from 0 to 12,000 MPa and the right scale is in units of $10^5$ psi. The blue Makrolon curve and the red 30% glass-reinforced PC curve occupy the same panel. Each other panel has its own red curve.

**Approximate sampled $E_s$ in MPa**, rounded to about 50 MPa. A dash indicates no reliable reading at that strain on the drawn line. The examples’ own readings take precedence when reproducing their arithmetic.

| Strain | Makrolon PC | 30% GR PC | Bayblend PC/ABS | Apec high heat PC | Makroblend UT 1018 |
|--:|--:|--:|--:|--:|--:|
| 0.0% | 2,250 | 5,900 | 2,450 | 2,300 | 2,700 |
| 0.5% | 2,200 | 5,900 | 2,200 | 2,250 | 2,650 |
| 1.0% | 2,100 | 5,650 | 1,950 | 2,150 | 2,400 |
| 1.5% | 2,000 | 4,900 | 1,750 | 2,000 | 2,100 |
| 2.0% | 1,850 | 4,100 | 1,600 | 1,700 | 1,850 |
| 2.5% | 1,700 | 3,500 | — | 1,650 | 1,600 |
| 3.0% | 1,500 | 2,950 | — | 1,600 | — |
| 3.5% | 1,350 | 2,550 | — | 1,500 | — |
| 4.0% | 1,200 | — | — | 1,400 | — |

The guide uses 1,815 MPa at 2% and 2,200 MPa at 0.5% for unreinforced Makrolon. The red 30% glass curve is a different reinforcement level from the 10% and 20% materials in Table 2.

### Fig. 18 · Mating-force multiplier · p. 15

[View Fig. 18](figures/fig-18.png)

The six curves plot $M=W/P$ against angle from 0° to 80°. The graph stops at a multiplier of 10. The values below are **calculated** from the equation on p. 14. The final column is the angle at which the denominator vanishes. A dash marks an angle outside the positive sliding branch.

| $\mu$ | 10° | 20° | 30° | 40° | 45° | 60° | Limit |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 0.0 | 0.176 | 0.364 | 0.577 | 0.839 | 1.000 | 1.732 | 90.0° |
| 0.2 | 0.390 | 0.608 | 0.879 | 1.249 | 1.500 | 2.956 | 78.7° |
| 0.4 | 0.620 | 0.894 | 1.271 | 1.865 | 2.333 | 6.941 | 68.2° |
| 0.6 | 0.868 | 1.233 | 1.801 | 2.898 | 4.000 | — | 59.0° |
| 0.8 | 1.137 | 1.642 | 2.560 | 4.986 | 9.000 | — | 51.3° |
| 1.0 | 1.428 | 2.145 | 3.732 | 11.430 | — | — | 45.0° |

At $\mu=0.6$, changing the effective angle from 30° to 45° more than doubles the mating force for the same $P$. This is why the effective angle assumed on p. 23 matters.

### Fig. 25 · Hoop stress along the tube · p. 21

[View Fig. 25](figures/fig-25.png)

The inset is a qualitative plot of hoop stress $\sigma$ versus axial position $x$. A central peak above the bead is flanked by small regions of opposite sign. It illustrates the spread of deformation along the wall. There is no scale from which to read a stress magnitude.

### Fig. 27 · Annular geometry factors · p. 22

[View Fig. 27](figures/fig-27.png)

The upper panel enlarges ratios 1.00–1.20, with $X$ up to 0.04. The lower panel spans 1.0–3.0, with $X$ up to 0.48. The blue curve uses an elastic shaft, the red curve an elastic hub. **Calculated checks** use the formulas on pp. 21–22 with an assumed $\nu=0.35$ from p. 18. The graph does not specify its own Poisson ratio. The two columns use different definitions of $q$.

| $q$ | $X_N$, elastic hub | $X_W$, elastic shaft |
|--:|--:|--:|
| 1.025 | 0.001686 | 0.001716 |
| 1.04 | 0.003357 | 0.003451 |
| 1.08 | 0.009095 | 0.009597 |
| 1.12 | 0.01601 | 0.01733 |
| 1.16 | 0.02364 | 0.02621 |
| 1.20 | 0.03171 | 0.03598 |
| 1.40 | 0.07372 | 0.09260 |
| 1.80 | 0.14776 | 0.21480 |
| 2.20 | 0.20294 | 0.32427 |
| 2.60 | 0.24354 | 0.41448 |
| 3.00 | 0.27400 | 0.48712 |

At the last ratio the calculated shaft value slightly exceeds the printed vertical range. Use the actual part geometry and material when applying the equation.

### Fig. 29 · Common load and shared travel · p. 24

[View Fig. 29](figures/fig-29.png)

- **Panel a** builds $P_1$ from zero to full travel. The markers are at one third, two thirds and full travel.
- **Panel b** reverses the deflection axis for $P_2$. Read zero from the right.
- **Panel c** places the two curves across a horizontal distance equal to the full undercut. The intersection height gives the shared transverse force. Its distances from the left and right edges give $y_1$ and $y_2$. The sketch has no calibrated force scale.

<a id="tables"></a>

## 5. Tables

### Table 1 · Equation selection · p. 9

The transcription contains all twelve deflection equations, the four force equations and the original shape sketches. Read the table in three steps.

1. **Choose a taper.** Type 1 is constant, type 2 reduces all dimensions in the bending direction to one-half, and type 3 reduces transverse dimensions to one-quarter. A taper in thickness is distinct from a taper in width.
2. **Choose the root shape and tensile side.** The table below gives the baseline equation and the section modulus needed for force.
3. **Use the correct multiplier.** For B and C, designs 1, 2 and 3 use 1, 1.64 and 1.28 times the baseline. For A and D use the explicit rounded coefficients from Table 1. In every case use the root section in the force equation.

| Shape | Type 1 deflection | Root section for force |
|:--|:--|:--|
| A · Rectangle | $0.67\varepsilon\ell^2/h$ | $Z=bh^2/6$ |
| B · Trapezoid | $\frac{a+b}{2a+b}\frac{\varepsilon\ell^2}{h}$ | $Z=\frac{h^2}{12}\frac{a^2+4ab+b^2}{2a+b}$. Smaller side $b$ is in tension. Interchange $a,b$ if the opposite face is tensile. |
| C · Ring sector | $K\varepsilon\ell^2/r_2$ | Select the tensile face. Read the two charts separately and check $Z=I/c$. |
| D · Irregular | $\varepsilon\ell^2/(3c)$ | $c$ is the distance to the extreme fiber on the tensile face. Types 2 and 3 use $0.55$ and $0.43$ in place of $1/3$. |

The parenthesized subscripts in Table 1 are note numbers. They do not multiply the variable. Table 1 uses $K_{(2)}$ for “see note 2”, while $K_2$ selects a particular graph.

### Table 2 · Short-term strain at 23°C · p. 12

The first numeric column is printed. The second and third apply the guide’s approximate 60% rule for frequent separation and rejoining.

| Material | Single joining | Frequent joining | Fraction for equations, frequent |
|:--|--:|--:|--:|
| Apec® high heat PC | 4.0% | 2.4% | 0.024 |
| Bayblend® PC/ABS | 2.5% | 1.5% | 0.015 |
| Makroblend® polycarbonate blends | 3.5% | 2.1% | 0.021 |
| Makrolon® PC | 4.0% | 2.4% | 0.024 |
| Makrolon® PC, 10% glass | 2.2% | 1.32% | 0.0132 |
| Makrolon® PC, 20% glass | 2.0% | 1.2% | 0.012 |

These data concern the named molding materials and short load durations. The guide gives no allowable strain for PLA, PETG, PETG-CF or printed layer interfaces. Applying the equations to a printed part requires material and orientation data for that process. The 60% adjustment alone supplies no service-life prediction.

### Table 3 · Friction · p. 15

The printed ranges refer to plastic sliding on steel. The guide reports similar or slightly lower coefficients for different plastics and higher values for identical plastics. Apply a listed same-material factor once. Sliding speed, pressure and surface finish matter. The final column is **calculated** by multiplying both ends of each source interval.

| Material | On steel | Factor | Estimated same-material range |
|:--|:--|--:|:--|
| PTFE | 0.12–0.22 | — | Unspecified |
| Rigid PE | 0.20–0.25 | 2.0 | 0.40–0.50 |
| PP | 0.25–0.30 | 1.5 | 0.375–0.45 |
| POM | 0.20–0.35 | 1.5 | 0.30–0.525 |
| PA | 0.30–0.40 | 1.5 | 0.45–0.60 |
| PBT | 0.35–0.40 | — | Unspecified |
| PS | 0.40–0.50 | 1.2 | 0.48–0.60 |
| SAN | 0.45–0.55 | — | Unspecified |
| PC | 0.45–0.55 | 1.2 | 0.54–0.66 |
| PMMA | 0.50–0.60 | 1.2 | 0.60–0.72 |
| ABS | 0.50–0.65 | 1.2 | 0.60–0.78 |
| Flexible PE | 0.55–0.60 | 1.2 | 0.66–0.72 |
| PVC | 0.55–0.60 | 1.0 | 0.55–0.60 |

<a id="checks"></a>

## 6. Worked examples checked

### I · Makrolon rectangular hook · p. 16

The design is 2A. The root width is 9.5 mm, the free length is 19 mm, the travel is 2.4 mm and the lead angle is 30°. The author deliberately uses half of 4% for this example. That 50% choice differs from the general 60% recommendation for frequent use.

| Step | Calculation | Guide result |
|:--|:--|:--|
| Root thickness | $1.09(0.02)(19^2)/2.4=3.2791$ mm | 3.28 mm |
| Tip thickness | $3.28/2$ | 1.64 mm, derived |
| Transverse force | $(9.5)(3.28^2)(1815)(0.02)/(6\times19)=32.544$ N | 32.5 N |
| Friction | $0.50\times1.2$ | 0.60 |
| Mating factor | $M(30^\circ,0.6)=1.80136$ | 1.8 |
| Assembly force | $32.5\times1.8$ | 58.5 N |

Keeping unrounded root thickness and the analytic multiplier gives about 58.59 N. The published 58.5 N follows the rounded intermediate steps.

### II · Bayblend ring-sector hook · p. 17

The design is 2C. The length is 25.4 mm, the full angle is 75°, and radii 17.5 and 20 mm give a root thickness of 2.5 mm and a tip thickness of 1.25 mm. The radius ratio is 0.875. The repeated-use strain is $0.6(0.025)=0.015$.

| Route | Substitution | Result |
|:--|:--|--:|
| Graph, as printed | $K_2=2.67$ | 2.11 mm in the guide |
| Graph, recalculated | $1.64(2.67)(0.015)(25.4)^2/20$ | 2.11877 mm |
| Alternate, printed $c_2$ | $0.55(0.015)(25.4)^2/2.52$ | 2.11213 mm |
| Alternate, full precision | $c_2=2.53443$ mm using $\phi=37.5^\circ=0.654498\ldots$ rad | 2.10010 mm |

Using 0.654 in the algebraic denominator while evaluating the sine at 37.5° gives $c_2=2.52112$ mm, consistent with the guide’s 2.52 mm. At the precision of these plots both methods give **about 2.1 mm**. The first route rounds to 2.12 mm if its printed inputs are taken literally.

### III · Makrolon annular lamp cover · p. 23

The near-end groove has $d=200$ mm and wall thickness $t=2.5$ mm on each part. Radial interference is 1 mm per side of the diameter. The complete diametral interference is 2 mm. The example then assigns 1 mm **diametral change to each of two equally stiff parts**. Each member’s radial movement is 0.5 mm. The two factors of two describe different geometric operations.

| Step | Value or calculation |
|:--|:--|
| Strain in each member | $1/200=0.005=0.5\%$ |
| Hub outside diameter | $200+2(2.5)=205$ mm |
| Ratio and chart value | $205/200=1.025$, $X_N=0.0017$ |
| Secant modulus | 2,200 MPa at 0.5% |
| Transverse force | $1\times200\times2200\times0.0017=748$ N |
| Mating force | $\mu=0.6$, effective angle 30°, $748\times1.8=1346.4$ N, reported as 1,346 N |

The example assumes aligned machine assembly. When one side of the bead is engaged first at an angle, only the remaining arc needs to deform at once. The guide gives no numerical factor for that manual method.

<a id="issues"></a>

## 7. Source discrepancies and interpretation

These observations are editorial. The transcription retains the source values. The full-page images in the archive preserve the original typesetting.

| PDF p. | Printed issue | Interpretation or check |
|:--|:--|:--|
| 8–9, 16 | The span in Fig. 8 appears as $b$. The length symbol elsewhere resembles 1 or a lowercase l. Some strain labels appear as E. | The transcription uses $\ell$ for length. Use $b$ for width, $\varepsilon$ for strain and $E_s$ for secant modulus. |
| 9 | The symbols list prints “Z = I c”. Note 4 ends after “mechanical”. The irregular-section cells show $c_{(2)}$ or $c_2$, although note 3 defines $c$. | The dimensionally consistent section modulus is $I/c$ in mm³. For a rectangle, $(bh^3/12)/(h/2)=bh^2/6$, agreeing with the force row. The missing end of note 4 is unavailable. |
| 10, 17 | Example II reverses the tensile-side assignment in one sentence and then uses $K_2$ for convex tension. | Table 1 note 2, the Fig. 10 caption and the actual substitution agree on $K_2$ for convex and $K_1$ for concave. |
| 10 | The Fig. 11 ordering of section moduli merits checking for the illustrated sector. | The independent geometry calculation below finds a possible reversal of the face labels. The sampled tables preserve the two panels as printed. |
| 17 | The text shows “0 = 75°”, a minus-like mark after $y$, a blank denominator in the type D equation and a poorly aligned numeric substitution. | Read the angle as $\theta$. The operative forms are $y=1.64K_2\varepsilon\ell^2/r_2$ and $y=0.55\varepsilon\ell^2/c_2$ for this example. The marker “[blank]” records the missing denominator. |
| 18 | The two lever ratios share a fraction bar with an equals sign between the numerators. | The transcription separates them into $\sin\varphi=y_1/\ell_1=y_2/\ell_2$. |
| 21–22 | The text prints “(co)” for a long distance and repeats the secant-modulus label. The radical in the distance criterion ends before $t$. | Read literally, $1.8\sqrt d\,t$ has units of length to the power 3/2. $1.8\sqrt{dt}$ would have units of length. This is a plausible reading only. Verify the intended criterion before using it to classify a groove. |
| 23 | The text uses $E_x$ for the secant modulus, “tang” for tangent and gives 0.039 in next to $2\times1$ mm. | Use $E_s$ and $\tan$. One millimetre is 0.0394 in. The total 2 mm is about 0.0787 in. |
| 25 | The glossary lists P both for deflection force and for angle of repose, and H for root thickness. | Fig. 17 uses $\rho$ for the friction angle, $\mu=\tan\rho$. Use $P$ for force and $h$ for root thickness. |

### Independent check of Fig. 11

For the ideal concentric annular sector drawn in Fig. 20, set the outer radius to one, $q=r_1/r_2$ and $\phi=\theta/2$ in radians. Measure $\bar u$ on the bisector from the common center. Integrating the section about the centroidal axis perpendicular to the bisector gives the normalized area, centroid and second moment

$$
A=\phi(1-q^2),\qquad
\bar u=\frac{2\sin\phi}{3\phi}\frac{1-q^3}{1-q^2},
$$

$$
I_*=\frac{1-q^4}{4}\left(\phi+\frac{\sin(2\phi)}{2}\right)-A\bar u^2.
$$

For $q=0.875$ and $\theta=75^\circ$, $\bar u=0.873278$ and $I_*=0.000691914$. The normalized extreme distances are $1-\bar u$ on the convex side and $\bar u-q\cos\phi$ on the concave side.

| Tensile side | Independent $Z/r_2^3$ | Fig. 11 panel labeled for that side |
|:--|--:|--:|
| Convex | 0.00546 | Right, approximately 0.0038 |
| Concave | 0.00386 | Left, approximately 0.0053 |

Each independent value is closer to the opposite panel at this point. For a real design, measure the second moment about the bending axis and the tensile-side distance in the actual section. The printed $3.8$ mm³ example is preserved as published. The two values of $Z$ affect the force calculation. Example II uses $K$ to determine travel and does not use $Z$.

<a id="samples"></a>

## 8. Sampled values from Figs. 10 and 11

**Approximate digitization of the printed plots.** Each block fixes $r_1/r_2$ and covers the full 15°–180° family. Readings follow the red curve centers on the logarithmic vertical scales. Closely spaced curves, line width, scan skew and grid lines limit precision. Up to three significant digits are shown to distinguish adjacent curves. Values are dimensionless. Refer to the original panels for the continuous curves and use the printed worked-example readings for reproduction.

At 0.875 and 75°, the sampled $K_2$ is approximately 2.69 versus 2.67 annotated in the guide. The sampled $Z_2/r_2^3$ is approximately 0.00378 versus 0.0038 annotated. The discrepancy in the **side assignment** discussed above is separate from the small difference caused by sampling.

#### Radius ratio 0.65

| Arc θ | K₁ | K₂ | Z₁ / r₂³ | Z₂ / r₂³ |
|--:|--:|--:|--:|--:|
| 15° | 1.83 | 2.06 | 0.00445 | 0.00408 |
| 30° | 1.71 | 1.95 | 0.00876 | 0.00763 |
| 45° | 1.58 | 1.83 | 0.012 | 0.0109 |
| 60° | 1.43 | 1.67 | 0.0154 | 0.0135 |
| 75° | 1.3 | 1.52 | 0.0193 | 0.0166 |
| 90° | 1.16 | 1.36 | 0.0251 | 0.0222 |
| 105° | 1.03 | 1.19 | 0.0339 | 0.0294 |
| 120° | 0.911 | 1.07 | 0.0466 | 0.0393 |
| 135° | 0.823 | 0.961 | 0.0641 | 0.0538 |
| 150° | 0.758 | 0.868 | 0.0835 | 0.0733 |
| 165° | 0.684 | 0.784 | 0.108 | 0.0958 |
| 180° | 0.633 | 0.712 | 0.137 | 0.126 |

#### Radius ratio 0.75

| Arc θ | K₁ | K₂ | Z₁ / r₂³ | Z₂ / r₂³ |
|--:|--:|--:|--:|--:|
| 15° | 2.59 | 2.82 | 0.00234 | 0.00225 |
| 30° | 2.36 | 2.66 | 0.00443 | 0.0042 |
| 45° | 2.09 | 2.37 | 0.00622 | 0.00568 |
| 60° | 1.77 | 2.11 | 0.00847 | 0.0074 |
| 75° | 1.52 | 1.86 | 0.0119 | 0.00979 |
| 90° | 1.3 | 1.62 | 0.0174 | 0.014 |
| 105° | 1.11 | 1.4 | 0.0252 | 0.0201 |
| 120° | 0.956 | 1.21 | 0.0364 | 0.0285 |
| 135° | 0.833 | 1.06 | 0.0521 | 0.0411 |
| 150° | 0.743 | 0.947 | 0.0697 | 0.0557 |
| 165° | 0.661 | 0.839 | 0.0917 | 0.0738 |
| 180° | 0.603 | 0.751 | 0.118 | 0.0953 |

#### Radius ratio 0.8

| Arc θ | K₁ | K₂ | Z₁ / r₂³ | Z₂ / r₂³ |
|--:|--:|--:|--:|--:|
| 15° | 3.26 | 3.47 | 0.00149 | 0.00141 |
| 30° | 2.9 | 3.25 | 0.00273 | 0.00253 |
| 45° | 2.47 | 2.86 | 0.00405 | 0.00342 |
| 60° | 2.02 | 2.47 | 0.00567 | 0.00472 |
| 75° | 1.67 | 2.13 | 0.00884 | 0.00687 |
| 90° | 1.38 | 1.8 | 0.0136 | 0.0103 |
| 105° | 1.17 | 1.53 | 0.021 | 0.0154 |
| 120° | 0.976 | 1.31 | 0.0311 | 0.0226 |
| 135° | 0.839 | 1.13 | 0.0458 | 0.0323 |
| 150° | 0.737 | 1 | 0.0624 | 0.0442 |
| 165° | 0.648 | 0.876 | 0.0812 | 0.0591 |
| 180° | 0.585 | 0.773 | 0.103 | 0.077 |

#### Radius ratio 0.875

| Arc θ | K₁ | K₂ | Z₁ / r₂³ | Z₂ / r₂³ |
|--:|--:|--:|--:|--:|
| 15° | 5.04 | 5.21 | 0.00056 | 0.000515 |
| 30° | 4.15 | 4.73 | 0.00109 | 0.000926 |
| 45° | 3.32 | 3.98 | 0.00176 | 0.00144 |
| 60° | 2.48 | 3.28 | 0.00298 | 0.00225 |
| 75° | 1.91 | 2.69 | 0.00528 | 0.00378 |
| 90° | 1.52 | 2.19 | 0.00895 | 0.00618 |
| 105° | 1.24 | 1.78 | 0.0148 | 0.00953 |
| 120° | 1.01 | 1.49 | 0.0221 | 0.0146 |
| 135° | 0.852 | 1.25 | 0.0328 | 0.0212 |
| 150° | 0.731 | 1.08 | 0.0452 | 0.029 |
| 165° | 0.638 | 0.932 | 0.0587 | 0.0389 |
| 180° | 0.561 | 0.82 | 0.0758 | 0.0505 |

#### Radius ratio 0.9

| Arc θ | K₁ | K₂ | Z₁ / r₂³ | Z₂ / r₂³ |
|--:|--:|--:|--:|--:|
| 15° | 6.18 | 6.42 | 0.000337 | 0.000304 |
| 30° | 4.84 | 5.64 | 0.000702 | 0.000552 |
| 45° | 3.72 | 4.65 | 0.00122 | 0.000952 |
| 60° | 2.68 | 3.72 | 0.00227 | 0.00163 |
| 75° | 2.02 | 2.94 | 0.00424 | 0.00293 |
| 90° | 1.57 | 2.38 | 0.00743 | 0.00484 |
| 105° | 1.26 | 1.89 | 0.0122 | 0.00761 |
| 120° | 1.01 | 1.57 | 0.0184 | 0.0117 |
| 135° | 0.857 | 1.3 | 0.0272 | 0.0171 |
| 150° | 0.729 | 1.11 | 0.0372 | 0.0229 |
| 165° | 0.629 | 0.959 | 0.0493 | 0.0313 |
| 180° | 0.553 | 0.843 | 0.0635 | 0.0415 |
