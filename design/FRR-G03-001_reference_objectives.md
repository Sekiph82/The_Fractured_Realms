# FRR-G03-001 | First three reference objectives (behavior reference only)

Task ID: FRR-G03-001 (root `TASKS.md`, milestone FRR-G03)
Status: `DRAFT_PENDING_INDEPENDENT_QA` (documentation deliverable only; the row stays unchecked)
Owner approval: required for any creative choice in this note; the piece and obstacle named in section 4 are proposals pending owner approval (FRR-G01-009/010), and level feel and pacing need owner approval later in FRR-G03-008
Gate: Unity smoke, Level Factory schema match and level authoring stay BLOCKED by ENG-M24, LFX-M14 and VUF-M11 independent PASS
Author: The Fractured Realms Claude specialist, 2026-12-14. Source base: `Sekiph82/The_Fractured_Realms` `980e50e`.

## 1. Purpose and rules

The TASKS.md dependency section says the first three early-level intents are *inspired by* Daltonbr/Match3 and must be independently created on our shared Engine. This note records what those three reference levels teach, in neutral terms, so that FRR-G03-002..005 can be authored later in the Level Factory without opening the reference project again.

- Nothing from the reference project is imported: no C# source, no `.unity` scenes, no prefabs, sprites, fonts or audio. This document contains only short factual parameters (board size, move/time budget, score thresholds) and a plain-language description of each level's goal.
- Board layouts are described qualitatively. Our levels get their own layouts, authored in Level Factory and validated by the Engine solver.
- Mechanics come from our shared Engine only (TASKS.md: "no second match algorithm, custom gravity or special-combination solver").

## 2. Reference identification

| Field | Value |
| --- | --- |
| Repository | `github.com/daltonbr/Match3` (read via GitHub API, no clone) |
| Commit inspected | `026af1f6663e8656e8d12616d4d5873c8a308aa0` (committed 2026-11-22) |
| Files read | `Assets/Scenes/Level01.unity`, `Level02.unity`, `Level03.unity` (level component values only); `Assets/Scripts/Level*.cs`, `GameGrid.cs`, `PieceType.cs` (to interpret those values) |
| License observed | The repository now carries an MIT `LICENSE` (added in commit `6cd00f6`, 2026-11-22). Its README says the project is based on a third-party online course, and third-party code/assets keep their own licenses |
| Our licence position | Unchanged: **behavior reference only**. TASKS.md (written before the MIT file appeared) says the repo "does not currently establish permission for code/asset reuse". Whether the new MIT grant changes anything is an owner/legal decision (FRR-G00-009, FRR-G11-001). This note does not rely on it |

## 3. What each reference level teaches

| | Reference Level 1 | Reference Level 2 | Reference Level 3 |
| --- | --- | --- | --- |
| Level type | Moves + score target | Obstacle clearing | Timer + score target |
| Board | 6 x 7 | 9 x 9 | 8 x 8 |
| Budget | 14 moves | 15 moves | 90 seconds |
| Win condition | Reach 15,000 points when moves run out | Clear every blocker before moves run out | Reach 50,000 points when time runs out |
| Star thresholds | 15,000 / 18,000 / 21,000 | 10,000 / 20,000 / 30,000 | 50,000 / 60,000 / 75,000 |
| Pre-placed content | None, random fill | 9 non-movable "bubble" blockers in two staggered rows across the upper half of the board | None, random fill |
| Lesson | Basic swap, 3-in-a-row, cascades, score | Blockers break when a match happens next to them; plan around fixed cells | Speed and specials under time pressure |
| Extra rule | none | Leftover moves pay a fixed bonus per move on a win | Lose on time-out if the target is missed |

