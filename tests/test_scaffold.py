import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ScaffoldTests(unittest.TestCase):
    def test_expected_directories_exist(self):
        for name in ("skills", "agents", "scripts", "references"):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_dir())

    def test_six_skills_exist(self):
        skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertEqual(len(skills), 6)
        self.assertTrue(all((p / "SKILL.md").is_file() for p in skills))

if __name__ == "__main__":
    unittest.main()
