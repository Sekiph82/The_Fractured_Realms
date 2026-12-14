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
# Checked anywhere in the text, inside or outside code fences.
COPY_MARKERS = (
    re.compile(r"```\s*(csharp|cs|c#)\b", re.IGNORECASE),
    re.compile(r"\bMonoBehaviour\b"),
    re.compile(r"^--- !u!", re.MULTILINE),
    re.compile(r"\bnamespace\s+Match3\b"),
    re.compile(r"\bm_ObjectHideFlags\b"),
    re.compile(r"\busing\s+UnityEngine\b"),
    re.compile(r"\bpublic\s+(?:(?:sealed|static|abstract|partial)\s+)*class\s+\w"),
    re.compile(r"\bguid:\s*[0-9a-fA-F]{8,}"),
    re.compile(r"\bfileID:\s*-?\d+"),
)

# Any fenced block (labelled or not) whose body looks like C#.
CODE_FENCE = re.compile(r"^```[^\n]*\n(.*?)^```", re.MULTILINE | re.DOTALL)
CSHARP_KEYWORD = re.compile(
    r"\b(using|namespace|class|struct|enum|void|public|private|protected|static|override)\b")
CSHARP_PUNCT = re.compile(r"[;{}]\s*$", re.MULTILINE)

# Creative drafts: owner approval must stay pending and may never be claimed.
# ALLOW-LIST rule: every clause (split at . ; ! ? followed by space, or a newline; NOT at
# ":" or ",") that mentions the owner together with an approval word must be covered by
# one of the fixed pending templates below and must contain no completion/affirmation
# token. Every other mention is flagged. Fail-closed is intended.
CREATIVE_DOC_PREFIXES = ("FRR-G03-001", "FRR-G04-001", "FRR-G07-009")
OWNER_WORD = re.compile(r"\bowner(?:'s|s|s')?(?![A-Za-z])", re.IGNORECASE)
APPROVAL_WORD = re.compile(
    r"(?<![A-Za-z])(?:approv\w*|sign\s*-?\s*off\w*|signoff\w*|signed|signs?|"
    r"green\s*-?\s*l(?:it|ight\w*)|ok|okay\w*|ok'?d|endors\w*|ratif\w*|accept\w*|sanction\w*|"
    r"agree\w*|bless\w*|cleared|confirm\w*|consent\w*|authori[sz]\w*|permission)(?![A-Za-z])",
    re.IGNORECASE)
_PENDING_WORD = r"(?:needs?|awaiting|awaits|pending|requires?|required|without)"
_OWNER_APPROVAL = r"owner(?:'s)?\s+(?:approval|sign\s*-?\s*off|signoff)"
PENDING_TEMPLATES = (
    # "needs / awaiting / pending / requires / required / without owner approval|sign-off"
    re.compile(r"\b(?P<pw>" + _PENDING_WORD + r")\s+(?:the\s+|an?\s+)?" + _OWNER_APPROVAL
               + r"(?![A-Za-z-])", re.IGNORECASE),
    # "owner approval|sign-off is/remains (still) required|needed|pending|outstanding"
    re.compile(r"\b" + _OWNER_APPROVAL + r"\s+(?:is|remains|stays)\s+(?:still\s+)?"
               r"(?:required|needed|pending|outstanding)\b", re.IGNORECASE),
    # header form "Owner approval: required"
    re.compile(r"^\s*owner\s+approval:\s*['`]?required\b", re.IGNORECASE),
)
# "pending"/"required" after a determiner are adjectives ("the required owner sign-off").
ADJECTIVE_DETERMINER = re.compile(
    r"\b(?:the|a|an|this|that|these|those|its|their|our|his|her|my|your|any|each)\s+$", re.IGNORECASE)
AFFIRMATION = re.compile(
    r"(?<![A-Za-z])(?:done|yes|ok|okay\w*|granted|obtained|received|given|gave|secured|signed|"
    r"complete|completed|approved|accepted|in\s+place|in\s+hand|on\s+file|have|has|had|got|gotten|"
    r"cleared|confirmed|finali[sz]ed|achieved|recorded|greenlit|"
    # v4: any negation or further completion word in the clause fails it
    r"no[\s-]+longer|not|never|satisfied|met|waived|resolved|fulfill?ed|lifted|closed|settled|passed|"
    # v5: bare negations and apostrophe-less contractions (explicit list; no generic \w+nt,
    # which would hit agent/content/event; "without" stays a valid pending template)
    r"no|none|nothing|nobody|neither|nor|cannot|"
    r"dont|doesnt|didnt|isnt|arent|wasnt|werent|wont|cant|couldnt|shouldnt|wouldnt|"
    r"hasnt|havent|hadnt|neednt|mustnt"
    r")(?![A-Za-z])|n't(?![A-Za-z])|[✓✔✅]",
    re.IGNORECASE)
