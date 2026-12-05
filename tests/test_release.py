"""Release checks for gab3-skills: version consistency, JSON validity,
workflow validity, and the changelog builder.

Run from the repository root: python3 -m unittest discover tests -v

Set EXPECTED_VERSION (without the leading "v") to also assert that the
manifests and skills carry exactly that version. The release workflow
sets it from the pushed tag; plain CI runs leave it unset and that
test is skipped.
"""

import json
import os
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT))

from scripts.build_changelog import group_commits, parse_commit, render_changelog

try:
    import yaml
except ImportError:  # PyYAML is installed in CI; without it, skip YAML checks.
    yaml = None

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def read_frontmatter(path):
    """Parse the YAML frontmatter of a SKILL.md without PyYAML.

    Handles top-level keys and one level of nesting (metadata:).
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}
    front = {}
    current_section = None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line.startswith((" ", "\t")) and current_section is not None:
            key, _, value = line.strip().partition(":")
            front.setdefault(current_section, {})[key.strip()] = value.strip().strip('"')
        elif ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip()
            if value == "":
                current_section = key
                front.setdefault(key, {})
            else:
                current_section = None
                front[key] = value.strip('"')
    return front


def plugin_version():
    data = json.loads(
        (ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
    )
    return data["version"]


def skill_versions():
    """Return {skill name: metadata.version} for every SKILL.md."""
    versions = {}
    for skill_md in sorted((ROOT / "skills").rglob("SKILL.md")):
        front = read_frontmatter(skill_md)
        metadata = front.get("metadata", {})
        versions[front.get("name", str(skill_md))] = metadata.get("version")
    return versions


class TestReleaseVersions(unittest.TestCase):
    def test_plugin_versions_match(self):
        claude = json.loads(
            (ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        codex = json.loads(
            (ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        self.assertEqual(claude["version"], codex["version"])
        self.assertEqual(claude["name"], codex["name"])
        self.assertTrue(SEMVER_RE.match(claude["version"]), claude["version"])

    def test_skill_versions_match_plugin_version(self):
        version = plugin_version()
        for name, skill_version in skill_versions().items():
            with self.subTest(skill=name):
                self.assertEqual(skill_version, version)

    def test_expected_version_matches_when_set(self):
        expected = os.environ.get("EXPECTED_VERSION")
        if not expected:
            self.skipTest("EXPECTED_VERSION not set")
        self.assertEqual(plugin_version(), expected)
        for name, skill_version in skill_versions().items():
            with self.subTest(skill=name):
                self.assertEqual(skill_version, expected)

    def test_all_json_files_are_valid(self):
        json_files = [
            p
            for p in ROOT.rglob("*.json")
            if "__pycache__" not in p.parts and ".git" not in p.parts
        ]
        self.assertTrue(json_files, "no JSON files found")
        for path in json_files:
            with self.subTest(path=str(path.relative_to(ROOT))):
                json.loads(path.read_text(encoding="utf-8"))

    def test_workflow_yaml_is_valid(self):
        if yaml is None:
            self.skipTest("PyYAML not installed")
        workflows = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
        self.assertTrue(workflows, "no workflows found")
        for path in workflows:
            with self.subTest(path=str(path.relative_to(ROOT))):
                data = yaml.safe_load(path.read_text(encoding="utf-8"))
                self.assertIsInstance(data, dict)
                # YAML 1.1 parses the bare key `on` as boolean True.
                self.assertTrue("on" in data or True in data)
                self.assertIn("jobs", data)


class TestChangelog(unittest.TestCase):
    def test_groups_commits_by_type(self):
        commits = [
            ("abc1234", "feat(seo-organic-funnel): add the weekly report template"),
            ("def5678", "fix: correct the version check"),
            ("aaa1111", "docs: update the maintenance guide"),
            ("bbb2222", "chore: tidy the CI workflow"),
        ]
        grouped = dict(group_commits(commits))
        self.assertEqual(
            grouped["Features"],
            [("add the weekly report template", "seo-organic-funnel", "abc1234")],
        )
        self.assertEqual(
            grouped["Fixes"], [("correct the version check", None, "def5678")]
        )
        self.assertEqual(
            grouped["Docs"], [("update the maintenance guide", None, "aaa1111")]
        )
        self.assertEqual(grouped["Others"], [("tidy the CI workflow", None, "bbb2222")])

    def test_breaking_change_by_bang_and_by_footer(self):
        commits = [
            ("1111111", "feat!: drop the old report format"),
            ("2222222", "fix(seo-organic-funnel): change the funnel stages\n\nBREAKING CHANGE: stage names changed"),
        ]
        grouped = dict(group_commits(commits))
        self.assertEqual(len(grouped["Breaking Changes"]), 2)
        self.assertNotIn("Features", grouped)
        self.assertNotIn("Fixes", grouped)

    def test_non_conventional_commit_goes_to_other(self):
        grouped = dict(group_commits([("3333333", "initial commit")]))
        self.assertEqual(grouped, {"Others": [("initial commit", None, "3333333")]})

    def test_render_links_each_commit(self):
        grouped = group_commits([("abc1234def", "feat: add the funnel skill")])
        rendered = render_changelog(
            "v0.2.0", grouped, "https://github.com/gab3mioni/gab3-skills"
        )
        self.assertIn("## v0.2.0", rendered)
        self.assertIn("### Features", rendered)
        self.assertIn(
            "- add the funnel skill "
            "([abc1234](https://github.com/gab3mioni/gab3-skills/commit/abc1234def))",
            rendered,
        )

    def test_parse_commit_keeps_scope_and_description(self):
        section, description, scope = parse_commit(
            "abc1234", "feat(seo-organic-funnel): add the weekly report"
        )
        self.assertEqual(section, "feat")
        self.assertEqual(description, "add the weekly report")
        self.assertEqual(scope, "seo-organic-funnel")


if __name__ == "__main__":
    unittest.main()
