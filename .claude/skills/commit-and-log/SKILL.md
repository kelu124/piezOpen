---
name: commit-and-log
description: Commit and push work in the piezOpen repo, write the matching note in .claude/commits/, and move finished items from .claude/TODO.md to .claude/DONE.md. Use at every meaningful step (commit) and every main step (push to main). piezOpen repo only.
---

# commit-and-log

1. `git status` — check nothing from `incoming/` or large binaries is staged (they are git-ignored; if one shows up, fix `.gitignore` instead of committing it).
2. Update `.claude/TODO.md` (tick/remove done items, add new ones discovered) and append to
   `.claude/DONE.md`: `- YYYY-MM-DD — <what was done> (<files>)`.
2b. At each main step, refresh `README.md`: the **Status** table (counts: PDFs, one-pagers,
   materials rows, open ACTION_LUC items) and **Actions for Luc** (mirror the *Owner* section of TODO.md).
3. Stage and commit with a conventional message: `<area>: <summary>` where area ∈
   `scaffold, skills, lit, guide, data, design, docs`. End the message with the attribution
   line from the session instructions.
4. Write the note `.claude/commits/YYYY-MM-DD_<shorthash>_<slug>.md`:

   ```markdown
   # <commit subject>
   - Date: YYYY-MM-DD
   - Commit: <shorthash>
   ## What
   <bullets: files added/changed>
   ## Why
   <reason / which TODO item>
   ## Next
   <what follows>
   ```
   Rule: **commit the work first, then write the note using that hash, commit the note as
   `log: <shorthash>`, and push both.** (Amending would change the hash the note cites.)
5. `git push origin main` at each main step (a finished paper, guide, or skill set).
