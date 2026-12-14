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

Approval wording in the creative drafts (FRR-G03-001, FRR-G04-001, FRR-G07-009) uses an **allow-list**, and the check fails closed:

- Text is normalised first: curly quotes become straight quotes; hyphen and dash look-alikes (including the em dash), non-breaking spaces and invisible characters are normalised or removed.
- Each line is split into clauses at `.`, `;`, `!` or `?` followed by a space. Colons and commas do **not** end a clause.
- A clause is checked when it mentions the owner together with an approval word: approval/approve, sign-off/signoff/signed, greenlight, ok/okay, endorse, ratify, accept, sanction, agree, bless, cleared, confirm, consent, authorise or permission, in any order.
- Such a clause passes only if every owner word and every approval word sits inside one of these templates:
  - `needs | need | awaiting | awaits | pending | requires | require | required | without` + optional `the`/`a` + `owner approval | owner sign-off | owner's approval | owner's sign-off`. Free text may follow, for example "for the store listing" or "before M5". After a determiner ("the required owner sign-off"), "pending" and "required" are adjectives and do not count as a template.
  - `owner approval | owner sign-off` + `is | remains | stays` + optional `still` + `required | needed | pending | outstanding`.
  - The header form `Owner approval: required`.
- The clause must also contain no negation, completion or affirmation token anywhere: no, none, nothing, nobody, neither, nor, no longer / no-longer, not and cannot, n't (also written with a backtick or acute accent, which are normalised to an apostrophe), the apostrophe-less forms dont, doesnt, didnt, isnt, arent, wasnt, werent, wont, cant, couldnt, shouldnt, wouldnt, hasnt, havent, hadnt, neednt, mustnt, never, done, yes, ok/okay, a check mark, satisfied, met, waived, resolved, fulfilled, lifted, closed, settled, passed, granted, obtained, received, given, gave, secured, signed, complete(d), approved, accepted, in place, in hand, on file, have/has/had, got, cleared, confirmed, finalised, achieved, recorded or greenlit.
- Everything else is flagged. That includes "before/until/after owner sign-off" and "not yet owner-approved". Write "pending owner approval", "requires owner approval" or "without owner sign-off" instead.
- The header rule stays: exactly one `Owner approval: required` header, with no claim words on that line.
- A single coordinate pair (two numbers in brackets, separated by a comma) is flagged even in prose, because exact layouts are prohibited and one pair is enough to start rebuilding one. Write "1 or 2" or "1-2". Plural lists such as "rows 3 and 4" or "tiles 4, 5" are allowed, and so are board sizes such as 9x9.

Known limits (documented rather than chased further): **any negation or completion token in the clause fails it** (for example no, none, nothing, no longer, not, cannot, n't, didnt, never, satisfied, met, waived, resolved, fulfilled, lifted, closed, settled, passed, cleared), so a pending template only passes in a clause with no such word. "without" is a pending template, not a negation. The negation and completion lists are **deny-lists and are not exhaustive**: words such as "verified", "finished", "expired" or "formerly/previously pending" can still slip through, and that is a documented limit, not a guarantee. This also flags harmless sentences such as "does not need owner approval yet", which is intended. The approval rule only covers the three creative drafts. It does not catch approval credited to someone named instead of "owner", paraphrases that use none of the listed words, or a claim split across two sentences ("Owner sign-off: pending. Update: obtained."). The IP blocklist is not exhaustive. None of these checks replace independent QA, legal clearance or Unity evidence.

All rows stay gated by Engine ENG-M24, Level Factory LFX-M14 and Visual-UI-Factory VUF-M11 independent PASS for any implementation, Unity proof or content production.
