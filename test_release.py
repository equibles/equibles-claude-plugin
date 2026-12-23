"""python3 -m unittest test_release: each refusal of release.py, on a throwaway plugin and test suite."""

import json
import pathlib
import subprocess
import tempfile
import unittest

import release

CONTRACT = {
    "tools": ["GetInsiderTransactions", "ListFilings", "ShowStockSnapshot"],
    "retiredTools": {"GetCanadianFilings": "ListFilings"},
    "cardInstructions": "Start with a Show tool.",
}


def commit(folder):
    for args in (["init", "-q"], ["add", "-A"],
                 ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "--allow-empty", "-m", "x"]):
        subprocess.run(["git", "-C", str(folder), *args], check=True)


def write(folder, path, text):
    (folder / path).parent.mkdir(parents=True, exist_ok=True)
    (folder / path).write_text(text, encoding="utf-8")


def result(**changes):
    case = {"name": "snapshot", "aggregates": {"score": 1.0}, "arms": {"with": [{"error": None}]}}
    return {"schemaVersion": 1, "partial": False, "cases": [case | changes.pop("case", {})], "costUsd": 1.5} | changes


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = pathlib.Path(temp.name)
        self.plugin, suite = root / "plugin", root / "suite"
        self.addCleanup(setattr, release, "HERE", release.HERE)
        release.HERE = suite
        write(suite, "mcp-contract.json", json.dumps(CONTRACT))
        write(suite, "evals/snapshot/case.yaml", "name: snapshot\n")
        write(suite, "evals/snapshot/graders/01.md", "tool: mcp__plugin_equibles_equibles__ShowStockSnapshot\n")
        commit(suite)
        write(self.plugin, release.CONTRACT, f"# Contract\n\n{release.CARD_HEADING}\n\nStart with a Show tool.\n\n## After\n\nKeep me.\n")
        write(self.plugin, "skills/equibles/SKILL.md", "Call `ShowStockSnapshot`.\n")
        for manifest in release.MANIFESTS:
            write(self.plugin, manifest, '{"version": "1.1.0"}')
        commit(self.plugin)

    def record(self, run):
        path = release.HERE.parent / "result.json"
        path.write_text(json.dumps(run), encoding="utf-8")
        return release.record(self.plugin, path)

    def problems(self):
        return release.lint(self.plugin) + release.versions(self.plugin) + release.recorded_run(self.plugin)

    def refusal(self, run):
        with self.assertRaises(release.Refused) as refused:
            self.record(run)
        return str(refused.exception)

    def test_a_recorded_commit_with_equal_versions_is_ready(self):
        self.record(result())
        self.assertEqual([], self.problems())

    def test_a_squash_merge_of_the_recorded_content_keeps_its_run(self):
        self.record(result())
        commit(self.plugin)
        self.assertEqual([], release.recorded_run(self.plugin))

    def test_a_retired_or_unknown_name_is_refused_with_its_file(self):
        write(self.plugin, "skills/equibles/references/filings.md", "`GetCanadianFilings`, `ShowEverything` or `ListFilings`; Show tools.\n")
        self.assertEqual([
            "skills/equibles/references/filings.md: GetCanadianFilings (now ListFilings) is not a tool the server has",
            "skills/equibles/references/filings.md: ShowEverything is not a tool the server has",
        ], release.lint(self.plugin))

    def test_a_test_case_that_expects_a_gone_tool_is_refused(self):
        write(release.HERE, "evals/snapshot/graders/02.md", "tool: mcp__plugin_equibles_equibles__GetCanadianFilings\n")
        self.assertEqual(1, len(release.lint(self.plugin)))

    def test_stale_card_rules_are_refused_until_synced(self):
        write(release.HERE, "mcp-contract.json", json.dumps(CONTRACT | {"cardInstructions": "Draw two cards."}))
        self.assertIn("card rules differ", release.lint(self.plugin)[0])
        release.sync(self.plugin)
        self.assertEqual([], release.lint(self.plugin))
        self.assertTrue((self.plugin / release.CONTRACT).read_text().endswith("\n\nDraw two cards.\n\n## After\n\nKeep me.\n"))

    def test_different_versions_are_refused(self):
        write(self.plugin, release.MANIFESTS[0], '{"version": "0.3.6"}')
        self.assertIn(".claude-plugin/plugin.json 0.3.6", release.versions(self.plugin)[0])

    def test_a_commit_without_a_run_is_refused(self):
        self.record(result())
        write(self.plugin, "skills/equibles/SKILL.md", "Changed after the run.\n")
        commit(self.plugin)
        self.assertIn("no passing test run is recorded", release.recorded_run(self.plugin)[0])

    def test_test_cases_changed_after_the_run_are_refused(self):
        self.record(result())
        write(release.HERE, "evals/snapshot/prompt.md", "A harder question.\n")
        commit(release.HERE)
        self.assertIn("the test cases changed", release.recorded_run(self.plugin)[0])

    def test_uncommitted_plugin_text_is_refused(self):
        write(self.plugin, "skills/equibles/SKILL.md", "Not committed.\n")
        with self.assertRaises(release.Refused):
            release.recorded_run(self.plugin)

    def test_only_a_complete_passing_run_is_recorded(self):
        self.assertIn("scored 0.5", self.refusal(result(case={"aggregates": {"score": 0.5}})))
        self.assertIn("did not finish", self.refusal(result(case={"arms": {"with": [{"error": "timed out"}]}})))
        self.assertIn("stopped early (cost_ceiling)", self.refusal(result(partial=True, partialReason="cost_ceiling")))
        self.assertIn("1 cases were not run: snapshot", self.refusal(result(cases=[])))
        self.assertIn("result format 2", self.refusal(result(schemaVersion=2)))


if __name__ == "__main__":
    unittest.main()
