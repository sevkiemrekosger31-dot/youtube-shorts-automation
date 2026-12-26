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

    def test_manual_episode_leaves_the_schedule_alone(self):
        workflow = (ROOT / ".github/workflows/generate-short.yml").read_text()
        self.assertEqual(len(re.findall(r"- cron:", workflow)), 6)
        self.assertEqual(workflow.count("EPISODE: ${{ inputs.episode }}"), 1)
        block = workflow.split("      episode:\n", 1)[1].split("permissions:", 1)[0]
        self.assertIn("required: false", block)
        self.assertIn("default: ''", block)
