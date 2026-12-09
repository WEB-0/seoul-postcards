import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "seoul-pixel"))
from readme_card import update_readme


class ReadmeCardTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.readme = Path(directory.name) / "README.md"

    def refresh(self):
        update_readme(self.readme, "namsan", "demo", 0, None, None, None, True,
                      "contributions", self.readme.parent / "namsan.png")

    def test_preserves_examples_and_refreshes_only_the_live_block(self):
        for fence, inside in [("````", "```"), ("~~~", "```")]:
            with self.subTest(fence=fence):
                example = (f"{fence}markdown\r\n{inside}\r\n<!-- seoul-postcard:seochon -->\r\n"
                           f"sample\r\n<!-- /seoul-postcard -->\r\n{fence}  \r\n")
                live = "<!-- seoul-postcard:jongno -->\r\nold\r\n<!-- /seoul-postcard -->\r\n"
                self.readme.write_bytes((example + live + "After\r\n").encode())
                self.refresh()
                first = self.readme.read_bytes()
                self.assertTrue(first.startswith(example.encode()))
                self.assertTrue(first.endswith(b"<!-- /seoul-postcard -->\r\nAfter\r\n"))
                self.assertIn(b"<!-- seoul-postcard:namsan -->\r\n", first)
                self.assertNotIn(b"\nold\r", first)
                self.refresh()
                self.assertEqual(self.readme.read_bytes(), first)

    def test_appends_after_an_example_without_live_markers(self):
        example = "```html\n<!-- seoul-postcard:jongno -->\nexample\n<!-- /seoul-postcard -->\n```\n"
        self.readme.write_text(example)
        self.refresh()
        self.assertTrue(self.readme.read_text().startswith(example + "\n<!-- seoul-postcard:namsan -->"))

    def test_open_fence_does_not_receive_a_new_card(self):
        original = "# Notes\n\n~~~html\n<!-- seoul-postcard:jongno -->\n<!-- /seoul-postcard -->\n"
        self.readme.write_text(original)
        with self.assertRaisesRegex(ValueError, "fenced code block"):
            self.refresh()
        self.assertEqual(self.readme.read_text(), original)
