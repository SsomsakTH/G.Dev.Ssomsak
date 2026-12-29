import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "scripts" / "validate-skills.py"
SPEC = importlib.util.spec_from_file_location("validate_skills", VALIDATOR_PATH)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)
validate = VALIDATOR.validate


class ScaffoldTests(unittest.TestCase):
    def test_expected_directories_exist(self):
        for name in ("skills", "agents", "scripts", "references"):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_dir())

    def test_six_skills_exist(self):
        skills = sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir())
        self.assertEqual(len(skills), 6)
        self.assertTrue(all((path / "SKILL.md").is_file() for path in skills))

    def test_all_existing_skills_validate(self):
        for path in sorted((ROOT / "skills").iterdir()):
            if path.is_dir():
                with self.subTest(skill=path.name):
                    self.assertEqual(validate(path), [])

    def test_rejects_directory_name_mismatch(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            skill = Path(temp_dir) / "wrong-name"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: expected-name\ndescription: valid description\n---\n"
                "# Instructions\n\nFollow a safe and testable workflow.\n",
                encoding="utf-8",
            )
            self.assertTrue(any("must match directory" in error for error in validate(skill)))

    def test_rejects_empty_description(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            skill = Path(temp_dir) / "example-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: example-skill\ndescription: '   '\n---\n"
                "# Instructions\n\nFollow a safe and testable workflow.\n",
                encoding="utf-8",
            )
            self.assertTrue(any("description must be a non-empty string" in error
                                for error in validate(skill)))

    def test_rejects_unterminated_frontmatter(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            skill = Path(temp_dir) / "example-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text(
                "---\nname: example-skill\ndescription: description\n",
                encoding="utf-8",
            )
            self.assertTrue(any("unterminated YAML frontmatter" in error
                                for error in validate(skill)))


if __name__ == "__main__":
    unittest.main()
