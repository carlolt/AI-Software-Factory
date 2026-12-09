from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
required = ['README.md', 'SKILL.md', 'SECURITY.md', 'BEST-PRACTICES.md', 'docs/end-user-guide.md', 'docs/agent-setup.md', 'docs/universal-llm-guide.md', 'standards/security.md', 'standards/documentation.md']
errors = []
for name in required:
    p = root / name
    if not p.is_file() or not p.read_text(encoding='utf-8').strip():
        errors.append(f'Missing or empty: {name}')
for name in required:
    p = root / name
    if not p.is_file():
        continue
    for target in re.findall(r'\]\(([^\s)]+)\)', p.read_text(encoding='utf-8')):
        if '://' in target or target.startswith(('#', 'mailto:')):
            continue
        target = target.split('#', 1)[0]
        if target and not (p.parent / target).exists():
            errors.append(f'{name}: broken local link {target}')
print('\n'.join(errors) if errors else 'Required documentation and local links passed')
sys.exit(bool(errors))
