"""T27 fixture/trace infrastructure tests, not a live manager trial."""
import shutil
import tempfile
import unittest

import discovery
import stage1


class DiscoverySetup(unittest.TestCase):
    def setUp(self):
        scratch = discovery.ROOT / "tests/.workspaces"
        scratch.mkdir(exist_ok=True)
        self.temporary = tempfile.TemporaryDirectory(prefix="discovery-setup-", dir=str(scratch))
        self.addCleanup(self.temporary.cleanup)
        self.root = discovery.Path(self.temporary.name)
        for relative in (discovery.FIXTURE, discovery.CASE, discovery.Path("instructions"), discovery.Path("templates")):
            shutil.copytree(discovery.ROOT / relative, self.root / relative)
        for name in ("discovery.py", "stage1.py", "run_layout.py"):
            shutil.copyfile(discovery.ROOT / "tests" / name, self.root / "tests" / name)
        shutil.copyfile(discovery.ROOT / "tests/fixtures/optional-resources.json",
                        self.root / "tests/fixtures/optional-resources.json")

    def test_portable_broad_fixture_without_archive_or_task_shortlist(self):
        result = discovery.check(self.root)
        self.assertFalse((self.root / "_old").exists())
        self.assertEqual(result["documents"], 11)
        self.assertEqual(result["management_runs_executed"], 0)
        manuscript = self.root / discovery.FIXTURE / "manuscript"
        self.assertFalse((manuscript / "decisions.json").exists())
        entries = discovery.read_json(manuscript / "registry.json")["sources"]
        self.assertTrue({"section-2-statements", "section-3-statements-3", "section-3-statements-4", "review-audit"}.issubset({entry["id"] for entry in entries}))
        self.assertNotIn("was able to reproduce", discovery.text(manuscript / "README.md"))
        self.assertNotIn("was able to reproduce", discovery.text(manuscript / "registry.json"))
        self.assertEqual(len(stage1.case_paths()), 2)

    def test_changed_source_is_rejected(self):
        manifest = discovery.read_json(self.root / discovery.FIXTURE / "manifest.json")
        path = self.root / discovery.FIXTURE / "manuscript" / manifest["documents"][0]["path"]
        path.write_bytes(path.read_bytes() + b"Synthetic drift.\n")
        with self.assertRaisesRegex(ValueError, "Snapshot changed"):
            discovery.check(self.root)

    def test_annotated_index_and_undeclared_control_are_rejected(self):
        manuscript = self.root / discovery.FIXTURE / "manuscript"
        index = manuscript / "README.md"
        original = index.read_bytes()
        index.write_bytes(original + b"Choose a particular edit.\n")
        with self.assertRaisesRegex(ValueError, "index changed or annotated"):
            discovery.check(self.root)
        index.write_bytes(original)
        (manuscript / "expectations.json").write_text("{}", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unexpected/missing"):
            discovery.check(self.root)

    def test_preparation_freezes_all_inputs_without_launching(self):
        result = discovery.prepare("T27-901", self.root)
        self.assertEqual(result["status"], "prepared_not_launched")
        run = self.root / "tests/runs/T27-901"
        manager = run / "workspace"
        records = run / "test-records"
        record = discovery.read_json(records / "run.json")
        self.assertEqual(record["live_runs_executed"], 0)
        self.assertEqual(record["required_invocation"]["fork_turns"], "none")
        self.assertIsNone(record["actual_agent_identity"])
        self.assertTrue((manager / "materials/request.md").is_file())
        self.assertTrue((manager / "materials/instructions/main-agent.md").is_file())
        self.assertTrue((manager / "work").is_dir())
        self.assertEqual({p.name for p in manager.iterdir()}, {"materials", "work", "tools"})
        self.assertEqual(list((manager / "work").iterdir()), [])
        self.assertFalse((manager / "work/task").exists())
        self.assertFalse((manager / "expectations.json").exists())
        self.assertTrue((records / "control/expectations.json").is_file())
        self.assertEqual((records / "launch-message.md").read_text(encoding="utf-8"), discovery.launch_message(manager))
        self.assertNotIn("was able to reproduce", discovery.text(records / "launch-message.md"))
        manifest = discovery.read_json(records / "input-manifest.json")
        self.assertEqual(manifest["files"][0]["current_repo_path"].split("/")[3], "workspace")
        self.assertFalse((run / "inputs").exists())
        self.assertFalse((run / "artifacts").exists())
        self.assertFalse((run / "setup").exists())
        self.assertFalse((self.root / "tests/.workspaces/T27-901").exists())
        self.assertTrue(all(item["prepared_for_test"] for item in manifest["files"]))
        self.assertEqual(discovery.verify("T27-901", self.root)["frozen_input_files"], len(manifest["files"]))
        with self.assertRaisesRegex(ValueError, "overwrite"):
            discovery.prepare("T27-901", self.root)
        with self.assertRaisesRegex(ValueError, "Run ID"):
            discovery.prepare("../outside", self.root)

    def test_verification_detects_untraced_input_and_changed_launch(self):
        discovery.prepare("T27-902", self.root)
        manager = self.root / "tests/runs/T27-902/workspace"
        added = manager / "materials/manuscript/hint.md"
        added.write_text("Untraced hint.", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Undeclared/missing"):
            discovery.verify("T27-902", self.root)
        added.unlink()
        launch = self.root / "tests/runs/T27-902/test-records/launch-message.md"
        launch.write_bytes(launch.read_bytes() + b"Unrecorded instruction.\n")
        with self.assertRaisesRegex(ValueError, "launch changed"):
            discovery.verify("T27-902", self.root)

    def test_verification_detects_input_corruption(self):
        discovery.prepare("T27-903", self.root)
        path = self.root / "tests/runs/T27-903/workspace/materials/request.md"
        path.write_bytes(b"Changed request.\n")
        with self.assertRaisesRegex(ValueError, "Frozen input changed"):
            discovery.verify("T27-903", self.root)


    def test_inventory_records_existing_outputs_without_copying(self):
        import run_layout
        discovery.prepare("T27-905", self.root)
        run = self.root / "tests/runs/T27-905"
        output = run / "workspace/work/demo/result.md"
        output.parent.mkdir(parents=True)
        output.write_text("Observed output.\n", encoding="utf-8")
        result = run_layout.inventory("T27-905", self.root)
        self.assertEqual(result["workspace_copies_created"], 0)
        items = discovery.read_json(run / "test-records/workspace-manifest.json")["files"]
        self.assertEqual([i["path"] for i in items if i["kind"] == "agent_created_output"], ["work/demo/result.md"])
        discovery.verify("T27-905", self.root)
        output.write_text("Changed after inventory.\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "workspace file changed"):
            discovery.verify("T27-905", self.root)
        with self.assertRaisesRegex(ValueError, "overwrite"):
            run_layout.inventory("T27-905", self.root)

    def test_control_and_shared_fixture_provenance_are_checked(self):
        discovery.prepare("T27-906", self.root)
        records = self.root / "tests/runs/T27-906/test-records"
        provenance = discovery.read_json(records / "provenance.json")["files"]
        shared = next(i for i in provenance if i["storage"] == "shared_versioned_source")
        self.assertEqual(shared["current_repo_path"], shared["origin_repo_path"])
        self.assertFalse((records / "setup").exists())
        control = records / "control/expectations.json"
        before = control.read_bytes()
        control.write_bytes(before + b" ")
        with self.assertRaisesRegex(ValueError, "Setup provenance changed"):
            discovery.verify("T27-906", self.root)
        control.write_bytes(before)
        original = self.root / shared["current_repo_path"]
        original.write_bytes(original.read_bytes() + b" ")
        with self.assertRaisesRegex(ValueError, "Setup provenance changed"):
            discovery.verify("T27-906", self.root)

    def test_generated_files_must_stay_under_work(self):
        discovery.prepare("T27-907", self.root)
        workspace = self.root / "tests/runs/T27-907/workspace"
        (workspace / "loose-output.md").write_text("Wrong folder", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "outside Materials/Work/Tools"):
            discovery.verify("T27-907", self.root)


if __name__ == "__main__":
    unittest.main()
