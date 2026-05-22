#!/usr/bin/env python3
"""
Standalone validator for the skill format.

Checks:
- SKILL.md exists at the skill root
- YAML frontmatter parses and contains `name` and `description`
- `name` matches the directory name (a common gotcha)
- Any file referenced from SKILL.md as `references/foo.md` actually exists
- No accidental binary files in the skill folder

Usage: python scripts/validate_skill.py path/to/skill-directory
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")


def fail(msg: str) -> None:
    print(f"❌ {msg}", file=sys.stderr)
    sys.exit(1)


def validate(skill_dir: Path) -> None:
    if not skill_dir.is_dir():
        fail(f"Not a directory: {skill_dir}")

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        fail(f"Missing SKILL.md in {skill_dir}")

    text = skill_md.read_text(encoding="utf-8")

    # Extract frontmatter
    fm_match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not fm_match:
        fail("SKILL.md must start with YAML frontmatter delimited by `---` lines")

    try:
        fm = yaml.safe_load(fm_match.group(1))
    except yaml.YAMLError as e:
        fail(f"Frontmatter is not valid YAML: {e}")

    if not isinstance(fm, dict):
        fail("Frontmatter must be a YAML mapping")

    for required in ("name", "description"):
        if required not in fm:
            fail(f"Frontmatter missing required field: {required}")
        if not isinstance(fm[required], str) or not fm[required].strip():
            fail(f"Frontmatter field `{required}` must be a non-empty string")

    if fm["name"] != skill_dir.name:
        fail(
            f"Frontmatter name `{fm['name']}` does not match directory name "
            f"`{skill_dir.name}` (they must be identical)"
        )

    # Find every "references/foo.md" reference in the body and check it exists
    body = text[fm_match.end():]
    refs = set(re.findall(r"references/([A-Za-z0-9_./-]+\.md)", body))
    missing = [r for r in refs if not (skill_dir / "references" / r).exists()]
    if missing:
        fail(
            "SKILL.md references files that don't exist:\n  "
            + "\n  ".join(f"references/{m}" for m in missing)
        )

    # Sanity check: warn on any non-text files (often unintended)
    suspicious_ext = {".pyc", ".DS_Store", ".swp", ".swo"}
    suspicious = [
        p for p in skill_dir.rglob("*")
        if p.is_file() and (p.suffix in suspicious_ext or p.name == ".DS_Store")
    ]
    if suspicious:
        fail(
            "Suspicious files in skill directory (clean them up):\n  "
            + "\n  ".join(str(p.relative_to(skill_dir)) for p in suspicious)
        )

    # All checks passed
    print(f"✅ {skill_dir.name}: valid")
    print(f"   name: {fm['name']}")
    print(f"   description: {fm['description'][:80]}{'...' if len(fm['description']) > 80 else ''}")
    print(f"   references resolved: {len(refs)}")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: validate_skill.py <skill-directory>")
    validate(Path(sys.argv[1]).resolve())


if __name__ == "__main__":
    main()
