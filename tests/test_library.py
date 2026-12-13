import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "_tools"))
import upstream


class Library(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)

    def install(self, *args):
        return subprocess.run([sys.executable, str(ROOT / "_tools/install.py"), *args],
                              env={**os.environ, "HOME": str(self.home)}, capture_output=True)

    def test_install_and_walk(self):
        self.assertEqual(self.install("--check").returncode, 2)
        (self.home / ".pi/agent/skills").mkdir(parents=True)
        for _ in range(2):
            self.assertEqual(self.install("--detected").returncode, 0)
        self.assertEqual(self.install("--detected", "--check").returncode, 0)
        link = self.home / ".pi/agent/skills/knowledge-work"
        self.assertEqual(link.resolve(), ROOT / "skills/knowledge-work")
        self.assertFalse((self.home / ".claude").exists())
        f = link.resolve() / "SKILL.md"
        for item in ["Operations", "vendor review", "CONNECTORS.md"]:
            match = re.search(r"\[" + re.escape(item) + r"\]\(([^)]+)\)", f.read_text())
            self.assertIsNotNone(match)
            f = (f.parent / match[1]).resolve()
        self.assertEqual(f, ROOT / "domains/operations/CONNECTORS.md")

    def test_conflict_preflight(self):
        conflict = self.home / ".codex/skills/knowledge-work"
        conflict.parent.mkdir(parents=True)
        conflict.write_text("custom")
        self.assertNotEqual(self.install("--detected").returncode, 0)
        self.assertEqual(conflict.read_text(), "custom")
        self.assertFalse((self.home / ".agents").exists())

    def test_opt_in_and_invalid_skill(self):
        self.assertNotEqual(self.install("--skill", "../unknown").returncode, 0)
        task = "kw-sales-lead-triage"
        self.assertEqual(self.install("--skill", task).returncode, 0)
        self.assertEqual((self.home / ".agents/skills" / task).resolve(), ROOT / "domains/sales/skills" / task)

    def test_provenance_and_domains(self):
        src = json.loads((ROOT / "_shared/upstream.json").read_text())
        self.assertEqual(src["repository"], upstream.REPO)
        for path in src["files"].values():
            self.assertTrue((ROOT/path).is_file(), path)
        catalog = (ROOT / "skills/knowledge-work/SKILL.md").read_text()
        for folder in (ROOT / "domains").iterdir():
            if folder.is_dir():
                self.assertIn(f"domains/{folder.name}/CONTEXT.md", catalog)

    def test_portability(self):
        names = set()
        for path in ROOT.glob('domains/*/skills/*/SKILL.md'):
            text = path.read_text()
            self.assertNotIn(path.parent.name, names)
            names.add(path.parent.name)
            self.assertIn("../../../../_shared/OPERATING.md", text)
            for marker in ["CLAUDE_PLUGIN_ROOT", "$ARGUMENTS", ".mcp.json", "CLAUDE.md"]:
                self.assertNotIn(marker, text, str(path))
        self.assertIn('kw-sales-lead-triage', names)
        self.assertIn('kw-small-business-lead-triage', names)

    def test_comparison_filter(self):
        domains = ["finance"]
        self.assertTrue(upstream.relevant("finance/skills/new/SKILL.md", domains))
        self.assertTrue(upstream.relevant("finance/CONNECTORS.md", domains))
        self.assertFalse(upstream.relevant(".claude-plugin/marketplace.json", domains))
        self.assertFalse(upstream.relevant("finance/README.md", domains))
        self.assertFalse(upstream.relevant("partner-built/other/skills/a/SKILL.md", domains))
