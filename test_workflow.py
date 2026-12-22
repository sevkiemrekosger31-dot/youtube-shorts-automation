"""Local checks for the active production entry points and public documentation."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).parent


class WorkflowTests(unittest.TestCase):
    def test_readme_has_no_standalone_key(self):
        data = (ROOT / "README.md").read_text(encoding="utf-8")
        # Never include potentially sensitive text in an assertion message.
        self.assertFalse(any(re.fullmatch(r"key_\S+", line.strip()) for line in data.splitlines()))

    def test_live_uploader_only(self):
        workflow = (ROOT / ".github/workflows/generate-short.yml").read_text()
        for command in ("check", "preview", "publish"):
            self.assertEqual(workflow.count("python youtube.py " + command), 1)
        for legacy in ("generate_short.py", "upload_youtube.py", "story_engine.py"):
            self.assertNotIn(legacy, workflow)
