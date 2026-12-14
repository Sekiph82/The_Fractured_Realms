# FRR-G04-001 | World plan: six initial worlds (draft for owner review)

Task ID: FRR-G04-001 (root `TASKS.md`, milestone FRR-G04)
Status: `DRAFT_PENDING_INDEPENDENT_QA` (documentation deliverable only; the row stays unchecked)
Owner approval: required. World names, story beats and scenery are creative proposals; the owner can revise them (TASKS.md product thesis). World art approval is FRR-G04-009
Gate: map/chapter implementation, Unity smoke and Factory packs stay BLOCKED by ENG-M24, LFX-M14 and VUF-M11 independent PASS
Author: The Fractured Realms Claude specialist, 2026-12-14. Source base: `Sekiph82/The_Fractured_Realms` `980e50e`.

## Ground rules

- The six world names and their order are the ones in TASKS.md (product thesis and FRR-G04-009). This plan adds scenery and story; it does not rename worlds.
- Each world belongs to one original civilization from the species dossier, [FRR-G07-009](FRR-G07-009_species_ip_dossier.md).
- Structure follows the shared Engine world/chapter/level graph (FRR-G04-002). Chapter boundaries inside a world are set by that contract later, not here. Level ranges follow the FRR-G05 production plan.
- Story is told only through generic Engine progress events (`ProgressAction`, FRR-G04-003) and theme-side presentation. The action names below are **illustrative placeholders**, not Engine IDs.
- Tone: general-audience fantasy. Conflict is solved by repair, mediation and discovery. No combat scenes; boss encounters exist only if the owner opts into the Engine extension (FRR-G07-010).
- Board readability comes first: backdrops stay low-contrast and still behind the board; parallax and ambient motion only outside the board frame; everything static under reduced motion (FRR-G06-006, FRR-G09-003).
- Every piece appears in every world. A world's "featured piece" only steers collect goals and story art.

## Story frame (all worlds)

Long ago the six realms were joined by the **Concord**, a web of light that let the civilizations trade, travel and talk. The **Fracture** split the web. Each realm drifted into isolation and its **Realm Core**, the energy source that fed its link, went dim. The player is the **Mender**, a traveler who can still cross the broken links. In each realm the Mender (1) arrives and learns what broke, (2) helps the local civilization settle a dispute or fear that keeps them from reconnecting, and (3) relights the Realm Core, which reopens the link to the next realm. The finale reconnects all six civilizations.

Per-world beat pattern, mapped to placeholder progress events:

| Beat | When (proposal) | Placeholder progress event |
| --- | --- | --- |
| Arrival | first level of the world | `frr.arrive.<world>` |
| Restore landmark (x2-3) | at chapter completions | `frr.restore.<world>.<landmark>` |
| Alliance | mid-world | `frr.alliance.<world>` |
| Core relit, next link opens | last level of the world | `frr.core.<world>` then unlock of the next world |

## World 1 | Floating Kingdoms

- **Civilization:** Tessari, kite-winged sky dwellers (S1).
- **Levels:** 1-25 (FRR-G05-002). Contains the tutorial levels L1-L4 (FRR-G03).
- **Scenery:** sunrise sky; islands joined by snapped rope-and-sail bridges; sail-roofed towers. Backdrop layers: far cloud sea, mid islands, foreground sail rigging framing the board.
- **Palette direction:** pale gold, sky blue, white sails.
- **Featured piece:** light crystal. **Obstacle introduced:** sealed runes (L4). **Effect showcased:** wind lance (line special skin).
- **Advanced-mechanic candidate:** flying conveyor, only if the Engine supports it (FRR-G06-009).
- **Story beats:** the Mender lands on a drifting island whose bridges have snapped. The Tessari islands have stopped trading because each blames the others for the falling winds. The Mender re-rigs the great sail-bridge so the islands can meet again. The relit Sky Core shows a column of smoke on the horizon: the way to the mountains.
- **Restoration states:** broken bridges, then patched sails, then a full sky-harbor with traffic.

## World 2 | Mountains of Fire

- **Civilization:** Cindral, basalt-shelled vent keepers (S2).
- **Levels:** 26-50 (FRR-G05-003).
- **Scenery:** night-blue volcanic range; columnar basalt halls glowing from inside; slow lava rivers far behind the board.
- **Palette direction:** charcoal, ember orange, deep blue.
- **Featured piece:** fire prism. **Obstacle introduced:** basalt walls. **Effect showcased:** molten pulse (area special skin).
- **Advanced-mechanic candidate:** basalt swirl blockers, Engine permitting.
- **Story beats:** the vents are choking and the Cindral choirs that keep them calm have fallen silent. Two choir halls argue over whose song failed. The Mender opens blocked vents so both choirs can sing one shared chord. The relit Ember Core melts a path down to the green valley.
- **Restoration states:** cold dark halls, then single glowing vents, then a ringing, lit mountain.

## World 3 | Living Forest

