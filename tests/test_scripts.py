"""Tests for the buyer-facing scripts and the CP4 maintainer tools.

Run: python3 -m unittest discover -s tests
The scripts under test are the generated files in pack/vertical-forge/scripts/.
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "pack" / "vertical-forge" / "scripts"
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))
import kb_common as kc  # noqa: E402

CSV_HEAD = "req_id,title,priority,maturity,feature_id,test_ids,control_ids,evidence,status\n"


def run(script, *args, cwd=None):
    path = script if isinstance(script, Path) else SCRIPTS / script
    r = subprocess.run([sys.executable, str(path), *args], capture_output=True, text=True, cwd=cwd)
    return r.returncode, r.stdout + r.stderr


class ProjectCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.proj = self.tmp / "proj"
        self.proj.mkdir()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def init(self, *extra):
        return run("forge_init.py", "--project", str(self.proj), "--name", "FieldSafe", *extra)

    def write(self, rel, content):
        p = self.proj / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")

    def state(self):
        return json.loads((self.proj / ".forge" / "state.json").read_text())


class StandaloneTest(unittest.TestCase):
    """Agensi runs each script alone: copied to an empty folder it must still work."""

    def test_each_script_alone(self):
        names = sorted(p.name for p in SCRIPTS.glob("*.py"))
        self.assertEqual(names, ["applicability.py", "dod_check.py", "forge_init.py", "forge_status.py",
                                 "traceability_check.py"])
        for name in names:
            with self.subTest(script=name), tempfile.TemporaryDirectory() as d:
                copy = Path(d) / name
                shutil.copy(SCRIPTS / name, copy)
                code, out = run(copy, "--help", cwd=d)
                self.assertEqual(code, 0, out)
                self.assertIn("Exit codes", out)

    def test_generated_in_sync(self):
        code, out = run(TOOLS / "build_embedded.py", "--check")
        self.assertEqual(code, 0, out)


class ForgeInitTest(ProjectCase):
    def test_create_and_refuse_overwrite(self):
        code, out = self.init("--language", "it", "--maturity", "production")
        self.assertEqual(code, 0, out)
        s = self.state()
        self.assertEqual((s["phase"], s["maturity_target"], s["language"], s["audit"]),
                         ("discovery", "production", "it", False))
        for d in ("adr", "evidence", "docs/compliance"):
            self.assertTrue((self.proj / ".forge" / d).is_dir())
        self.assertTrue((self.proj / ".forge" / "decisions-log.md").exists())
        self.assertEqual(self.init()[0], 1)
        self.assertEqual(self.init("--force", "--audit")[0], 0)
        self.assertTrue(self.state()["audit"])

    def test_bad_maturity(self):
        self.assertEqual(self.init("--maturity", "beta")[0], 2)


class ApplicabilityScriptTest(ProjectCase):
    PROFILE = {"answers": {"eu_users": {"value": True}, "processes_personal_data": {"value": True},
                           "b2b": {"value": True}, "ai_features": {"value": "unknown"},
                           "children_users": {"value": False}, "us_users": {"value": False},
                           "no_such_trigger": {"value": True}}}

    def test_missing_profile(self):
        self.init()
        self.assertEqual(run("applicability.py", "--project", str(self.proj))[0], 1)

    def test_json_and_write(self):
        self.init()
        self.write(".forge/compliance-profile.json", self.PROFILE)
        code, out = run("applicability.py", "--project", str(self.proj), "--json")
        self.assertEqual(code, 0, out)
        data = json.loads(out)
        res = {r["id"]: r["result"] for r in data["results"]}
        self.assertEqual(res["eu-gdpr"], "applicable")
        self.assertEqual(res["eu-ai-act"], "possibly applicable")
        self.assertEqual(res["us-federal-coppa"], "not applicable")
        self.assertEqual(data["unknown_trigger_ids"], ["no_such_trigger"])
        self.assertTrue(data["oldest_last_verified"])
        code, out = run("applicability.py", "--project", str(self.proj), "--write")
        self.assertEqual(code, 0, out)
        self.assertTrue(list((self.proj / ".forge").glob("applicability-*.md")))
        s = self.state()
        self.assertIn("eu-gdpr", s["law_files_used"])
        self.assertEqual(s["history"][-1]["event"], "applicability")

    def test_stays_in_project(self):
        self.init()
        code, out = run("applicability.py", "--project", str(self.proj), "--profile", "../outside.json")
        self.assertNotEqual(code, 0)
        self.assertIn("outside the project", out)

    def test_national_privacy_files(self):
        self.init()
        self.write(".forge/compliance-profile.json", {"answers": {
            "de_users": {"value": True}, "fr_users": {"value": False},
            "processes_personal_data": {"value": True}}})
        code, out = run("applicability.py", "--project", str(self.proj), "--json")
        self.assertEqual(code, 0, out)
        res = {r["id"]: r["result"] for r in json.loads(out)["results"]}
        self.assertEqual(res["de-bdsg-tdddg"], "applicable")
        self.assertEqual(res["fr-loi-informatique-libertes-cnil"], "not applicable")


class TraceabilityScriptTest(ProjectCase):
    def test_clean_and_problems(self):
        self.init()
        self.write("tests/close.test.js", "test('FR-001 AC-001-1', () => {}); // CALC-001\n")
        good = CSV_HEAD + (
            "FR-001,Close,Must,MVP,F-001,tests/close.test.js#AC-001-1,,,implemented\n"
            "CALC-001,Rate,Must,MVP,F-001,tests/close.test.js#CALC-001,,,implemented\n"
            "CR-001,Export,Must,MVP,F-002,tests/close.test.js#FR-001,CTL-DSR-01,.forge/evidence/x.md,accepted\n")
        self.write(".forge/traceability.csv", good)
        code, out = run("traceability_check.py", "--project", str(self.proj), "--tests-dir", "tests")
        self.assertEqual(code, 0, out)
        bad = CSV_HEAD + (
            "FR-001,Close,Must,MVP,,,,,implemented\n"
            "FR-001,Dup,Could,MVP,,,,,specified\n"
            "CALC-001,Rate,Must,MVP,F-001,tests/missing.test.js#X,,,done\n"
            "CR-001,Export,Must,MVP,F-002,,,,accepted\n")
        self.write(".forge/traceability.csv", bad)
        code, out = run("traceability_check.py", "--project", str(self.proj), "--json")
        self.assertEqual(code, 1, out)
        problems = " | ".join(json.loads(out)["problems"])
        for needle in ("without feature or tests", "duplicate", "calculation without a test", "without control",
                       "unknown status", "test file not found", "accepted without tests"):
            self.assertIn(needle, problems)


class DodCheckTest(ProjectCase):
    def results(self, *args):
        code, out = run("dod_check.py", "--project", str(self.proj), "--json", "--no-write", *args)
        return code, {r["id"]: r for r in json.loads(out)["results"]} if code != 2 else out

    def test_levels_and_usage(self):
        self.init()
        self.assertEqual(run("dod_check.py", "--project", str(self.proj), "--level", "nope")[0], 2)
        self.assertEqual(run("dod_check.py", "--project", str(self.proj), "--level", "feature")[0], 2)
        code, res = self.results("--level", "mvp")
        self.assertEqual(code, 1)
        self.assertTrue(any(i.startswith("DOD-PROTO-") for i in res), "mvp must include prototype rules")

    def test_waiver_confirmation_and_report(self):
        self.init()
        self.write(".forge/prd.md", "# PRD\n\n## Known gaps\n- none\n")
        code, res = self.results("--level", "prototype")
        manual = [i for i, r in res.items() if r["check_type"] == "manual"]
        auto = [i for i, r in res.items() if r["check_type"] == "automated"]
        self.assertTrue(manual and auto)
        self.assertEqual(res[manual[0]]["result"], "question")
        cfg = {"waived": {auto[0]: "not relevant for the demo"}, "confirmed": {manual[0]: "user said yes"}}
        self.write(".forge/dod-config.json", cfg)
        code, res = self.results("--level", "prototype")
        self.assertEqual(res[auto[0]]["result"], "waived")
        self.assertEqual(res[manual[0]]["result"], "pass")
        code, out = run("dod_check.py", "--project", str(self.proj), "--level", "prototype")
        reports = list((self.proj / ".forge" / "evidence").glob("dod-report-maturity-prototype-*.md"))
        self.assertTrue(reports, out)
        self.assertIn("Summary:", reports[0].read_text())

    def test_calc_sections(self):
        """Regression: each ### CALC section is read whole (bug found by eval detailed-brief)."""
        self.init()
        good = "# PRD\n\n### CALC-001 Rate\n- Source: BLS\n- Test vectors: 1 -> 1\n\n### CALC-002 Cap\n- Source: CFR\n- Test vectors: 2 -> 2\n\n## Other\n"
        self.write(".forge/prd.md", good)
        code, res = self.results("--level", "phase-discovery")
        self.assertEqual(res["DOD-DISC-QUAL-001"]["result"], "pass", res["DOD-DISC-QUAL-001"])
        self.write(".forge/prd.md", good.replace("- Test vectors: 2 -> 2\n", ""))
        code, res = self.results("--level", "phase-discovery")
        self.assertEqual(res["DOD-DISC-QUAL-001"]["result"], "fail")

    def test_applies_if_na(self):
        self.init()
        self.write(".forge/compliance-profile.json", {"answers": {"distributed_via_app_store": {"value": False}}})
        code, res = self.results("--level", "phase-release")
        self.assertEqual(res["DOD-REL-REL-003"]["result"], "n/a")


