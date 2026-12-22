"""Smoke-test a clean checkout, repeat installs and conflicts with local edits."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'skills/eval-creator/SKILL.md'

GUIDE = SOURCE.parent / 'references/runta.md'

class InstallTest(unittest.TestCase):
    def test_entrypoints(self):
        for parent in ['.claude', '.agents']:
            link = ROOT / parent / 'skills/eval-creator'
            if link.is_symlink():
                self.assertEqual((link / 'SKILL.md').resolve(), SOURCE)
            else:
                self.assertEqual(link.read_text().strip(), '../../skills/eval-creator')

    def test_starter(self):
        with TemporaryDirectory() as folder:
            page = Path(folder) / 'preview.html'
            subprocess.run([sys.executable, str(ROOT / 'scripts/build_start.py'), str(page)], check=True)
            self.assertEqual(page.read_text(encoding='utf-8'), (ROOT / 'start.html').read_text(encoding='utf-8'))
            from html import escape
            self.assertIn(escape(SOURCE.read_text(encoding='utf-8')), page.read_text(encoding='utf-8'))

            self.assertIn(escape(GUIDE.read_text(encoding='utf-8')), page.read_text(encoding='utf-8'))

    def test_license(self):
        from html import escape
        notice = (ROOT / 'LICENSE').read_text(encoding='utf-8')
        self.assertEqual(notice, (SOURCE.parent / 'LICENSE.txt').read_text(encoding='utf-8'))
        self.assertIn('license: MIT', SOURCE.read_text(encoding='utf-8').split('---')[1].splitlines())
        self.assertIn(escape(notice), (ROOT / 'start.html').read_text(encoding='utf-8'))

    def test_copy(self):
        for client in ['all', 'codex', 'gemini', 'cursor', 'claude']:
            with self.subTest(client=client), TemporaryDirectory() as folder:
                cmd = [sys.executable, str(ROOT / 'scripts/install.py'), folder, '--client', client]
                for _ in range(2):
                    subprocess.run(cmd, check=True, capture_output=True)
                files = list(Path(folder).glob('*/skills/eval-creator/SKILL.md'))
                self.assertEqual(len(files), 2 if client == 'all' else 1)
                for path in files:
                    self.assertEqual(path.read_bytes(), SOURCE.read_bytes())
                    self.assertEqual((path.parent / 'references/runta.md').read_bytes(), GUIDE.read_bytes())
                    self.assertTrue((path.parent / 'agents/openai.yaml').is_file())
                    self.assertEqual((path.parent / 'LICENSE.txt').read_bytes(), (ROOT / 'LICENSE').read_bytes())
                files[0].write_text('local edit')
                self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
                self.assertEqual(files[0].read_text(), 'local edit')

if __name__ == '__main__':
    unittest.main()
