"""Copy the portable skill into another project without replacing local edits."""
import argparse
from pathlib import Path
import shutil

source = Path(__file__).resolve().parents[1] / 'skills' / 'eval-creator'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('project', type=Path, help='Existing target project directory')
parser.add_argument('--client', choices=['all', 'codex', 'cursor', 'gemini', 'claude'], default='all')
args = parser.parse_args()
root = args.project.expanduser().resolve()
if not root.is_dir():
    parser.error('Choose an existing project directory')
folders = ['.agents', '.claude'] if args.client == 'all' else [
    '.claude' if args.client == 'claude' else '.agents']
files = ['SKILL.md', 'agents/openai.yaml', 'LICENSE.txt', 'references/runta.md']
pending = []
for folder in folders:
    dst = root / folder / 'skills' / source.name
    if dst.resolve() == source:
        print('Already linked', dst)
        continue
    if any(p.is_symlink() for p in [dst, dst.parent, dst.parent.parent]):
        parser.error(f'Check the existing symlink at {dst} or its parents')
    if dst.exists():
        if all((dst / f).is_file() and (dst / f).read_bytes() == (source / f).read_bytes() for f in files):
            print('Already installed', dst)
            continue
        parser.error(f'Existing copy differs at {dst}. Review it before updating.')
    pending.append(dst)
for dst in pending:
    dst.mkdir(parents=True, exist_ok=False)
    for f in files:
        (dst / f).parent.mkdir(exist_ok=True)
        shutil.copyfile(source / f, dst / f)
    print('Installed', dst)