- **Civilization:** Lumivar, glowing fungal colony-folk (S3).
- **Levels:** 51-75 (FRR-G05-004).
- **Scenery:** twilight undergrowth; giant root arches; glowing caps lighting moss paths. No walking or talking trees.
- **Palette direction:** moss green, bioluminescent teal, warm amber spores.
- **Featured piece:** root rune. **Obstacle introduced:** spectral vines (spreader). **Effect showcased:** prism nova (color special skin).
- **Advanced-mechanic candidate:** spreading blocker variants, Engine permitting.
- **Story beats:** pale vines are strangling the root network that lets the Lumivar colonies share memories. Young colonies want to cut the network; elder colonies want to keep it. The Mender clears the vines so the colonies can share again and agree. The relit Root Core sends light down the roots to the sea.
- **Restoration states:** dark forest, then glowing paths, then a full lantern canopy.

## World 4 | Crystal Seas

- **Civilization:** Halyth, translucent reef singers (S4).
- **Levels:** 76-100 (FRR-G05-005).
- **Scenery:** shallow turquoise sea; crystal reef spires breaking the surface; light refraction kept outside the board frame.
- **Palette direction:** turquoise, glass white, coral pink.
- **Featured piece:** aqua orb. **Obstacle introduced:** crystal armor (multi-layer). **Effect showcased:** crystal resonance (combo skin).
- **Advanced-mechanic candidate:** crystal cocoons, Engine permitting.
- **Story beats:** the reef spires have clouded over and the Halyth can no longer hear each other's chimes across the water. A spire city refuses to share its clear crystal. The Mender polishes the spires so every city hears the others and shares the clear crystal. The relit Tide Core shines down into a sinkhole: the way to the depths.
- **Restoration states:** clouded spires, then single singing spires, then a chiming, sparkling reef.

## World 5 | Echoing Depths

- **Civilization:** Murmel, echo-mapping burrowers (S5).
- **Levels:** 101-125, backlog (FRR-G05-006, released only after independent audit).
- **Scenery:** vast cavern lit by glowing mineral veins; spiral acoustic chambers; echo rings shown as soft visual pulses.
- **Palette direction:** indigo, violet, mineral silver.
- **Featured piece:** echo shard. **Obstacle introduced:** none from the thesis list; candidate is a rune-countdown blocker, Engine permitting. **Effect showcased:** echo ring (cosmetic only).
- **Advanced-mechanic candidate:** rift portals, Engine permitting.
- **Story beats:** collapsed tunnels have split the Murmel warrens, and each side's echo maps no longer match. The Mender reopens the tunnels and the two maps are joined into one. The relit Echo Core opens a long tunnel up into hot sand.
- **Restoration states:** silent dark cavern, then lit veins, then a ringing, mapped cavern.

## World 6 | Endless Dunes

- **Civilization:** Tamsu, glass-shelled caravan nomads (S6).
- **Levels:** 126-150, backlog (FRR-G05-006).
- **Scenery:** dusk desert; sand-sail caravans; fused sand-glass domes; star field coming out.
- **Palette direction:** dusk violet, sand ochre, glass green.
- **Featured piece:** dusk sigil. **Obstacle introduced:** sand locks. **Effect showcased:** dune sweep (cosmetic only).
- **Advanced-mechanic candidate:** relic exits, Engine permitting.
- **Story beats:** the shifting dunes have buried the waystones the Tamsu caravans steer by, so caravans no longer meet. The Mender digs out the waystones and the caravans gather at a single oasis. The relit Dune Core completes the Concord, and all six civilizations meet in a closing celebration.
- **Restoration states:** buried waystones, then a lit caravan route, then a full oasis gathering.

## Open items (not decided here)

| Item | Owner of the decision | Status |
| --- | --- | --- |
| Final world names, story text, character naming | Owner | Proposal only |
| Chapter count and size per world | Engine world/chapter contract (FRR-G04-002) | BLOCKED by ENG-M24 |
| Real `ProgressAction` IDs | Engine contract (FRR-G04-003) | BLOCKED by ENG-M24 |
| Which advanced mechanics exist | Engine capabilities (FRR-G06-009) | BLOCKED by ENG-M24 |
| World art and transformation scene states | VUF catalog; world art requires owner approval (FRR-G04-009, FRR-G01) | BLOCKED by VUF-M11 and pending owner approval |
| English/Turkish text | FRR-G04-007, FRR-G09-002 | Not started |

## Acceptance status for FRR-G04-001

| Acceptance clause (TASKS.md) | Status | Evidence / reason |
| --- | --- | --- |
| Define 6 initial worlds with names, distinct scenery and story beats | IMPLEMENTED_PARTIAL | This draft; `tools/check_design_docs.py` checks the six worlds and their canonical order; creative content pending owner approval; independent QA pending |
| Version/commit identification | IMPLEMENTED_PARTIAL | Source base `980e50e`; Engine/Factory versions cannot be pinned before their gates |
| No divergence from engine rules | IMPLEMENTED_PARTIAL | Plan adds no rules; every mechanic is "Engine permitting" |
| Matching Level Factory schema where applicable | BLOCKED | Needs LFX-M14 PASS |
| Title-specific smoke/regression in Unity 6.6, positive/negative tests | BLOCKED | No game Unity project until G00 gates pass |
| Drive-linked audit proof | NOT_VERIFIED | Evidence location under the Claude-only workflow is for the Master/owner to decide |
