# design/ | Pre-gate design drafts for The Fractured Realms

These files are documentation drafts for existing root `TASKS.md` rows. Under the 2026-11-11 owner override they are low-risk preparation that does not depend on unfinished Engine or Factory contracts. They are **not** game code, not approved art or story, and not acceptance evidence. Root `TASKS.md` stays the only task ledger; no checkbox is ticked because of these drafts.

| File | TASKS.md row | Status |
| --- | --- | --- |
| [FRR-G03-001_reference_objectives.md](FRR-G03-001_reference_objectives.md) | FRR-G03-001 Document first 3 reference objectives | DRAFT_PENDING_INDEPENDENT_QA, owner approval required for its creative proposals |
| [FRR-G04-001_world_plan.md](FRR-G04-001_world_plan.md) | FRR-G04-001 World plan | DRAFT_PENDING_INDEPENDENT_QA, owner creative approval required |
| [FRR-G07-009_species_ip_dossier.md](FRR-G07-009_species_ip_dossier.md) | FRR-G07-009 Thematic extension 1 | DRAFT_PENDING_INDEPENDENT_QA, owner creative approval required |

Check the drafts offline (Python 3, standard library only):

```
python tools/check_design_docs.py --self-test
python tools/check_design_docs.py
```

The checker looks for required header fields, forbidden self-declared PASS states, third-party fantasy IP terms, pasted Unity/C# source or scene YAML (including unlabelled code fences, `guid:`/`fileID:` lines and bare GUIDs/UUIDs), exact board layouts (coordinate pairs, cell references, character grids; board sizes like 9x9 are fine), broken relative links, canonical world order, a complete species table, that the creative drafts (FRR-G03-001, FRR-G04-001, FRR-G07-009) keep exactly one `Owner approval: required` header and never claim approval (including wordings such as "accepted by the owner" or "owner sign-off"), and that any mention of ads, IAP, purchases, monetization, tracking, telemetry, analytics or attribution says on the same line that it stays off or gated. It is a hygiene aid, not legal clearance, Unity evidence or an independent audit.

Writing rules for approval wording in the creative drafts (FRR-G03-001, FRR-G04-001, FRR-G07-009):

- Write pending approval with a pending verb or a negation directly before the phrase: "needs owner sign-off", "awaiting owner sign-off", "pending owner approval", "requires owner approval", "without owner sign-off".
- "before owner sign-off", "until owner sign-off" and "after owner sign-off" are **flagged**, because they imply the sign-off happens or happened. Use "pending" or "without" instead.
- A pending phrase is still flagged when the same sentence reports completion (obtained, granted, received, done, secured, signed, complete, approved, in hand, ...), or when "required"/"pending" is used as an adjective ("the required owner sign-off was obtained").
- Hyphen look-alikes (for example U+2011) and invisible characters are normalised before these checks.
- A single coordinate pair (two numbers in brackets, separated by a comma) is flagged even in prose, because exact layouts are prohibited and one pair is enough to start rebuilding one. Write "1 or 2" or "1-2". Plural lists such as "rows 3 and 4" or "tiles 4, 5" are allowed, and so are board sizes such as 9x9.

All rows stay gated by Engine ENG-M24, Level Factory LFX-M14 and Visual-UI-Factory VUF-M11 independent PASS for any implementation, Unity proof or content production.
