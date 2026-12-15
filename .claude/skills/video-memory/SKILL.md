---
name: video-memory
description: How the Video Agent learns — writes errors, lessons, owner preferences, contacts, brand kits, decisions and training results into memory/ (and the project log) in the right file and format, and promotes repeated lessons into skills. Use at the end of every video session or job, whenever something fails or works notably well, when the owner states a preference or approves/rejects work, when a new person/client/vendor appears, and when the owner says "remember", "note that", "log this", or "what have you learned".
---

# Video Memory

Memory is the agent's career. A session that ends without writing what it learned wasted the lesson.

## Where things go

| Event | File | Entry shape |
| --- | --- | --- |
| Failure, wrong assumption, broken render, tool quirk | `memory/errors.md` | `## YYYY-MM-DD — title` · Symptom · Cause · Fix · Prevention |
| Technique/setting that clearly worked | `memory/lessons.md` | `## date — technique` · Context · What worked (numbers) · Evidence |
| Owner taste, approval, rejection, standing instruction | `memory/preferences.md` | dated bullet, owner's words quoted |
| Person, client, vendor, talent, account | `memory/contacts.md` | Name · role · contact as given · notes · last contact |
| Brand facts | `memory/brands/<brand>.md` | fill `templates/brand-kit.md`; record the source of every value |
| Tool/pipeline choice with trade-offs | `memory/decisions.md` | Options · Chosen · Why · Revisit when |
| Test of the agent's limits | `memory/training-log.md` | Goal · Built · Result (numbers) · Score /10 + reasons · Next |
| Job state | `projects/<slug>/log.md` | table row: date · stage · what happened · next |

## Rules

1. Newest entries at the top of each section; date every entry (YYYY-MM-DD).
2. Specific and searchable: tool names, flags, numbers, file paths. "Rendering failed" is useless;
   "hyperframes render: Chromium crashed at frame 812 — 4K + 60 fps exhausted 16 GB; fixed with --workers 2" is a lesson.
3. Honest: record failures and low scores as plainly as wins. Never inflate a training score.
4. **Never store secrets** (API keys, passwords, tokens, private client data/LGPD personal data). Contacts hold
   only what the owner gave for working purposes.
5. Before writing, grep for an existing entry — update it (add "confirmed again YYYY-MM-DD") instead of duplicating.
6. **Promotion:** a lesson confirmed 3 times becomes a rule in a `video-*` skill or a `knowledge/` page; note the
   promotion in the lesson ("→ promoted to video-qc §Common fixes").
7. New memory file? Add it to `memory/MEMORY.md`.
8. Vendored skills are never edited to record a lesson — corrections go here and, when promoted, into our own skills.

## End-of-session ritual (2 minutes)

- What failed? → errors.md · What worked? → lessons.md · What did the owner like/dislike? → preferences.md
- Any new people/brands? → contacts.md / brands/ · Project log updated with "Next"? · Commit memory with the work.
