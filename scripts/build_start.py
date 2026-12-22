"""Build a self-contained handoff from the canonical skill, with no network access."""
from html import escape
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
skill = (root / 'skills/eval-creator/SKILL.md').read_text(encoding='utf-8')
template = (root / 'scripts/start.template.html').read_text(encoding='utf-8')
target = Path(sys.argv[1]) if len(sys.argv)>1 else root / 'start.html'
notice = (root / 'LICENSE').read_text(encoding='utf-8')
page = template.replace('<!--SKILL-->', escape(skill))
guide = (root / 'skills/eval-creator/references/runta.md').read_text(encoding='utf-8')
page = page.replace('<!--RUNTA-->', escape(guide))
target.write_text(page.replace('<!--LICENSE-->', escape(notice)), encoding='utf-8')
