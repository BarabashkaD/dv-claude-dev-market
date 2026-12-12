"""Offline package contracts for the paired snap skills. Standard library only."""
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins" / "dv-freecad-print-workflow"
SKILLS = PLUGIN / "skills"
DESIGN = SKILLS / "design-snap-fits"
CAD = SKILLS / "freecad-snap-fits"
ENCLOSURE = SKILLS / "cad-print-workflow" / "references" / "enclosure"
SOURCE = DESIGN / "references" / "bayer"
GUIDE = SOURCE / "Plastic_Snap_fit_design.md"
SPEC = DESIGN / "references" / "snap-fit-spec.md"


def read(path):
    return path.read_text(encoding="utf-8")


def local_links(path):
    for target in re.findall(r"\]\(([^)\n]+)\)", read(path)):
        url = urlsplit(target)
        if not url.scheme:
            dest = path.parent / unquote(url.path) if url.path else path
            yield dest.resolve(), unquote(url.fragment)


class TestSnapPackage(unittest.TestCase):
    def test_migration(self):
        found = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
        self.assertNotIn("freecad-rib-engineering", found)
        self.assertTrue({
            "design-snap-fits", "freecad-snap-fits", "cad-print-workflow",
            "bambu-print-preparation", "freecad-zone-edit", "freecad-gui-macro",
            "freecad-headless-analysis", "freecad-mcp-operations"
        } <= found)
        self.assertEqual(len(list(ENCLOSURE.rglob("*.png"))), 10)
        self.assertTrue((ENCLOSURE / "overview.md").is_file())
        self.assertEqual(len(list((ENCLOSURE / "references").glob("*.md"))), 13)
        for path in SKILLS.rglob("*.md"):
            self.assertNotIn("freecad-rib-engineering", read(path), path)

    def test_reference_paths_and_source_anchors(self):
        for path in PLUGIN.rglob("*.md"):
            for dest, anchor in local_links(path):
                self.assertTrue(dest.is_relative_to(ROOT), (path, dest))
                self.assertTrue(dest.is_file(), (path, dest))
                if anchor and SOURCE in dest.parents:
                    self.assertIn('id="' + anchor + '"', read(dest), (path, dest, anchor))

    def test_offline_edition(self):
        self.assertEqual(list(SKILLS.rglob(GUIDE.name)), [GUIDE])
        for entry in (DESIGN, CAD):
            self.assertIn(GUIDE, {p for p, _ in local_links(entry / "SKILL.md")})
        md = read(GUIDE)
        for prefix, count in (("p", 26), ("fig-", 29)):
            ids = re.findall(r'<a id="' + prefix + r'(\d+)">', md)
            self.assertEqual(ids, [f"{n:02}" for n in range(1, count + 1)])
        self.assertEqual(re.findall(r"^(?:#### |\*)Table (\d+):", md, re.M), ["1", "2", "3"])
        files = {p for p in SOURCE.rglob("*") if p.is_file()}
        self.assertEqual(len(files), 76)
        images = {p for p in files if p.suffix in {".png", ".jpg"}}
        self.assertEqual(len(images), 72)
        used = {d for p in SOURCE.glob("*.md") for d, _ in local_links(p)}
        self.assertFalse(images - used)
        for p in images:
            with p.open("rb") as image:
                self.assertTrue(image.read(8).startswith((b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")), p)

    def test_clip_vocabulary_and_example(self):
        spec = read(SPEC)
        rows = spec.split("| Parameter | Definition |")[1].split("\n\n")[0]
        names = re.findall(r"\x60([A-Za-z]+)\x60", rows)
        self.assertEqual(len(names), 23)
        self.assertEqual(len(set(names)), 23)
        original = ENCLOSURE / "references" / "enclosure-interface-parameters.md"
        self.assertIn(SPEC, {p for p, _ in local_links(original)})
        self.assertNotIn("BeamRootThickness", read(original))
        example = json.loads(spec.split("\x60\x60\x60json\n")[1].split("\x60\x60\x60")[0])
        d = example["design"]
        pred = example["prediction"]
        self.assertEqual(len(d["ClipPositions"]), d["ClipCount"])
        gap = (d["CatchOpeningSize"]["width"] - d["BeamWidth"]) / 2
        self.assertAlmostEqual(gap, d["sideGapEach"])
        y = max(pred["entryTravelMax"], pred["releaseTravelMax"])
        strain = y * d["BeamRootThickness"] / (0.67 * d["BeamFreeLength"] ** 2)
        self.assertAlmostEqual(strain, pred["nominalPeakStrain"], places=5)
        self.assertIsNone(pred["entryForce"])
        self.assertIsNone(pred["allowableStrain"])


if __name__ == "__main__":
    unittest.main()