Shared mechanics in all three: a 4-match creates a row or column clearer (direction follows the swap axis; cascade-made 4-matches fall back to an unseeded random call, and the special's cell is also picked at random); a 5+ match creates a color clearer that removes every piece of the swapped color; line clearers clear a full row or column.

## 4. Translation into The Fractured Realms level intents

TASKS.md already fixes the teaching order for our first four levels (FRR-G03-002..005). It differs from the reference order, and that is intentional:

| Our level | Row | Teaching goal (from TASKS.md) | Reference idea reused | What changes |
| --- | --- | --- | --- | --- |
| L1 | FRR-G03-002 | Guided 3-match swap, hand/pointer hint, valid move list | Ref L1: small board, generous budget, no blockers | Moves-based, with a proposed **collect-piece goal** (example only: "collect N fire prisms"; which piece is used is a proposal pending owner approval). The Engine's goal model has no score-only goal; score drives stars only. Controlled starting layout, not random fill |
| L2 | FRR-G03-003 | 4-match and line special, controlled start | Shared 4-match rule | Starting layout must guarantee one 4-match. Special direction comes from the Engine, never from an unseeded random call |
| L3 | FRR-G03-004 | 5-match and color special, or a second goal | Ref L3 lesson (specials pay off) | **No timer.** Timed play is an optional mode that stays OFF (FRR-G12-011). Ref L3's time pressure becomes a moves budget |
| L4 | FRR-G03-005 | First title-specific obstacle or restoration objective | Ref L2 (blockers broken by adjacent matches) | Proposed: introduce **sealed runes** (a candidate theme obstacle from the product thesis, pending owner approval in FRR-G01-010), mapped to an Engine obstacle capability and a clear-obstacle goal. Our own layout |

The FTUE envelope in FRR-G03-009 (teach swap/special/goal in L1-L3 only, idle legal hint, no forced monetization) applies to all four.

## 5. Mapping notes for the later Factory/Engine work

These are candidate mappings, observed on Engine `origin/main` `c1c6118` (2026-12-14). The Engine contract is **not frozen** until ENG-M24 PASS, so every row is `NOT_VERIFIED`.

| Reference concept | Candidate shared concept | Status |
| --- | --- | --- |
| Score target win | Score and star thresholds only; win via a goal | NOT_VERIFIED |
| "Clear all bubbles" | Engine `GoalKind.ClearObstacle` plus an obstacle capability ID | NOT_VERIFIED |
| Leftover-move bonus | Engine end-of-level leftover-move conversion option | NOT_VERIFIED; whether we enable it is a G07 economy decision |
| Timer lose | Engine has a time-loss outcome, but Timed mode stays OFF | Not adopted |
| Random special direction | Engine-owned deterministic, seeded special creation | Not adopted from reference |

Final move counts, goal counts and star thresholds for L1-L4 come from Factory authoring and solver runs (FRR-G03-006/007). No numbers are proposed here, so that nobody treats unsolved values as approved.

## 6. Acceptance status for FRR-G03-001

| Acceptance clause (TASKS.md) | Status | Evidence / reason |
| --- | --- | --- |
| Review reference L1-L3 without copying protected C#, scenes or assets | IMPLEMENTED_PARTIAL | This document; `tools/check_design_docs.py` scans it for pasted C#/scene YAML; independent QA pending |
| Version/commit identification | IMPLEMENTED_PARTIAL | Section 2 pins the reference commit; our base `980e50e` |
| No divergence from engine rules | IMPLEMENTED_PARTIAL | Section 4/5 add no rule; final check needs the frozen Engine (ENG-M24) |
| Matching Level Factory schema where applicable | BLOCKED | Needs LFX-M14 PASS schema |
| Title-specific smoke/regression in Unity 6.6, positive/negative tests | BLOCKED | No game Unity project until G00 (ENG-M24, LFX-M14, VUF-M11) |
| Drive-linked audit proof | NOT_VERIFIED | Evidence location under the Claude-only workflow is for the Master/owner to confirm |

The checkbox must stay `[ ]` until every clause above is met by real evidence and an independent reviewer.