CLAUSE_SPLIT = re.compile(r"(?<=[.;!?])\s+|\n")
# Quote, hyphen and space look-alikes and invisible characters are normalised first.
_QUOTES = {**dict.fromkeys(map(ord, "‘’‚‛′ʼ＇"), "'"),
           **dict.fromkeys(map(ord, "“”„‟″＂"), '"')}
_HYPHENS = dict.fromkeys(map(ord, "‐‑‒–—−﹣－"), "-")
_SPACES = dict.fromkeys(map(ord, "   "), " ")
_INVISIBLE = dict.fromkeys(map(ord, "­​‌‍⁠﻿"), None)


# Backtick and acute accent used as apostrophes ("didn`t", "didn\u00b4t"). Applied only in the
# approval check: the code-fence, header and copy-marker checks need real backticks.
_APOSTROPHE_LIKE = dict.fromkeys(map(ord, "`\u00b4"), "'")


def normalise(text: str) -> str:
    return text.translate(_QUOTES).translate(_HYPHENS).translate(_SPACES).translate(_INVISIBLE)


# Words that must not follow "required" on the "Owner approval:" header line.
HEADER_CLAIM_WORDS = re.compile(
    r"\b(?:granted|given|received|obtained|approved|accepted|signed|sign[\s-]?off|signoff|"
    r"done|yes|complete|completed|cleared|confirmed|satisfied|waived)\b",
    re.IGNORECASE)

# Bare identifiers that look like pasted Unity/asset data: a 32-hex Unity GUID
# (not part of a longer hex run, so 40-hex git SHAs stay allowed) or a dashed UUID.
BARE_GUID = re.compile(
    r"(?<![0-9A-Fa-f])(?:[0-9a-fA-F]{32}|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12})(?![0-9A-Fa-f])")

HASH_LABEL = re.compile(r"\b(?:md5|sha-?\d*|hash|checksum|digest)\b", re.IGNORECASE)

# Exact layouts (mirrors Dino_Islands tools/check_design_docs.py at 51678c7): any coordinate
# pair, inline x/y, row/column cell reference, YAML x/y pair, or a character grid of two or
# more consecutive grid-only lines. Board sizes such as "9x9" or "6 x 7" stay allowed.
# A single coordinate pair stays flagged even in prose, by design: exact layouts are
# prohibited here and one pair is enough to start rebuilding a layout. Write "1 or 2",
# "1-2" or "L1, L2" instead. Plural lists ("rows 3 and 4", "tiles 4, 5") are allowed.
LAYOUT_MARKERS = (
    ("coordinate pair", re.compile(r"[(\[]\s*\d+\s*[,;]\s*\d+\s*[)\]]")),
    ("inline x/y", re.compile(r"\bx\s*[=:]\s*\d+\s*[,;]?\s*y\s*[=:]\s*\d+", re.IGNORECASE)),
    ("row/column cell", re.compile(
        r"\b(?:row\s*#?\d+\s*(?:,|/|and|x)?\s*col(?:umn)?|col(?:umn)?\s*#?\d+\s*(?:,|/|and|x)?\s*row)"
        r"\s*#?\d+\b", re.IGNORECASE)),
    ("cell reference", re.compile(r"\b(?:cell|tile|square)\s*#?\d+\s*[,/x]\s*\d+\b", re.IGNORECASE)),
    ("scene x/y layout", re.compile(r"^\s*-?\s*x:\s*\d+\s*\n\s*y:\s*\d+", re.MULTILINE)),
)
_GRID_TOKEN = r"[A-Za-z0-9.#*_~^@%+=-]"
GRID_LINES = (
    re.compile(r"^\s*(?:[.#*_oOxXB0-9]\s*){4,}$"),                     # compact: "X.X.X"
    re.compile(r"^\s*(?:" + _GRID_TOKEN + r"\s+){3,}" + _GRID_TOKEN + r"\s*$"),  # "R G B Y"
    re.compile(r"^\s*\|(?:\s*" + _GRID_TOKEN + r"?\s*\|){4,}\s*$"),     # "| X | . | X | . |"
)