class ForgeStatusTest(ProjectCase):
    def test_status(self):
        self.assertEqual(run("forge_status.py", "--project", str(self.proj))[0], 1)
        self.init()
        run("dod_check.py", "--project", str(self.proj), "--level", "phase-discovery")
        code, out = run("forge_status.py", "--project", str(self.proj))
        self.assertEqual(code, 0, out)
        self.assertIn("phase discovery", out)
        self.assertIn("phase-discovery", out)
        data = json.loads(run("forge_status.py", "--project", str(self.proj), "--json")[1])
        self.assertEqual(data["gates"]["G1"], "pending")


class FreshnessTest(unittest.TestCase):
    def test_thresholds(self):
        import check_freshness as cf
        law = {"id": "x", "path": "p", "last_verified": "2026-01-01", "status": "in force", "confidence": "high",
               "key_dates": [{"date": "2026-02-01", "what": "applies"}]}
        from datetime import date
        stale, passed = cf.check([law], date(2026, 3, 1))
        self.assertEqual(stale, [])
        self.assertEqual(len(passed), 1)
        stale, _ = cf.check([dict(law, status="proposal/amendment pending")], date(2026, 3, 1))
        self.assertEqual(len(stale), 1)
        stale, _ = cf.check([law], date(2026, 4, 5))
        self.assertEqual(len(stale), 1)

    def test_cli(self):
        self.assertEqual(run(TOOLS / "check_freshness.py", "--today", "2099-01-01")[0], 1)
        self.assertEqual(run(TOOLS / "check_freshness.py", "--today", "bad")[0], 2)


class PackageTest(unittest.TestCase):
    def test_collect_allowlist(self):
        import package
        files, skipped = package.collect()
        rels = {kc.rel(f) for f in files}
        self.assertIn("README.md", rels)
        self.assertIn("scripts/dod_check.py", rels)
        self.assertFalse(any(r.startswith(("research/", "tests/", "src/")) for r in rels))

    def test_dry_run(self):
        code, out = run(TOOLS / "package.py", "--dry-run")
        self.assertEqual(code, 0, out)
        self.assertIn("preflight: score 100", out)


if __name__ == "__main__":
    unittest.main()
