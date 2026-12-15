import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "skills" / "yuzhang-style-notion"


class SkillBundleTests(unittest.TestCase):
    def test_root_and_bundled_skill_md_are_identical(self):
        root_skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        bundled_skill = (BUNDLE / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(root_skill, bundled_skill)
        self.assertRegex(root_skill, r"(?m)^name:\s*yuzhang-style-notion\s*$")

    def test_bundled_directories_match_root(self):
        for subdir in ("references", "templates", "scripts"):
            root_files = sorted(
                p.name for p in (ROOT / subdir).iterdir() if p.is_file() and not p.name.startswith(".")
            )
            bundled_files = sorted(
                p.name for p in (BUNDLE / subdir).iterdir() if p.is_file() and not p.name.startswith(".")
            )
            self.assertEqual(root_files, bundled_files, f"Mismatch in {subdir} file list")
            for fname in root_files:
                self.assertEqual(
                    (ROOT / subdir / fname).read_bytes(),
                    (BUNDLE / subdir / fname).read_bytes(),
                    f"Content mismatch in {subdir}/{fname}",
                )

    def test_plugin_manifests_and_package_json_versions_align(self):
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        m = re.search(r'(?m)^\s*version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?\s*$', skill_text)
        self.assertIsNotNone(m)
        version = m.group(1)

        for rel in (
            "package.json",
            "plugin.json",
            ".claude-plugin/plugin.json",
            ".cursor-plugin/plugin.json",
        ):
            data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
            self.assertEqual(data["name"], "yuzhang-style-notion", rel)
            self.assertEqual(data["version"], version, rel)
            self.assertEqual(data["license"], "MIT", rel)

        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(marketplace["plugins"][0]["name"], "yuzhang-style-notion")
        self.assertTrue((ROOT / "llms-full.txt").is_file())


if __name__ == "__main__":
    unittest.main()
