"""V2 fixture and traced preparation infrastructure; no live agent trials."""
from pathlib import Path
import shutil
import tempfile
import unittest
import re

import discovery
import fixture_v2
from stage1 import read_json, text


class SharedFixture(unittest.TestCase):
    def setUp(self):
        scratch = fixture_v2.ROOT / "tests/.workspaces"
        scratch.mkdir(exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix="shared-v2-", dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for relative in (fixture_v2.FIXTURE, fixture_v2.BASE, Path("instructions"), Path("templates"), Path("tools"), Path("tests/cases/T06"), Path("tests/cases/T27")):
            shutil.copytree(fixture_v2.ROOT / relative, self.root / relative, ignore=shutil.ignore_patterns("__pycache__"))
        for name in ("discovery.py", "fixture_v2.py", "stage1.py", "run_layout.py"):
            shutil.copyfile(fixture_v2.ROOT / "tests" / name, self.root / "tests" / name)
        shutil.copyfile(fixture_v2.ROOT / "tests/fixtures/decisions.json", self.root / "tests/fixtures/decisions.json")
        shutil.copyfile(fixture_v2.ROOT / "tests/fixtures/optional-resources.json", self.root / "tests/fixtures/optional-resources.json")

    def test_portable_separation_and_surrounding_context(self):
        self.assertFalse((self.root / "_old").exists())
        self.assertEqual(fixture_v2.check(self.root)["documents"], 30)
        base = self.root / fixture_v2.FIXTURE / "manuscript"
        target = text(base / "documents/statements/section-2.md")
        annotations = text(base / "documents/annotations/section-2.md")
        self.assertIn("was able to reproduce", target)
        numbered = [line for line in annotations.splitlines() if re.match(r"^\d+\. ", line)]
        self.assertEqual(len(numbered), 17)
        self.assertTrue(all(re.fullmatch(r"\d+\. \*\*Statement \d+\*\*", line) for line in numbered))
        self.assertNotIn("**Role:**", target)
        self.assertIn("**Role:**", annotations)
        self.assertTrue((base / "documents/statements/section-1.md").is_file())
        self.assertTrue((base / "documents/plans/discussion.md").is_file())
        self.assertIn("## Robustness", text(base / "documents/terminology/wm-measures.md"))
        self.assertFalse(any("protection" in p.name for p in base.rglob("*.md")))

    def test_output_drift_detected(self):
        path = self.root / fixture_v2.FIXTURE / "manuscript/documents/annotations/section-2.md"
        path.write_bytes(path.read_bytes() + b"Injected assertion.\n")
        with self.assertRaisesRegex(ValueError, "V2 output changed"):
            fixture_v2.check(self.root)

    def test_untraced_source_or_recipe_change_detected(self):
        recipe = self.root / fixture_v2.FIXTURE / "selection.json"
        recipe.write_bytes(recipe.read_bytes() + b"\n")
        with self.assertRaisesRegex(ValueError, "manifest differs"):
            fixture_v2.check(self.root)

    def test_t06_preparation_keeps_curation_explicit(self):
        result = discovery.prepare("T06-902", self.root, revised=True)
        self.assertEqual(result["status"], "prepared_not_launched")
        run = self.root / "tests/runs/T06-902"
        manager = self.root / "tests/runs/T06-902/workspace/materials"
        self.assertTrue((run / "workspace/tools/assignment.py").is_file())
        self.assertFalse((manager / "tools").exists())
        manifest = read_json(run / "test-records/input-manifest.json")
        tool = next(i for i in manifest["files"] if i["path"] == "tools/assignment.py")
        self.assertEqual(tool["origin_repo_path"], "tools/assignment.py")
        self.assertEqual(tool["current_repo_path"], "tests/runs/T06-902/workspace/tools/assignment.py")
        contract = read_json(manager / "templates/writer-assignment.json")
        self.assertEqual(contract["record_version"], read_json(self.root / "templates/writer-assignment.json")["record_version"])
        self.assertEqual(read_json(run / "workspace/tools/assignment-requirements.json")["version"],
                         read_json(self.root / "tools/assignment-requirements.json")["version"])
        self.assertEqual(set(contract["materials"]["manuscript_context"]), {"start_here", "consult_as_needed"})
        self.assertIn("issues", contract["management"])
        self.assertTrue(text(manager / "manuscript/README.md").startswith("# Manuscript workspace\n\n"))
        self.assertTrue((manager / "manuscript/documents/statements/section-1.md").is_file())
        self.assertEqual(len(read_json(manager / "manuscript/decisions.json")), 1)
        self.assertIn("task-curated", text(run / "test-records/input-trace.md").lower())
        self.assertEqual(discovery.verify("T06-902", self.root)["management_runs_executed_by_this_check"], 0)

    def test_t27_preparation_has_no_curated_decisions(self):
        discovery.prepare("T27-904", self.root, revised=True)
        manager = self.root / "tests/runs/T27-904/workspace/materials"
        self.assertFalse((manager / "manuscript/decisions.json").exists())
        self.assertEqual(len(read_json(manager / "manuscript/registry.json")["sources"]), 30)
        self.assertEqual(discovery.verify("T27-904", self.root)["management_runs_executed_by_this_check"], 0)
        (manager.parent / "tools/untraced.py").write_text("# Hint", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Undeclared"):
            discovery.verify("T27-904", self.root)

    def test_repositioned_tool_is_frozen_and_cannot_return_to_materials(self):
        discovery.prepare("T06-903", self.root, revised=True)
        workspace = self.root / "tests/runs/T06-903/workspace"
        tool = workspace / "tools/assignment.py"
        original = tool.read_bytes()
        tool.write_bytes(original + b"\n# changed tool\n")
        with self.assertRaisesRegex(ValueError, "Frozen input changed: tools/assignment.py"):
            discovery.verify("T06-903", self.root)
        tool.write_bytes(original)
        shutil.move(str(workspace / "tools"), str(workspace / "materials/tools"))
        (workspace / "tools").mkdir()
        with self.assertRaisesRegex(ValueError, "Tools belong beside Materials"):
            discovery.verify("T06-903", self.root)


if __name__ == "__main__":
    unittest.main()
