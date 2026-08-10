#!/usr/bin/env python3
"""Validate the humanizer-ukr package without external dependencies.

Checks package metadata synchronization, pattern numbering, and (because this
skill tells other people to do it) that SKILL.md itself is free of invisible
Unicode characters and Latin/Cyrillic homoglyph mixing.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL_PATH = ROOT / "SKILL.md"
README_PATH = ROOT / "README.md"

SKILL = SKILL_PATH.read_text(encoding="utf-8")
README = README_PATH.read_text(encoding="utf-8")
PLUGIN = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
MARKETPLACE = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))

PATTERN_COUNT = 37
LINE_BUDGET = 600

INVISIBLE = {
    0x00A0: "NO-BREAK SPACE",
    0x00AD: "SOFT HYPHEN",
    0x200B: "ZERO WIDTH SPACE",
    0x200C: "ZERO WIDTH NON-JOINER",
    0x200D: "ZERO WIDTH JOINER",
    0x2028: "LINE SEPARATOR",
    0x2029: "PARAGRAPH SEPARATOR",
    0x2060: "WORD JOINER",
    0xFEFF: "ZERO WIDTH NO-BREAK SPACE",
}

CYRILLIC = re.compile(r"[Ѐ-ӿ]")
WORD = re.compile(r"[^\W\d_]+", re.UNICODE)

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


# --- frontmatter -------------------------------------------------------------

frontmatter_match = re.match(r"\A---\n(.*?)\n---\n", SKILL, re.DOTALL)
if frontmatter_match is None:
    print("SKILL.md must start with YAML frontmatter", file=sys.stderr)
    raise SystemExit(1)
frontmatter = frontmatter_match.group(1)

for nonportable_key in ("compatibility:", "allowed-tools:"):
    if re.search(rf"(?m)^{re.escape(nonportable_key)}", frontmatter):
        fail(f"Remove nonportable frontmatter key: {nonportable_key[:-1]}")

if not re.search(r"(?m)^name:\s*humanizer-ukr\s*$", frontmatter):
    fail("SKILL.md frontmatter name must be humanizer-ukr")

# --- version synchronization -------------------------------------------------

skill_version_match = re.search(
    r'(?m)^\s+version:\s*["\']([^"\']+)["\']\s*$', frontmatter
)
readme_version_match = re.search(r"(?m)^- \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*", README)

if skill_version_match is None:
    fail("SKILL.md metadata.version is missing")
if readme_version_match is None:
    fail("README version history is missing")

if skill_version_match and readme_version_match:
    versions = {
        skill_version_match.group(1),
        readme_version_match.group(1),
        str(PLUGIN.get("version", "")),
    }
    if len(versions) != 1:
        fail(f"Version mismatch: {sorted(versions)}")

if PLUGIN.get("name") != MARKETPLACE["plugins"][0].get("name"):
    fail("plugin.json and marketplace.json disagree on the plugin name")

# --- pattern numbering -------------------------------------------------------

expected = list(range(1, PATTERN_COUNT + 1))
skill_numbers = [int(n) for n in re.findall(r"(?m)^## ([0-9]+)\. ", SKILL)]
if skill_numbers != expected:
    fail(f"Expected patterns 1-{PATTERN_COUNT} in SKILL.md, found {skill_numbers}")

readme_numbers = {int(n) for n in re.findall(r"(?m)^\| ([0-9]+) \|", README)}
if readme_numbers != set(expected):
    missing = sorted(set(expected) - readme_numbers)
    fail(f"README pattern tables must cover 1-{PATTERN_COUNT}; missing {missing}")

# --- both layers present -----------------------------------------------------

for heading in ("# ЧАСТИНА I.", "# ЧАСТИНА II.", "# ЩО НЕ ЧІПАТИ"):
    if heading not in SKILL:
        fail(f"SKILL.md is missing the section: {heading}")

# --- referenced files exist --------------------------------------------------

for referenced in ("references/slovnyk-zamin.md", "references/doslidzhennia.md"):
    if referenced in SKILL and not (ROOT / referenced).exists():
        fail(f"SKILL.md points at {referenced}, which does not exist")

# --- portability budget ------------------------------------------------------

line_count = len(SKILL.splitlines())
if line_count > LINE_BUDGET:
    fail(f"SKILL.md is {line_count} lines, over the {LINE_BUDGET}-line budget")

# --- dogfood: §14 applied to our own text ------------------------------------

for path in (SKILL_PATH, README_PATH, ROOT / "references" / "slovnyk-zamin.md"):
    text = path.read_text(encoding="utf-8")
    in_code_block = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        for char in line:
            if ord(char) in INVISIBLE:
                fail(
                    f"{path.name}:{lineno} contains {INVISIBLE[ord(char)]} "
                    f"(U+{ord(char):04X})"
                )
        for match in WORD.finditer(line):
            word = match.group()
            if CYRILLIC.search(word) and re.search(r"[A-Za-z]", word):
                fail(f"{path.name}:{lineno} mixes Latin and Cyrillic in {word!r}")

# --- report ------------------------------------------------------------------

if errors:
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    raise SystemExit(1)

version = skill_version_match.group(1) if skill_version_match else "?"
print(
    f"humanizer-ukr v{version} is valid "
    f"({PATTERN_COUNT} patterns, {line_count}/{LINE_BUDGET} lines)"
)