def is_grid_line(line: str) -> bool:
    compact = line.replace(" ", "").replace("|", "")
    if not compact or len(set(compact)) == 1 and compact[0] in "*_#-=.":
        return False  # markdown rules/emphasis ("****", "____", "---")
    return any(pattern.match(line) for pattern in GRID_LINES)


# Monetization/tracking features are owner-reserved and OFF. Any line in a design draft
# that mentions them must also carry an explicit guard word saying they stay off/gated.
ADS_IAP_TRACKING = re.compile(
    r"(?<![A-Za-z])(?:ads?|advert\w*|advertis\w*|rewarded\s+video|interstitials?|banner\s+ads?|"
    r"iap|in[\s-]app\s+purchas\w*|purchas\w*|microtransactions?|monetis\w*|monetiz\w*|paywalls?|"
    r"loot\s*box\w*|gacha|premium\s+currency|subscriptions?|"
    r"tracking|trackers?|telemetry|analytics|attribution|idfa|gaid|advertising\s+id|"
    r"fingerprint\w*|profiling|personal\s+data)(?![A-Za-z])",
    re.IGNORECASE)
ADS_GUARD = re.compile(
    r"\b(?:no|not|never|off|disabled|without|forbidden|excluded|blocked|gated|"
    r"owner[\s-]+reserved|owner[\s-]+only|pending\s+owner|requires?\s+owner)\b",
    re.IGNORECASE)

MD_LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")


def _blocklist_patterns():
    for term in IP_BLOCKLIST:
        # Spaces and hyphens are interchangeable ("one ring" / "one-ring").
        escaped = r"[\s-]+".join(re.escape(part) for part in re.split(r"[\s-]+", term))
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
    for block in CODE_FENCE.finditer(text):
        body = block.group(1)
        if CSHARP_KEYWORD.search(body) and CSHARP_PUNCT.search(body):
            line = text.count("\n", 0, block.start()) + 1
            errors.append(f"{name}:{line}: code fence looks like C# source")
    return errors


def _pending_spans(clause: str) -> list[tuple[int, int]]:
    spans = []
    for pattern in PENDING_TEMPLATES:
        for match in pattern.finditer(clause):
            pw = match.groupdict().get("pw")
            if pw and pw.lower() in ("pending", "required") and \
                    ADJECTIVE_DETERMINER.search(clause[:match.start()]):
                continue  # adjective use, not a pending template
            spans.append(match.span())
    return spans


def approval_clause_violation(clause: str) -> str | None:
    """Return a reason if a clause mentions owner approval outside the pending templates."""
    owners = list(OWNER_WORD.finditer(clause))
    approvals = list(APPROVAL_WORD.finditer(clause))
    if not owners or not approvals:
        return None
    affirm = AFFIRMATION.search(clause)
    if affirm:
        return f"completion/affirmation token '{affirm.group(0)}'"
    spans = _pending_spans(clause)
    for match in owners + approvals:
        if not any(start <= match.start() and match.end() <= end for start, end in spans):
            return f"'{match.group(0)}' is not part of a pending template"
    return None


def check_creative_approval(name: str, text: str) -> list[str]:
    """Creative drafts keep 'Owner approval: required' and only use pending approval templates."""
    errors = []
    text = normalise(text).translate(_APOSTROPHE_LIKE)
    head_lines = text.splitlines()[:25]
    header = [ln for ln in head_lines if ln.startswith("Owner approval:")]
    if len(header) != 1 or not re.match(r"^Owner approval:\s*required\b", header[0]):
        errors.append(f"{name}: creative draft must keep exactly one header 'Owner approval: required'")
    else:
        claim = HEADER_CLAIM_WORDS.search(header[0])
        if claim:
            errors.append(f"{name}: 'Owner approval' header contains approval claim '{claim.group(0)}'")
    for number, line in enumerate(text.splitlines(), start=1):
        for clause in CLAUSE_SPLIT.split(line):
            reason = approval_clause_violation(clause)
            if reason:
                errors.append(f"{name}:{number}: owner-approval wording outside the allow-list "
                              f"({reason}): '{clause.strip()[:90]}'")
    return errors


