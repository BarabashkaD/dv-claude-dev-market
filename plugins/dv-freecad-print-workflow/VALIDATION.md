# Validation scope

## 3.0.0 release candidate

### Packaging and routing

- Both catalogs resolve to the same plugin. The two manifests and Claude catalog agree on the version. The repository plugin and public-data checks, staged-file privacy scan, Claude marketplace and plugin validators, and the frontmatter validator for all eight skills passed.
- Separate disposable Codex CLI and Claude Code configurations installed the local candidate. Each installed tree had eight skill entries and the same 131 skill files as the working source, including all 76 Bayer files. All 72 source images decoded. All ten enclosure illustrations matched the previous release byte for byte. This checks local installation and contents. Automatic selection in a user's live session remains unverified.
- Run `python tools/tests/test_snap_fits.py` from the repository root for migration, source links and anchors, document inventory, clip fields and example handoff checks. Four tests passed. The existing 28 repository and eight GUI-template test functions also passed with isolated temporary directories. The complete Linux CI matrix was not run.
- Two independent, read-only tasks exercised sizing and retrofit planning. One detected insufficient release travel and separated that from a positive lateral gap. The other moved a paired hook and window, preserved the original left station and identified a potential rib conflict. No real assembly was modified.

### Numeric and geometry checks

- Reviewed Bayer examples on pp. 16, 17 and 23. Recalculation gave 3.2791 mm and 32.544 N with the guide's rounded thickness, 58.5 N using the printed rounding, approximately 2.1 mm by two sector methods, and 748 N with about 1346 N for the annular example.
- A disposable two-body fixture ran in FreeCADCmd 1.1.4 on Windows with OCCT 7.8.1. A VarSet drove two sketch pads and corresponding subtractive windows. Each Body retained one valid solid. The seated shapes had zero common volume at the tested positions.
- At X = ±18 mm, widening both 6 mm hooks to 7 mm changed both 6.5 mm openings to 7.5 mm. Moving only the right station to +20 mm and increasing its width to 7.5 mm produced an 8 mm opening. Left geometry stayed fixed. Added and removed volumes outside the disjoint edit zones were below 0.000001 mm³ for each part, evaluated by common volumes. The first direct difference check returned an ambiguous empty result. An independent intersection-volume check resolved it.
- Returning to nominal, reopening the intermediate FCStd and reapplying the offset preserved the links. A sampled rigid rotation from 0° to 90° identified hook interference at several entry poses. This exercise did not simulate deflection or prove the closure can pass.

### Scope still open

No end-to-end test on a production organizer, new user-facing GUI save, live MCP round, slicing, printing or physical qualification. No release, commit or publication is implied by these tests. Preserve the historical results below as evidence for their own versions.

## 2.0.0 checks

Static and automated:

- Repository checks `check_plugins` (manifests, catalogs, versions, frontmatter) and `check_public` (public-data scan) pass, in CI mode and with a private denylist and allowlists.
- `pytest` over the repository tools and the skill tests, including the GUI-macro template tests.
- A shell test of the quiet wrapper `fc-quiet.sh`.
- `claude plugin validate` for both plugins and for the repository marketplace.
- Both plugin manifests and both catalogs parse, and versions match across the Codex manifest, the Claude manifest and the Claude catalog.

GUI smoke runs (controller-run, FreeCAD 1.1.4 on macOS, one at a time, on a temporary copy of the user profile): the GUI-macro template ran on an empty document and on a document with a Box and an `App::Link`. Both runs reported `ok: true`, wrote the PNG, the process exited by itself in about 4 s, and the input file was unchanged.

Headless API checks done while authoring: `UnifySameDomain` with `keepShapes`, `limitTolerance`, and the section example on a small prismatic part.

## Not qualified

- Live modelling rounds with the skills, or with the worker agent.
- Bambu Studio import, slicing, layer review and printer dispatch.
- Inputs with `XLink` references.
- Large or BSpline-heavy bodies.
- GUI runs on Linux or Windows.
- Native Desktop/Codex installation and live plugin discovery.
- Physical fit, strength, life or cooling tests.

Documentation and template checks are not execution qualification. No runtime compatibility or physical-performance PASS is claimed.

## Earlier releases

1.3.0 was a documentation update checked by JSON parsing, matching versions and manual workflow walkthroughs. 1.2.0 packaging checks covered manifests, frontmatter, relative links, PNG decoding, the retained Apache-2.0 LICENSE and a manual privacy review; the Claude CLI validation of the legacy marketplace passed. Source documentation links have not all been revalidated.
