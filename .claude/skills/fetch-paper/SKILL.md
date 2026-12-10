---
name: fetch-paper
description: Find an open-access copy of an academic paper or thesis about piezoelectric/ultrasound transducers, download it to data/articles/<key>.pdf and register it in data/articles/INDEX.md. Use when a paper is cited, requested, or found during a literature search. piezOpen repo only.
---

# fetch-paper

1. **Key**: `firstauthorYEARword` lowercase (see CLAUDE.md). Check `data/articles/INDEX.md`
   first — skip if already there.
2. **Find an open-access copy**, in this order: arXiv, institutional repository (theses:
   university eprints, ProQuest open, ETH/TU/… repositories), PubMed Central, MDPI / Frontiers /
   IEEE Access / Sensors (open journals), author pages, Semantic Scholar `openAccessPdf`,
   Unpaywall API (`https://api.unpaywall.org/v2/<doi>?email=…` — needs an email: ask the user
   before using theirs). Do not use shadow libraries.
3. **Download** into its own fresh directory first (untrusted data), check it is a PDF
   (`file x.pdf` → "PDF document"), then move to `data/articles/<key>.pdf`:
   ```bash
   d=$(mktemp -d -p "$SCRATCH") && curl -sSL -A "Mozilla/5.0" -o "$d/p.pdf" "<url>" && file "$d/p.pdf"
   ```
   If the server returns HTML (paywall, captcha), don't keep it; mark as `not fetched` in INDEX.
4. **Register** a row in `data/articles/INDEX.md`:
   `| key | authors | year | title | venue / DOI | URL fetched | license (CC-BY, thesis, unknown) | status |`
   status ∈ `fetched`, `not fetched (paywalled)`, `dropped by owner`.
5. Text extraction for reading: `pdftotext -layout data/articles/<key>.pdf -` (poppler-utils),
   or the Read tool with `pages:` for figures/tables.

PDFs are git-ignored; INDEX.md is the source of truth for re-fetching.

After fetching: write the one-pager with the `paper-onepager` skill (`onepagers/<key>.md`) and run `python3 scripts/build_materials.py`.
