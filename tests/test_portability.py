"""Regression checks for portable skill instructions and evaluation criteria."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from repo_checks import scan_guidance


class PortabilityTests(unittest.TestCase):
    def test_requirements_in_skill_and_evaluation(self):
        for path in ("skills/sample/SKILL.md", "skills/sample/references/a.md",
                     "evals/scenarios.json"):
            for sentence in ("Require ImageGen for all layouts.",
                             "Require a sketch before edits.",
                             "Make at least one correction.",
                             "Always use English keys.",
                             "Use the saved, versioned file.",
                             "A centered action fails.",
                             "Never use UI automation."):
                with self.subTest(path=path, sentence=sentence):
                    self.assertTrue(scan_guidance(path, sentence))

    def test_optional_choices_and_real_requirements(self):
        self.assertEqual([], scan_guidance("skills/sample/SKILL.md",
            "A centered action can work here. Image generation is optional. "
            "Use the saved revision required by the upload tool. "
            "Never use a credential without authorization."))

    def test_alternative_workflows_have_evaluation_coverage(self):
        scenarios = json.loads((ROOT / "evals/scenarios.json").read_text())
        ids = {case["id"] for case in scenarios}
        self.assertEqual(len(ids), len(scenarios))
        self.assertTrue({"small-edit-without-tools", "project-language-and-source",
                         "correct-first-render", "preserve-action-style",
                         "contextual-feedback", "authorized-verification",
                         "release-status-scope"} <= ids)
        for case in scenarios:
            self.assertTrue(case["expected"] and case["prompt"])
            self.assertTrue((ROOT / "skills" / case["skill"] / "SKILL.md").is_file())