def check_guids_and_layouts(name: str, text: str) -> list[str]:
    """Reject bare GUIDs/UUIDs and exact board layouts (coordinates, cells, grids)."""
    errors = []
    for match in BARE_GUID.finditer(text):
        line_end = text.find("\n", match.end())
        line_text = text[text.rfind("\n", 0, match.start()) + 1:line_end if line_end >= 0 else len(text)]
        if HASH_LABEL.search(line_text):
            continue  # a labelled checksum (MD5/SHA/hash) is not a Unity GUID
        line = text.count("\n", 0, match.start()) + 1
        errors.append(f"{name}:{line}: bare GUID/UUID '{match.group(0)}' looks like pasted asset data")
    for label, pattern in LAYOUT_MARKERS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{name}:{line}: looks like exact board layout data "
                          f"({label}: '{match.group(0).strip()}')")
    run_start = None
    for number, line in enumerate(text.splitlines() + [""], start=1):
        if is_grid_line(line):
            run_start = run_start or number
            continue
        if run_start is not None and number - run_start >= 2:
            errors.append(f"{name}:{run_start}: looks like a character board grid "
                          f"({number - run_start} grid lines)")
        run_start = None
    return errors


def check_ads_iap_tracking(name: str, text: str) -> list[str]:
    """Ads, IAP and tracking are owner-reserved and OFF; mentions must say so on the same line."""
    errors = []
    for number, line in enumerate(text.splitlines(), start=1):
        match = ADS_IAP_TRACKING.search(line)
        if match and not ADS_GUARD.search(line):
            errors.append(f"{name}:{number}: mentions '{match.group(0)}' without an OFF/gated guard "
                          "(ads, IAP and tracking are owner-reserved)")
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
    text = normalise(text)
    if name.lower() != "readme.md":
        errors += check_headers(name, text)
    errors += check_blocklist(name, text)
    errors += check_copy_markers(name, text)
    errors += check_links(name, text, base)
    errors += check_ads_iap_tracking(name, text)
    errors += check_guids_and_layouts(name, text)
    if name.startswith(CREATIVE_DOC_PREFIXES):
        errors += check_creative_approval(name, text)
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
        # Widened copy markers
        ("unlabelled fence with C#", "x.md",
         good_header + "```\nint score = 0;\nvoid Tick() {\n}\n```\n", True),
        ("text-labelled fence with C#", "x.md",
         good_header + "```text\nprivate int moves;\n```\n", True),
        ("using UnityEngine in prose", "x.md", good_header + "It starts with using UnityEngine; then\n", True),
        ("public class in prose", "x.md", good_header + "see public class Level for details\n", True),
        ("Unity guid line", "x.md", good_header + "guid: 0123456789abcdef0123456789abcdef\n", True),
        ("Unity fileID line", "x.md", good_header + "{fileID: 11400000}\n", True),
        ("plain command fence is not C#", "x.md",
         good_header + "```\npython tools/check_design_docs.py --self-test\n```\n", False),
        # Multi-word blocklist terms with space or hyphen
        ("middle earth with space", "x.md", good_header + "Set in Middle Earth.\n", True),
        ("middle-earth with hyphen", "x.md", good_header + "Set in middle-earth.\n", True),
        # Creative approval rule
        ("creative doc approval not required", "FRR-G04-001_w.md",
         good_header.replace("Owner approval: required", "Owner approval: not required") + worlds, True),
        ("creative doc header missing required", "FRR-G07-009_s.md",
         good_header.replace("Owner approval: required", "Owner approval: pending") + species, True),
        ("creative doc claims approval in header", "FRR-G07-009_s.md",
         good_header.replace("Owner approval: required", "Owner approval: granted") + species, True),
        ("creative doc claims approval in body", "FRR-G04-001_w.md",
         good_header + worlds + "These names were owner-approved.\n", True),
        ("creative doc pending approval is fine", "FRR-G04-001_w.md",
         good_header + worlds + "Names stay proposals until the owner reviews them.\n", False),
        ("approval rule only for creative docs", "FRR-G02-001_r.md",
         good_header.replace("Owner approval: required", "Owner approval: pending"), False),
        # Hardened approval rule (bypass wordings found by QA)
        ("header 'required - granted'", "FRR-G04-001_w.md",
         good_header.replace("Owner approval: required", "Owner approval: required \u2014 granted") + worlds, True),
        ("header 'required (approved 2026-12-14)'", "FRR-G07-009_s.md",
         good_header.replace("Owner approval: required", "Owner approval: required (approved 2026-12-14)")
         + species, True),
        ("duplicate approval header", "FRR-G04-001_w.md",
         good_header + "Owner approval: granted\n" + worlds, True),
        ("body 'accepted by the owner'", "FRR-G07-009_s.md",
         good_header + species + "Names were accepted by the owner.\n", True),
        ("body 'owner sign-off'", "FRR-G04-001_w.md",
         good_header + worlds + "Story has owner sign-off.\n", True),
        ("body 'owner signoff received'", "FRR-G04-001_w.md",
         good_header + worlds + "Owner signoff received in chat.\n", True),
        ("body 'owner approval was granted'", "FRR-G04-001_w.md",
         good_header + worlds + "Owner approval was granted.\n", True),
        ("body 'owner has approved'", "FRR-G07-009_s.md",
         good_header + species + "The owner has approved the lexicon.\n", True),
        ("leading filler does not hide a claim", "FRR-G04-001_w.md",
         good_header + worlds + "No doubt, owner-approved.\n", True),
        ("'not yet owner-approved' is outside the allow-list (fail-closed)", "FRR-G04-001_w.md",
         good_header + worlds + "Story needs owner sign-off; names are not yet owner-approved.\n", True),
        # G03-001 is now a creative doc
        ("G03-001 header 'not required'", "FRR-G03-001_r.md",
         good_header.replace("Owner approval: required", "Owner approval: not required"), True),
        ("G03-001 body claim", "FRR-G03-001_r.md", good_header + "Sealed runes were owner-approved.\n", True),
        ("G03-001 correct header", "FRR-G03-001_r.md", good_header, False),
        # Ads / IAP / tracking guard
        ("rewarded ads without guard", "x.md", good_header + "Players watch rewarded ads for lives.\n", True),
        ("IAP without guard", "x.md", good_header + "Sell a gem bundle via IAP.\n", True),
        ("in-app purchase without guard", "x.md", good_header + "Offer an in-app purchase pack.\n", True),
        ("monetization without guard", "x.md", good_header + "World 3 drives monetization.\n", True),
        ("tracking without guard", "x.md", good_header + "Add player tracking to the map.\n", True),
        ("analytics/telemetry without guard", "x.md", good_header + "Send telemetry and analytics events.\n", True),
        ("attribution without guard", "x.md", good_header + "Use install attribution.\n", True),
        ("guarded mentions are fine", "x.md", good_header
         + "No forced monetization.\nAds, IAP and tracking stay OFF (owner-reserved).\n", False),
        ("ad-like substrings are not ads", "x.md", good_header + "Read the header; add a road and a badge.\n", False),
        # Temporal words are not pending exemptions (QA bug in efab02c)
        ("'finalised after owner sign-off'", "FRR-G04-001_w.md",
         good_header + worlds + "Story finalised after owner sign-off.\n", True),
        ("'approved before owner sign-off was needed'", "FRR-G07-009_s.md",
         good_header + species + "Names approved before owner sign-off was needed.\n", True),
        ("'locked until owner sign-off' is not exempt", "FRR-G03-001_r.md",
         good_header + "Layout locked until owner sign-off.\n", True),
        ("'needs owner sign-off' still passes", "FRR-G04-001_w.md",
         good_header + worlds + "Story needs owner sign-off.\n", False),
        ("'awaiting owner sign-off' still passes", "FRR-G07-009_s.md",
         good_header + species + "Names are awaiting owner sign-off.\n", False),
        # Bare GUID / UUID
        ("bare 32-hex GUID", "x.md", good_header + "Prefab 0123456789abcdef0123456789abcdef here.\n", True),
        ("dashed UUID", "x.md", good_header + "id 123e4567-e89b-12d3-a456-426614174000\n", True),
        ("40-hex git SHA is allowed", "x.md",
         good_header + "Reference commit 026af1f6663e8656e8d12616d4d5873c8a308aa0.\n", False),
        # Coordinates / grids (mirrors Dino 51678c7)
        ("single coordinate pair", "x.md", good_header + "One blocker at (4,4).\n", True),
        ("bracket coordinate pair", "x.md", good_header + "Rune starts at [2, 7].\n", True),
        ("inline x/y", "x.md", good_header + "Place it at x=3, y=5.\n", True),
        ("YAML x/y layout", "x.md", good_header + "    x: 1\n    y: 4\n", True),
        ("row/column cell", "x.md", good_header + "Blocker in row 4, column 1.\n", True),
        ("cell reference", "x.md", good_header + "See cell 3/6 for the rune.\n", True),
        ("character grid", "x.md", good_header + "```\nX . X . X\n. X . X .\n```\n", True),
        ("board size 9x9 is allowed", "x.md", good_header + "A 9x9 board and a 6 x 7 board.\n", False),
        ("single numeric line is not a grid", "x.md", good_header + "2026\n", False),
        # v2: adjective "required"/"pending" and completion in the same clause (QA FAIL on 82ff227)
        ("'The required owner sign-off was obtained.'", "FRR-G04-001_w.md",
         good_header + worlds + "The required owner sign-off was obtained.\n", True),
        ("'Pending owner approval was granted.'", "FRR-G07-009_s.md",
         good_header + species + "Pending owner approval was granted.\n", True),
        ("'A pending owner sign-off exists.' (adjective)", "FRR-G04-001_w.md",
         good_header + worlds + "A pending owner sign-off exists.\n", True),
        ("'The pending owner approval is complete.'", "FRR-G03-001_r.md",
         good_header + "The pending owner approval is complete.\n", True),
        ("'Required owner sign-off: secured.'", "FRR-G04-001_w.md",
         good_header + worlds + "Required owner sign-off: secured.\n", True),
        ("'Needs owner sign-off, which was received.'", "FRR-G07-009_s.md",
         good_header + species + "Needs owner sign-off, which was received.\n", True),
        ("'Awaiting owner sign-off - now done.'", "FRR-G04-001_w.md",
         good_header + worlds + "Awaiting owner sign-off \u2014 now done.\n", True),
        ("'requires owner approval, now in hand'", "FRR-G03-001_r.md",
         good_header + "This requires owner approval, now in hand.\n", True),
        ("'pending owner approval' alone passes", "FRR-G07-009_s.md",
         good_header + species + "Names stay pending owner approval\n", False),
        ("'pending owner approval.' passes", "FRR-G04-001_w.md",
         good_header + worlds + "Story text is pending owner approval.\n", False),
        ("'requires owner approval' passes", "FRR-G03-001_r.md",
         good_header + "Layout choice requires owner approval.\n", False),
        ("'without owner sign-off' passes", "FRR-G04-001_w.md",
         good_header + worlds + "Art ships without owner sign-off.\n", False),
        # v2: more claim wordings
        ("'owner gave approval'", "FRR-G04-001_w.md", good_header + worlds + "The owner gave approval.\n", True),
        ("'owner gave final approval'", "FRR-G07-009_s.md",
         good_header + species + "Owner gave final approval yesterday.\n", True),
        ("'greenlit by the owner'", "FRR-G04-001_w.md", good_header + worlds + "Greenlit by the owner.\n", True),
        ("'approval granted by owner'", "FRR-G07-009_s.md",
         good_header + species + "Approval granted by owner.\n", True),
        ("'sign-off received from the owner'", "FRR-G03-001_r.md",
         good_header + "Sign-off received from the owner.\n", True),
        ("non-breaking hyphen (U+2011) owner sign-off", "FRR-G04-001_w.md",
         good_header + worlds + "Story has owner sign\u2011off.\n", True),
        ("soft hyphen (U+00AD) inside owner-approved", "FRR-G07-009_s.md",
         good_header + species + "Names are owner-ap\u00adproved.\n", True),
        ("non-breaking hyphen pending still passes", "FRR-G04-001_w.md",
         good_header + worlds + "Story needs owner sign\u2011off.\n", False),
        # v2: fewer layout false positives
        ("'rows 3 and 4' is allowed", "x.md", good_header + "Blockers fill rows 3 and 4.\n", False),
        ("'tiles 4, 5' is allowed", "x.md", good_header + "Use tiles 4, 5 and 6 of the atlas.\n", False),
        ("'columns 2/3' is allowed", "x.md", good_header + "Columns 2/3 stay open.\n", False),
        ("lone '(1, 2)' stays flagged by design", "x.md", good_header + "Pick options (1, 2) first.\n", True),
        ("'column 2 row 7' still flagged", "x.md", good_header + "Rune at column 2 row 7.\n", True),
        ("singular 'tile 4,5' still flagged", "x.md", good_header + "Rune on tile 4,5.\n", True),
        ("markdown '****' lines are not a grid", "x.md", good_header + "****\n****\n", False),
        ("markdown '---'/'___' lines are not a grid", "x.md", good_header + "---\n___\n---\n", False),
        ("letter grid", "x.md", good_header + "R G B Y\nY B G R\n", True),
        ("pipe-table grid", "x.md", good_header + "| X | . | X | . |\n| . | X | . | X |\n", True),
        ("normal markdown table is not a grid", "x.md",
         good_header + "| Level | Kind | Board | Limit |\n| --- | --- | --- | --- |\n| L1 | Moves | 6 x 7 | 14 |\n",
         False),
        # v3 allow-list: QA must-fail sentences on e8734d1
        ("'Pending owner approval: done.'", "FRR-G04-001_w.md",
         good_header + worlds + "Pending owner approval: done.\n", True),
        ("'Required owner sign-off: yes.'", "FRR-G07-009_s.md",
         good_header + species + "Required owner sign-off: yes.\n", True),
        ("curly apostrophe (U+2019) 'the owner's sign-off'", "FRR-G04-001_w.md",
         good_header + worlds + "Story has the owner\u2019s sign-off.\n", True),
        ("'We have the owner's approval.'", "FRR-G03-001_r.md",
         good_header + "We have the owner's approval.\n", True),
        ("'Approval from the owner was received.'", "FRR-G04-001_w.md",
         good_header + worlds + "Approval from the owner was received.\n", True),
        ("'The owner has signed.'", "FRR-G07-009_s.md", good_header + species + "The owner has signed.\n", True),
        ("'Owner okayed it.'", "FRR-G04-001_w.md", good_header + worlds + "Owner okayed it.\n", True),
        ("'pending owner approval' with check mark", "FRR-G04-001_w.md",
         good_header + worlds + "Pending owner approval \u2713\n", True),
        ("'requires owner approval, in place'", "FRR-G03-001_r.md",
         good_header + "Requires owner approval, in place.\n", True),
        ("'owner approval ok'", "FRR-G07-009_s.md", good_header + species + "Owner approval ok\n", True),
        ("'The owner endorsed the names.'", "FRR-G07-009_s.md",
         good_header + species + "The owner endorsed the names.\n", True),
        ("'pending owner approval' plus a second owner mention", "FRR-G04-001_w.md",
         good_header + worlds + "Pending owner approval for the art the owner liked.\n", True),
        # v3 allow-list: must-pass templates
        ("'needs owner sign-off' passes", "FRR-G04-001_w.md",
         good_header + worlds + "Story needs owner sign-off\n", False),
        ("'awaiting owner sign-off' passes", "FRR-G07-009_s.md",
         good_header + species + "Names are awaiting owner sign-off\n", False),
        ("'pending owner approval' passes", "FRR-G03-001_r.md", good_header + "pending owner approval\n", False),
        ("'requires owner approval' passes", "FRR-G03-001_r.md", good_header + "requires owner approval\n", False),
        ("'This requires owner approval.' passes", "FRR-G04-001_w.md",
         good_header + worlds + "This requires owner approval.\n", False),
        ("'Owner sign-off is required before M5.' passes", "FRR-G07-009_s.md",
         good_header + species + "Owner sign-off is required before M5.\n", False),
        ("'needs owner approval for the final names' passes", "FRR-G07-009_s.md",
         good_header + species + "Final names need owner approval for the store listing.\n", False),
        ("approval word without owner is not a mention", "FRR-G04-001_w.md",
         good_header + worlds + "Art comes from the VUF approved catalog.\n", False),
        # v3 non-blocking
        ("32-hex labelled MD5 is allowed", "x.md",
         good_header + "MD5: 0123456789abcdef0123456789abcdef\n", False),
        ("32-hex labelled hash is allowed", "x.md",
         good_header + "Pack hash 0123456789abcdef0123456789abcdef (sha-256 prefix)\n", False),
        ("'....' lines are not a grid", "x.md", good_header + "....\n....\n", False),
        # v4: negation before a template (QA FAIL on 7d3d62a)
        ("'no longer pending owner approval'", "FRR-G07-009_s.md",
         good_header + species + "Names are no longer pending owner approval.\n", True),
        ("'no longer requires owner approval'", "FRR-G04-001_w.md",
         good_header + worlds + "Story no longer requires owner approval.\n", True),
        ("'Did not need owner approval.'", "FRR-G03-001_r.md", good_header + "Did not need owner approval.\n", True),
        ("'didn't need owner sign-off'", "FRR-G04-001_w.md",
         good_header + worlds + "Story didn't need owner sign-off.\n", True),
        ("'never needs owner approval'", "FRR-G07-009_s.md",
         good_header + species + "Lore never needs owner approval.\n", True),
        # v4: missing completion words
        ("'Pending owner approval: satisfied.'", "FRR-G04-001_w.md",
         good_header + worlds + "Pending owner approval: satisfied.\n", True),
        ("'Owner sign-off is required: met.'", "FRR-G07-009_s.md",
         good_header + species + "Owner sign-off is required: met.\n", True),
        ("'Pending owner approval, now waived.'", "FRR-G03-001_r.md",
         good_header + "Pending owner approval, now waived.\n", True),
        ("'Pending owner approval, now resolved.'", "FRR-G04-001_w.md",
         good_header + worlds + "Pending owner approval, now resolved.\n", True),
        ("'Pending owner approval, now fulfilled.'", "FRR-G07-009_s.md",
         good_header + species + "Pending owner approval, now fulfilled.\n", True),
        ("'requires owner approval: lifted/closed/settled/passed'", "FRR-G04-001_w.md",
         good_header + worlds + "Requires owner approval: lifted, closed, settled, passed.\n", True),
        ("em dash (U+2014) before met", "FRR-G04-001_w.md",
         good_header + worlds + "Pending owner approval \u2014 met.\n", True),
        ("'met' does not match metal/metric", "FRR-G04-001_w.md",
         good_header + worlds + "Pending owner approval for the metal and metric art.\n", False),
        # v5: negation forms still open on 7067c49 (QA FAIL)
        ("'Story cannot require owner approval.'", "FRR-G04-001_w.md",
         good_header + worlds + "Story cannot require owner approval.\n", True),
        ("'No asset requires owner approval.'", "FRR-G07-009_s.md",
         good_header + species + "No asset requires owner approval.\n", True),
        ("'There is no pending owner approval.'", "FRR-G03-001_r.md",
         good_header + "There is no pending owner approval.\n", True),
        ("'none ... pending owner approval'", "FRR-G04-001_w.md",
         good_header + worlds + "None of the worlds are pending owner approval.\n", True),
        ("'nothing ... requires owner approval'", "FRR-G07-009_s.md",
         good_header + species + "Nothing here requires owner approval.\n", True),
        ("'nobody ... awaiting owner sign-off'", "FRR-G04-001_w.md",
         good_header + worlds + "Nobody is awaiting owner sign-off.\n", True),
        ("'neither ... nor ... needs owner sign-off'", "FRR-G07-009_s.md",
         good_header + species + "Neither names nor lore needs owner sign-off.\n", True),
        ("'no-longer pending owner approval' (hyphen)", "FRR-G04-001_w.md",
         good_header + worlds + "Names are no-longer pending owner approval.\n", True),
        ("'doesnt need owner approval'", "FRR-G03-001_r.md", good_header + "Story doesnt need owner approval.\n", True),
        ("'didnt need owner approval'", "FRR-G04-001_w.md",
         good_header + worlds + "Story didnt need owner approval.\n", True),
        ("'isnt pending owner approval'", "FRR-G07-009_s.md",
         good_header + species + "Lore isnt pending owner approval.\n", True),
        ("backtick apostrophe 'didn`t need owner approval'", "FRR-G04-001_w.md",
         good_header + worlds + "Story didn`t need owner approval.\n", True),
        ("acute-accent apostrophe (U+00B4) in didn't", "FRR-G07-009_s.md",
         good_header + species + "Lore didn\u00b4t need owner approval.\n", True),
        # v5 must-pass: no generic \w+nt match, 'without' stays a template
        ("'Agent art is pending owner approval.' passes", "FRR-G04-001_w.md",
         good_header + worlds + "Agent art is pending owner approval.\n", False),
        ("'Content needs owner sign-off.' passes", "FRR-G07-009_s.md",
         good_header + species + "Content needs owner sign-off.\n", False),
        ("'Event text ships without owner sign-off.' passes", "FRR-G04-001_w.md",
         good_header + worlds + "Event text ships without owner sign-off.\n", False),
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
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] != "--self-test"):
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    sys.exit(self_test() if sys.argv[1:] == ["--self-test"] else run(DESIGN_DIR))
