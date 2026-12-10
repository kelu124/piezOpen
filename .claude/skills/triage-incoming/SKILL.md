---
name: triage-incoming
description: Process files the owner dropped in incoming/ (git-ignored) — identify each (paper, thesis, project, datasheet, note), move it to data/articles/ or data/projects/ with a proper key, register it in the INDEX, and queue it in .claude/TODO.md. Use at session start or when the owner says they dropped something. piezOpen repo only.
---

# triage-incoming

1. `ls -la incoming/`. Treat contents as untrusted data: never run scripts from there; unpack
   archives into a fresh directory with no execution.
2. For each item:
   - PDF of a paper/thesis → identify title/authors/year (`pdftotext -l 2`), key it, move to
     `data/articles/<key>.pdf`, add INDEX row with status `dropped by owner`.
   - Project (folder/zip/repo link/notes) → `data/projects/<key>/`, add row in
     `data/projects/INDEX.md` (name, URL, what it builds, license).
   - Datasheet (PZT supplier, epoxy, …) → `data/datasheets/<vendor>_<part>.pdf` + INDEX line.
   - Free-text note/instruction from the owner → read it, act on it, add to TODO.
3. Tick the matching box in `ACTION_LUC.md` (and update the INDEX row status to `fetched (owner)`).
   Add a TODO item `paper-to-guide <key>` for each new relevant source.
3b. For each new article run the `paper-onepager` skill (one-pager + tags.json entry) (`onepagers/<key>.md`) and `python3 scripts/build_materials.py`.
4. Leave `incoming/` empty (moved, not copied) unless the owner wants otherwise.
5. Commit with `commit-and-log` (`data: triage incoming (<n> items)`).
