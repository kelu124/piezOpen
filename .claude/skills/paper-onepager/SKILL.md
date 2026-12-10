---
name: paper-onepager
description: Write the one-page "transducer-making intel" summary onepagers/<key>.md for a paper/thesis in data/articles/, and feed its materials into materials.md. Use for EVERY article that lands in data/articles (after fetch-paper or triage-incoming), and when the SessionStart hook reports missing one-pagers. piezOpen repo only.
---

# paper-onepager

Goal: one page (≤ ~70 lines) that lets someone **build a better transducer** from this paper,
without re-reading it. Facts only, each with a locator (§, Fig., Table, page). Never invent numbers
("not reported"); mark your own reasoning *inference*.

1. Read the PDF (`pdftotext -layout data/articles/<key>.pdf -` or the Read tool with `pages`). Theses:
   focus on fabrication, materials, measurement chapters.
2. Write `onepagers/<key>.md` from `template.md` (this folder). Drop sections that don't apply
   rather than writing "n/a" everywhere — but keep **Materials** (even if empty: "none reported").
3. **Materials table** is machine-read by `scripts/build_materials.py` → `materials.md`.
   Keep its exact header; one row per material; `category` must be one of:
   `piezo`, `epoxy-adhesive`, `conductive`, `silicone-encapsulant`, `backing`, `matching`, `lens`,
   `filler-powder`, `housing-3dprint`, `cable-connector`, `other`.
   No `|` inside cells (write "abs Z" not "|Z|").
4. **Tag it** in `data/articles/tags.json` following `tags.md` (this folder) — controlled vocabulary in
   `data/articles/tags_vocab.json`; run `python3 scripts/build_tags.py` (validates, rewrites `TAGS.md`).
5. Run `python3 scripts/build_materials.py` and commit both (`commit-and-log`, area `lit`).

The SessionStart hook (`scripts/check_onepagers.sh`, wired in `.claude/settings.json`) lists PDFs
in `data/articles/` that have no one-pager yet.
