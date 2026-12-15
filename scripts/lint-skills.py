#!/usr/bin/env python3
"""Check every skill: front matter, name matches folder, description, last_verified, eval present, no obvious personal data."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
errors = []
private = re.compile(r'\b(?:192\.168|10\.\d+|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d+\.\d+\b|\.ts\.net\b|/home/[a-z]+/')
for skill in sorted((root / "skills").iterdir()):
    if not skill.is_dir(): continue
    f = skill / "SKILL.md"
    if not f.exists(): errors.append(f"{skill.name}: no SKILL.md"); continue
    t = f.read_text()
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m: errors.append(f"{skill.name}: no front matter"); continue
    fmt = m.group(1)
    name = re.search(r'^name:\s*(\S+)', fmt, re.M)
    if not name or name.group(1) != skill.name: errors.append(f"{skill.name}: name missing or != folder")
    desc = re.search(r'^description:\s*(.+)', fmt, re.M)
    if not desc or len(desc.group(1)) < 40: errors.append(f"{skill.name}: description missing or too short")
    elif len(desc.group(1).strip('"')) > 160: errors.append(f"{skill.name}: description over 160 chars (gets cut off in skill lists)")
    if not re.search(r'last_verified:\s*"?\d{4}-\d{2}-\d{2}', fmt): errors.append(f"{skill.name}: no metadata.last_verified")
    if not (root / "evals" / f"{skill.name}.md").exists(): errors.append(f"{skill.name}: no evals/{skill.name}.md")
    allow = "allow_private_examples: true" in fmt
    for p in ([] if allow else skill.rglob("*")):
        if p.is_file() and private.search(p.read_text(errors="ignore")): errors.append(f"{skill.name}: possible private data in {p.relative_to(root)}")
    if "\u2014" in t: errors.append(f"{skill.name}: em dash")
print("\n".join(errors) if errors else f"ok: {sum(1 for d in (root/'skills').iterdir() if d.is_dir())} skills")
sys.exit(1 if errors else 0)
