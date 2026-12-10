---
name: literature-snowball
description: Expand the piezOpen literature base by citation snowballing (references + citing works via OpenAlex) from the papers already reviewed, auto-fetch open-access PDFs, and put everything that can't be fetched into ACTION_LUC.md for the owner to download. Also covers the GitHub search for related repos. Use when asked to "find more" papers or sources. piezOpen repo only.
---

# literature-snowball

1. **Seeds**: DOIs of every source in `literature/REVIEW.md` → `data/snowball/seeds.txt` (add new ones).
   *Targeted alternative*: `python3 -I scripts/oa_search.py <known_dois.txt> <queries.txt>` — OpenAlex keyword search, skips known DOIs (queries kept in `data/snowball/queries_<date>.txt`).
2. **Snowball**: `python3 scripts/snowball.py data/snowball/seeds.txt data/snowball/candidates.tsv --min-score 6`
   (anonymous OpenAlex; ~5 min for 20 seeds; huge seeds like review papers may hit a 401 on cursor paging — harmless).
   The keyword score is noisy (it likes high-frequency/composite papers): **hand-pick** in-band (1–10 MHz),
   DIY-relevant, passive-material and array papers → `data/snowball/selected_<date>.txt`.
3. **Fetch**: `python3 scripts/fetch_oa.py data/snowball/selected_<date>.txt <fresh scratch dir> data/snowball/fetch_report_<date>.tsv`.
   Verify title on page 1 (`pdftotext -l 1`), move PDFs to `data/articles/<key>.pdf`. MDPI: use
   `https://www.mdpi.com/<issn>/<vol>/<issue>/<article>/pdf`. Semantic Scholar `openAccessPdf` gives alternatives.
   Publisher endpoints (ScienceDirect, IEEE, Springer, IOP, PMC) may be refused by the permission system or
   by bot checks — **don't work around it**: list them in ACTION_LUC.md.
4. **Register** every selected paper in `data/articles/INDEX.md` (fetched or "not fetched — see ACTION_LUC.md").
5. **ACTION_LUC.md** (repo root): checklist P1 (feeds a guide) / P2 (material recipes) / P3 (classics, arrays),
   with key, why, link, access note. Owner drops PDFs in `incoming/` → `triage-incoming` ticks the box.
6. **GitHub**: `gh` is not installed; use `https://api.github.com/search/repositories?q=...` (anonymous:
   ~10 searches/min — sleep between calls) and raw READMEs from `raw.githubusercontent.com`. Record useful repos
   in `data/projects/INDEX.md`. Finding (2026-12): GitHub has design/simulation tools, no MHz transducer builds.
7. Commit with `commit-and-log`.
