#!/usr/bin/env python3
"""Offline consistency and originality checks for The Fractured Realms design drafts.

Scope: Markdown files under design/. Standard library only; no network, no Unity.
These checks are pre-gate documentation hygiene. They are NOT a legal/IP clearance,
NOT Unity/device evidence and NOT an independent audit.

Usage:
    python tools/check_design_docs.py            # check design/ in this repository
    python tools/check_design_docs.py --self-test  # prove each check rejects bad input

Exit code 0 = all checks passed, 1 = at least one violation, 2 = usage/setup error.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DESIGN_DIR = REPO_ROOT / "design"

# Every design draft must carry these header fields.
REQUIRED_HEADER_FIELDS = ("Task ID:", "Status:", "Owner approval:", "Gate:")
ALLOWED_STATUS = ("DRAFT_PENDING_INDEPENDENT_QA", "IMPLEMENTED_PARTIAL")

# Canonical world order from TASKS.md FRR-G04-009 acceptance text.
WORLD_ORDER = (
    "Floating Kingdoms",
    "Mountains of Fire",
    "Living Forest",
    "Crystal Seas",
    "Echoing Depths",
    "Endless Dunes",
)

# Third-party fantasy IP terms that must not appear in original design drafts.
# Kept here (not in the drafts) so the drafts themselves stay free of the terms.
# Whole-word, case-insensitive. This list is a screening aid, not exhaustive.
IP_BLOCKLIST = (
    # Tolkien legendarium: races, people, places, objects
    "elf", "elves", "elven", "elvish", "dwarf", "dwarves", "dwarven", "orc", "orcs",
    "hobbit", "hobbits", "halfling", "halflings", "ent", "ents", "entwife", "balrog",
    "nazgul", "ringwraith", "sauron", "saruman", "gandalf", "aragorn", "legolas",
    "gimli", "frodo", "bilbo", "gollum", "smeagol", "smaug", "treebeard", "mordor",
    "gondor", "rohan", "rivendell", "lothlorien", "lorien", "moria", "isengard",
    "shire", "hobbiton", "numenor", "silmaril", "silmarillion", "mithril", "istari",
    "valar", "maiar", "uruk", "uruk-hai", "middle-earth", "sindarin", "quenya",
    "khazad", "erebor", "mirkwood", "one ring",
    # Other well-known fantasy/game franchises' proprietary species, places, titles
    "khajiit", "argonian", "dunmer", "altmer", "bosmer", "gelfling", "na'vi",
    "moogle", "chocobo", "beholder", "illithid", "mind flayer", "githyanki",
    "drow", "tauren", "draenei", "azeroth", "warhammer", "skaven", "hearthstone",
    "wayfinder", "pokemon", "aerith", "velaris",
)

# Signs that third-party Unity/C# source or scene YAML was pasted into a draft.
COPY_MARKERS = (
    re.compile(r"```\s*(csharp|cs|c#)\b", re.IGNORECASE),
    re.compile(r"\bMonoBehaviour\b"),
    re.compile(r"^--- !u!", re.MULTILINE),
    re.compile(r"\bnamespace\s+Match3\b"),
    re.compile(r"\bm_ObjectHideFlags\b"),
)

MD_LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")


def _blocklist_patterns():
    for term in IP_BLOCKLIST:
        escaped = re.escape(term).replace(r"\ ", r"[\s-]+")
        yield term, re.compile(r"(?<![A-Za-z])" + escaped + r"(?![A-Za-z])", re.IGNORECASE)


BLOCKLIST_PATTERNS = tuple(_blocklist_patterns())


def check_headers(name: str, text: str) -> list[str]:
    errors = []
    head = "\n".join(text.splitlines()[:25])
    for field in REQUIRED_HEADER_FIELDS:
        if field not in head:
            errors.append(f"{name}: missing header field '{field}' in first 25 lines")
    status = re.search(r"Status:\s*`?([A-Z_]+)", head)
    if status and status.group(1) not in ALLOWED_STATUS:
        errors.append(f"{name}: status '{status.group(1)}' not in {ALLOWED_STATUS} "
                      "(drafts may never self-declare PASS/READY)")
    if re.search(r"\bStatus:\s*`?(PASS|CLOSED|ACCEPTED)", head):
        errors.append(f"{name}: draft self-declares acceptance")
    return errors


def check_blocklist(name: str, text: str) -> list[str]:
    errors = []
    for term, pattern in BLOCKLIST_PATTERNS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{name}:{line}: third-party IP term '{term}'")
    return errors


def check_copy_markers(name: str, text: str) -> list[str]:
    errors = []
    for pattern in COPY_MARKERS:
        match = pattern.search(text)
        if match:
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{name}:{line}: looks like copied Unity/C# source ({pattern.pattern})")
    return errors


def check_links(name: str, text: str, base: Path) -> list[str]:
    errors = []
    for target in MD_LINK.findall(text):
        if re.match(r"^[a-z]+://", target) or target.startswith("mailto:"):
            continue
        if not (base / target).resolve().exists():
            errors.append(f"{name}: broken relative link '{target}'")
    return errors


def check_world_order(name: str, text: str) -> list[str]:
    """World plan must list the six worlds as level-2 headings in canonical order."""
    headings = re.findall(r"^##\s+World\s+(\d)\s*[|:-]\s*(.+?)\s*$", text, re.MULTILINE)
    found = [(int(num), title.strip()) for num, title in headings]
    expected = [(i + 1, world) for i, world in enumerate(WORLD_ORDER)]
    if found != expected:
        return [f"{name}: world headings {found} != expected {expected}"]
    return []


def check_species_table(name: str, text: str) -> list[str]:
    """Species lexicon table: unique names, one species per canonical world."""
    errors = []
    rows = re.findall(r"^\|\s*(S\d)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", text, re.MULTILINE)
    if len(rows) != len(WORLD_ORDER):
        return [f"{name}: expected {len(WORLD_ORDER)} species rows (S1..S6), found {len(rows)}"]
    names = [species for _, species, _ in rows]
    if len({n.lower() for n in names}) != len(names):
        errors.append(f"{name}: duplicate species names {names}")
    worlds = [world for _, _, world in rows]
    if worlds != list(WORLD_ORDER):
        errors.append(f"{name}: species world column {worlds} != canonical order")
    return errors


def check_text(name: str, text: str, base: Path) -> list[str]:
    errors = []
    if name.lower() != "readme.md":
        errors += check_headers(name, text)
    errors += check_blocklist(name, text)
    errors += check_copy_markers(name, text)
    errors += check_links(name, text, base)
    if name.startswith("FRR-G04-001"):
        errors += check_world_order(name, text)
    if name.startswith("FRR-G07-009"):
        errors += check_species_table(name, text)
    return errors


def run(design_dir: Path) -> int:
    if not design_dir.is_dir():
        print(f"ERROR: design directory not found: {design_dir}", file=sys.stderr)
        return 2
    files = sorted(design_dir.glob("*.md"))
    if not files:
        print("ERROR: no design/*.md files", file=sys.stderr)
        return 2
    errors = []
    for path in files:
        errors += check_text(path.name, path.read_text(encoding="utf-8"), path.parent)
    for err in errors:
        print("FAIL", err)
    print(f"checked {len(files)} files, {len(BLOCKLIST_PATTERNS)} blocklist terms, "
          f"{len(errors)} violations")
    return 1 if errors else 0


def self_test() -> int:
    """Negative and positive cases: each bad sample must be rejected, the good one accepted."""
    base = DESIGN_DIR if DESIGN_DIR.is_dir() else REPO_ROOT
    good_header = ("Task ID: FRR-G00-000\nStatus: `DRAFT_PENDING_INDEPENDENT_QA`\n"
                   "Owner approval: required\nGate: BLOCKED\n")
    worlds = "".join(f"## World {i + 1} | {w}\n" for i, w in enumerate(WORLD_ORDER))
    species = "".join(f"| S{i + 1} | Name{i} | {w} |\n" for i, w in enumerate(WORLD_ORDER))
    cases = [
        ("missing header", "x.md", "Status: `DRAFT_PENDING_INDEPENDENT_QA`\n", True),
        ("self-declared PASS", "x.md", good_header.replace(
            "`DRAFT_PENDING_INDEPENDENT_QA`", "`PASS`"), True),
        ("blocklisted race term", "x.md", good_header + "A noble Elven city.\n", True),
        ("blocklisted multiword", "x.md", good_header + "Forged the One-Ring.\n", True),
        ("blocklist must not match substrings", "x.md",
         good_header + "Present enterprise elfin? no: shelf, current, dwarfish-free.\n", False),
        ("copied C# fence", "x.md", good_header + "```csharp\nint a;\n```\n", True),
        ("copied scene YAML", "x.md", good_header + "--- !u!114 &1\n", True),
        ("broken link", "x.md", good_header + "[x](does-not-exist.md)\n", True),
        ("world order wrong", "FRR-G04-001_w.md",
         good_header + worlds.replace("World 1 | Floating Kingdoms", "World 1 | Crystal Seas"), True),
        ("world order right", "FRR-G04-001_w.md", good_header + worlds, False),
        ("species duplicate", "FRR-G07-009_s.md",
         good_header + species.replace("Name1", "Name0"), True),
        ("species count wrong", "FRR-G07-009_s.md",
         good_header + "".join(species.splitlines(True)[:5]), True),
        ("species right", "FRR-G07-009_s.md", good_header + species, False),
    ]
    failures = 0
    for label, name, text, expect_errors in cases:
        got = check_text(name, text, base)
        ok = bool(got) == expect_errors
        failures += 0 if ok else 1
        print(f"{'PASS' if ok else 'FAIL'} self-test: {label} -> {len(got)} violation(s)")
    print(f"self-test: {len(cases) - failures}/{len(cases)} cases behaved as expected")
    return 1 if failures else 0


if __name__ == "__main__":
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] != "--self-test"):
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    sys.exit(self_test() if sys.argv[1:] == ["--self-test"] else run(DESIGN_DIR))
