# FreeCAD and print workflow · 3.0.0

Eight skills for snap-fit engineering, editable FreeCAD design and Bambu Studio print preparation, with a bundled shell wrapper and a GUI macro template. This package adds no MCP server, installer, hook, CAD generator, slicer or printer-dispatch code.

See [validation](VALIDATION.md) for tested scenarios and remaining gaps. Physical fit and endurance depend on the printed parts.

## Skills

- [cad-print-workflow](skills/cad-print-workflow/SKILL.md) manages [enclosure design](skills/cad-print-workflow/references/enclosure/overview.md), FDM defaults, decisions, local refinement rounds and CAD readiness.
- [freecad-mcp-operations](skills/freecad-mcp-operations/SKILL.md): use the existing FreeCAD MCP bridge for the user's live window, safely and preserving native editable features.
- [design-snap-fits](skills/design-snap-fits/SKILL.md) selects, sizes and checks both sides of a plastic snap without requiring CAD.
- [freecad-snap-fits](skills/freecad-snap-fits/SKILL.md) builds and verifies paired features in new or existing models, including repeated and locally adjustable latches.
- [bambu-print-preparation](skills/bambu-print-preparation/SKILL.md): prepare accepted geometry, inspect actual layers/supports and classify findings.
- [freecad-zone-edit](skills/freecad-zone-edit/SKILL.md): local edits to a finished solid with zone guards.
- [freecad-headless-analysis](skills/freecad-headless-analysis/SKILL.md): numeric headless checks and measurements, with a quiet wrapper script.
- [freecad-gui-macro](skills/freecad-gui-macro/SKILL.md): a separate GUI-macro run for files a person opens and for view properties.

## Migration from 2.0.0

Replace explicit calls to `freecad-rib-engineering` when updating saved prompts. Its standalone entry is retired. All other existing skill names remain available.

| Request | Start here |
|---|---|
| Choose wall thickness, split a case, add vents, ribs, PCB mounts, hinge or screw supports | `cad-print-workflow` and its enclosure references |
| Size a hook or investigate a broken latch | `design-snap-fits` |
| Add two catches to a finished lid or move only the right latch | `freecad-snap-fits`. It obtains a design from the shared engineering skill when needed. |

The [23 existing clip parameters](skills/design-snap-fits/references/snap-fit-spec.md) retain their names. Map custom model properties to the shared specification. Existing models need no automatic renaming. For a hinge alone, retain the hinge workflow.

For example, ask “Check this hook for a 1 mm entry stroke and 1.3 mm release stroke” or “Встрой в готовый органайзер две защёлки, сохрани шарнир и сделай правую пару независимо регулируемой”.

### Offline reference

