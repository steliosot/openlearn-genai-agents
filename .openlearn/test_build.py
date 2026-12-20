"""Small independent courses to check the builder without changing an instructor's files."""
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

import yaml
from build import INDEX, build, publish


class CourseTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(chdir(self.enterContext(TemporaryDirectory())))
        self.lesson = Path("Units/2-Lesson")
        self.lesson.mkdir(parents=True)
        (self.lesson / "Notes.md").write_text("First topic")

    def test_discovery_without_settings(self):
        (self.lesson / "Materials").mkdir()
        (self.lesson / "Materials/Notes.md").write_text("More notes")
        (self.lesson / ".draft.md").write_text("Draft")
        assignment = Path("Units/10-Assignment-Project")
        assignment.mkdir()
        (assignment / "Instructions.txt").write_text("Create a poster.")
        weeks = yaml.safe_load(build()[INDEX])["weeks"]
        self.assertEqual([w["title"] for w in weeks], ["Unit 1 · Lesson", "Assignment 1 · Project"])
        self.assertEqual({m["title"] for m in weeks[0]["materials"]}, {"Notes.md", "Materials/Notes.md"})
        self.assertEqual(weeks[1]["materials"][0]["title"], "Assignment brief")
        self.assertTrue(all(w["objectives"] for w in weeks))

    def test_one_opening_document(self):
        (self.lesson / "Instructions.md").write_text("Read notes.")
        (self.lesson / "Instructions.txt").write_text("More instructions.")
        with self.assertRaisesRegex(ValueError, "Choose one"):
            build()

    def test_word_text_and_repeat_build(self):
        with ZipFile(self.lesson / "Instructions.docx", "w") as doc:
            doc.writestr("word/document.xml", "<document><body><p><t>Start small.</t></p></body></document>")
        result = build()
        first = yaml.safe_load(result[INDEX])["weeks"][0]["materials"][0]
        self.assertEqual(first["title"], "Start here")
        self.assertEqual(result[Path(first["path"])], b"Start small.\n")
        publish(result, check=False)
        publish(build(), check=True)


if __name__ == "__main__":
    unittest.main()
