"""Structure checks for gab3-skills.

Run from the repository root: python3 -m unittest discover tests -v
"""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_JSONS = [
    ROOT / ".claude-plugin" / "plugin.json",
    ROOT / ".codex-plugin" / "plugin.json",
    ROOT / ".agents" / "plugins" / "marketplace.json",
]


def read_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}
    front = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            front[key.strip()] = value.strip().strip('"')
    return front


class TestStructure(unittest.TestCase):
    def test_plugin_manifests_exist_and_are_valid_json(self):
        for path in PLUGIN_JSONS:
            with self.subTest(path=str(path)):
                self.assertTrue(path.is_file(), f"missing {path}")
                data = json.loads(path.read_text(encoding="utf-8"))
                self.assertIsInstance(data, dict)

    def test_plugin_versions_match(self):
        claude = json.loads(
            (ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        codex = json.loads(
            (ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        self.assertEqual(claude["version"], codex["version"])
        self.assertEqual(claude["name"], codex["name"])

    def test_marketplace_lists_the_plugin(self):
        marketplace = json.loads(
            (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
        )
        names = [p["name"] for p in marketplace["plugins"]]
        self.assertIn("gab3-toolkit", names)

    def test_skills_have_skill_md_with_frontmatter(self):
        skills = sorted((ROOT / "skills").rglob("SKILL.md"))
        self.assertTrue(skills, "no SKILL.md found under skills/")
        for skill_md in skills:
            with self.subTest(skill=str(skill_md)):
                front = read_frontmatter(skill_md)
                self.assertTrue(front.get("name"), "frontmatter needs a name")
                self.assertTrue(
                    front.get("description"), "frontmatter needs a description"
                )
                self.assertEqual(skill_md.parent.name, front["name"])
                references = skill_md.parent / "references"
                self.assertTrue(
                    references.is_dir(), f"missing references/ for {front['name']}"
                )

    def test_readme_lists_the_skills(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for skill_md in (ROOT / "skills").rglob("SKILL.md"):
            name = read_frontmatter(skill_md).get("name")
            self.assertIn(name, readme, f"{name} missing from README.md")


if __name__ == "__main__":
    unittest.main()
