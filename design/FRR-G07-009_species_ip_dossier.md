# FRR-G07-009 | Original species lexicon and IP design dossier (draft)

Task ID: FRR-G07-009 "Thematic extension 1" (root `TASKS.md`, milestone FRR-G07)
Status: `DRAFT_PENDING_INDEPENDENT_QA` (design dossier only; the row stays unchecked)
Owner approval: required for species names, look and lore (creative). Legal clearance is FRR-G11-001, not this document
Gate: acceptance requires "integration only via shared engine extension/progress events and negative regression evidence", which stays BLOCKED by ENG-M24, LFX-M14 and VUF-M11 independent PASS
Author: The Fractured Realms Claude specialist, 2026-12-14. Source base: `Sekiph82/The_Fractured_Realms` `980e50e`.

## 1. Design intent

TASKS.md requires "entirely original races, no Tolkien-derived images", "original non-human civilizations" and a non-graphic, general-audience tone. This dossier proposes six original civilizations, one per world in [the world plan](FRR-G04-001_world_plan.md), and records how originality was checked.

Design principles used for every species:

1. **Non-human body plan.** None is a human with a twist (ears, beards, height, skin color). Each is built from a natural model that is not a common fantasy-race template: kites and sails, tortoise and beetle shells, fungal colonies, jellyfish, burrowing mammals, glass-shelled crustaceans.
2. **Culture tied to the realm's Core.** Each civilization tends its realm's energy source in a way that fits its body (song, light, chimes, echoes, navigation).
3. **Kind, not monstrous.** No species is evil. Each world's problem is a misunderstanding or a broken link, solved by mediation (product thesis: "mediate alliances and rebuild civilization links").
4. **Readable silhouettes at small sizes.** Each body plan must read as a 64 px icon and must not look like a game piece, so the board stays clear (FRR-G01-002).
5. **Names easy to say in English and Turkish.** Two or three syllables, no apostrophes, no letters missing from the Turkish alphabet (q, w, x).

## 2. Lexicon

| ID | Name (proposal) | World | Body plan | Architecture | Role in the Core | Temperament |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | Tessari | Floating Kingdoms | Light, hollow-framed gliders with kite-shaped sail membranes patterned in tessellated panels; change sail colors to talk | Sail-roofed towers on floating islands, joined by rope-and-sail bridges | Tune the winds that keep the islands aloft | Curious traders, quick to take offense, quick to forgive |
| S2 | Cindral | Mountains of Fire | Slow, six-legged beings with hexagonal basalt shells that glow from inside; hum through shell vents | Columnar basalt halls carved around warm vents | Sing in choirs to keep the vents calm | Patient, proud of their halls, love harmony |
| S3 | Lumivar | Living Forest | Colonies of small glowing caps joined by a shared root mat; a "person" is one colony that can split and merge | Grown root lattices and lantern canopies | Share memories through the root network that feeds the Root Core | Thoughtful, slow to decide, warm once trusted |
| S4 | Halyth | Crystal Seas | Translucent bell-bodied swimmers with ribbon fins; colors show through their bodies | Crystal reef spire cities, half above water | Chime across the sea to keep the Tide Core in tune | Gentle, private, love music |
| S5 | Murmel | Echoing Depths | Small, round, soft-furred burrowers with large ear-fans and glowing whisker tips | Spiral acoustic chambers and echo-mapped tunnels | Map the depths by echo; the Echo Core is their shared map | Shy, playful, great memory |
| S6 | Tamsu | Endless Dunes | Wide, low, glass-shelled walkers on eight jointed legs; shells cast colored light at dusk | Fused sand-glass domes; sand-sail caravans | Steer caravans by waystones lit by the Dune Core | Generous hosts, cautious with strangers |

The player character, the **Mender**, has no fixed species in this draft. Their look is an owner creative decision (FRR-G01-001).

## 3. Shared vocabulary (proposal)

| Term | Meaning | Use in game |
| --- | --- | --- |
| Concord | The web of light that once linked the realms | Story frame, map links between worlds |
| Fracture | The event that broke the Concord | Title, intro |
| Realm Core | One energy source per realm | World completion |
| Mender | The player | Dialogue, tutorial |
| Link | The connection between two neighboring realms | World unlock |

All terms are plain English words or the coined species names above. No invented language or script is proposed; any future invented script needs its own originality review.

## 4. Originality and IP screening

What was done (2026-12-14):

| Step | Result | Status |
| --- | --- | --- |
| Automated screen: `python tools/check_design_docs.py` scans every `design/*.md` file, whole-word and case-insensitive, against a blocklist of Tolkien-legendarium and other well-known fantasy/game franchise terms kept in the script | 0 hits when the command is run on this directory (it prints `0 violations`; rerun it to reproduce) | Done; a screening aid, not exhaustive |
| Template check: no species uses the familiar fantasy-race templates (immortal forest archers, bearded underground smiths, brutish green warriors, small pastoral folk, walking tree shepherds, fire demons) | Body plans in section 2 avoid all of them | Done by the author; needs independent QA |
| Name check against well-known franchises, from the author's general knowledge | No known collision found for the six species names or "Mender". Known overlap: "Concord" was the title of a 2024 Sony Interactive Entertainment video game. Low risk as an in-world term, but it is listed for trademark review before any use in store metadata or marketing | NOT a legal search; "Concord" flagged for FRR-G11-001 |
| Trademark/registry search for names used in store metadata or marketing, starting with "Concord" | Not done | NOT_VERIFIED; owner/legal, FRR-G11-001 |
| Turkish meaning/pronunciation review of the names | Not done | NOT_VERIFIED; FRR-G09-002 |
| Visual originality of species art | No art exists yet; art comes only from the VUF approved catalog. Use requires owner approval | BLOCKED by VUF-M11, IMG-V3 rows, FRR-G01-009 |

Names that were considered and dropped during drafting because they are close to existing IP or to a recent game title are not listed here, so the drafts stay free of those terms; the blocklist in the script covers the main ones.

## 5. How the species reach the game (later, not now)

- Species appear only as presentation: map scenes, chapter reveals, collection album pages, dialogue portraits. They never add match rules.
- Story moments are triggered by generic Engine progress events (FRR-G04-003, FRR-G07-006). Alliance/realm reveals and the optional boss goal are FRR-G07-010.
- Required negative regression later: species and story events must never grant extra rewards, change board state, or block input when skipped or failed (FRR-G02-007, FRR-G06-007).

## 6. Acceptance status for FRR-G07-009

| Acceptance clause (TASKS.md) | Status | Evidence / reason |
| --- | --- | --- |
| Deliverable: original species lexicon, anatomy, architecture and legal/IP design dossier | IMPLEMENTED_PARTIAL | This draft; automated screen in `tools/check_design_docs.py`; creative content pending owner approval; trademark search and independent QA pending |
| Integration only via shared engine extension/progress events | BLOCKED | Needs the frozen Engine contract (ENG-M24) and a game Unity project (G00) |
| Negative regression evidence | BLOCKED | No runtime integration exists yet |