The [English Bayer guide](skills/design-snap-fits/references/bayer/Plastic_Snap_fit_design.md) includes all 26 pages, 29 numbered figures and three tables. Open the [figure index](skills/design-snap-fits/references/bayer/README.md) for the drawings or the [engineering notes](skills/design-snap-fits/references/bayer/Snap_fit_engineering_notes.md#issues) for interpretation and errata. Keep all relative files together. Distinguish molded-material examples from printed test data.

## Workflow

Finish and verify the FreeCAD design round first. Consider printing throughout design, but do not require repeated intermediate slicing. Then prepare the accepted revision in Bambu Studio. Correct local print-related geometry in the source model; significant concept, fit, layout or load-path changes reopen a dedicated FreeCAD round before slicing resumes.

For an accepted model under localized review, collect minimal edits in a local refinement round: check the affected geometry after each change (zone guards for finished solids; no recompute in a copy of an accepted assembly), then run one full check once the user closes the round. Readiness and release gates still apply.

Install the `dv-agent-controller` plugin as well: the run-limit rules these skills link to live in its `guarding-autonomous-runs` skill.

Three ways of working: headless scripts for geometry, checks and measurements; a separate GUI-macro run for files a person will open and for view properties; MCP only when the user's live window is needed. Prefer built-in high-level editable features over opaque generated geometry. The skills do not grant execution, installation, publishing or printing authority.

Before using a new method, verify the installed application's official version-relevant documentation and actual bridge capabilities separately. Reuse evidence for routine operations; recheck when versions, methods or assumptions change or an unexpected failure occurs. KiCad checks apply only to actual ECAD work.

## Agent (Claude Code only)

[agents/freecad-worker.md](agents/freecad-worker.md) is a headless executor for one local CAD round. The agent is Claude Code only; in Codex use the skills directly (`freecad-zone-edit`, `freecad-headless-analysis`).

## ChatGPT Desktop and Codex integration

The package includes a portable root `plugin.json` and is exposed through the
repository's native marketplace at [`.agents/plugins/marketplace.json`](../../.agents/plugins/marketplace.json).
For the native route, run `codex plugin marketplace add BarabashkaD/dv-claude-dev-market`, restart the ChatGPT desktop app, select the
marketplace in the Plugins Directory, install this plugin and start a new
conversation to test it. Refresh the marketplace after repository updates so
the host can update its cached local copy. The native catalog also lists
`dv-agent-controller`; the Claude marketplace remains a separate full catalog.

This package does not install or configure FreeCAD MCP. Verify the existing
bridge's actual schemas, health and version at runtime. A standalone
`.agents/skills` route is separate from plugin installation; do not install the
same skills through both routes or assume duplicate names are merged.

## Claude marketplace install

On an already configured marketplace, update the catalog before installing.

```text
/plugin marketplace update dv-claude-dev-market
/plugin install dv-freecad-print-workflow --marketplace BarabashkaD/dv-claude-dev-market
```

The plugin identifier is `dv-freecad-print-workflow@dv-claude-dev-market`. Installation provides instructions and assets, not application installation or proof of live compatibility. Back up custom skill changes outside discoverable skill directories; avoid duplicate copies of these skill names. Verify discovery in a fresh session using the host's current supported workflow.

For standalone authoring, use the host's supported `.agents/skills` location as a separate route from plugin installation. Do not assume a fixed installation path, leave duplicate older versions in other discoverable locations, or combine standalone copies with the plugin route; back up existing customizations first and verify discovery in a fresh session.

FreeCAD and Bambu Studio must be available for their respective tasks. An existing MCP bridge is optional and used only for live-window work; discover its actual schemas at runtime. Report missing methods rather than silently installing software or pretending a namespaced skill is available.

To remove or revert, use the host's supported plugin removal/version workflow and restore any separately backed-up custom skills. This package does not alter existing CAD projects, upstream plugins or application settings by itself.

## Configurable defaults and illustrations

Structural joint rules, gusset counts, default cover shortlist and visual-first discussion are package defaults, not universal manufacturing standards or assumptions about every user. Explicit project requirements and user choices take precedence. Dimensions require local engineering review; no concept image establishes fit, strength, cooling, printability or service life.

The 10 enclosure concept illustrations are AI-generated conceptual references, not validated CAD or production drawings. The Bayer reproductions have separate attribution in [provenance](PROVENANCE.md). Only embedded caBX/C2PA correlation metadata was removed from the public copies; decoded pixel data is unchanged. Authenticated content credentials are therefore not retained; the AI-generated origin is disclosed here.

## Verification and licensing

See [VALIDATION.md](VALIDATION.md) for completed static checks and unperformed runtime tests, [CHANGELOG.md](CHANGELOG.md) for changes and [PROVENANCE.md](PROVENANCE.md) for public attribution and licensing boundaries. This package has not been qualified by live FreeCAD/MCP or Bambu Studio execution, printer operation or physical trials. CAD-ready, slice-reviewed and physically qualified are separate statuses.

The operational skill retains the Apache-2.0 license and historical modification notice for its adapted source material. No license for the original package materials and illustrations is declared in this release; do not interpret that license as licensing the entire package.
