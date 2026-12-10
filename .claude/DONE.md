# DONE

- 2026-12-09 — Repo scaffold: CLAUDE.md, .gitignore (incoming/, large files), folder layout, TODO/DONE.
- 2026-12-09 — Skills: commit-and-log, fetch-paper, paper-to-guide, triage-incoming, transducer-design; data INDEX files; README.
- 2026-12-09 — open-UST (Roberts 2023): fetched arXiv PDF, cloned repo, literature note, build guide, scripts/tungsten_epoxy.py (replaces missing Matlab helper).
- 2026-12-09 — Single-element literature search: 11 PDFs fetched + 8 not-fetched registered in data/articles/INDEX.md.
- 2026-12-09 — sunol2018immersion: literature note + build guide (2 MHz air-backed disc).
- 2026-12-09 — leaoneto2021superresolution: note + guide (3 MHz, 3D-printed case, core-shell lens; Table I inconsistencies flagged).
- 2026-12-09 — kim2023rapid: note + guide incl. rescaling table to 1–5 MHz.
- 2026-12-09 — stevenson2025fresnel: note + guide (mSLA StrongX Fresnel lens; resin acoustic table; imaging variant).
- 2026-12-09 — Array + DIY projects search: 9 array PDFs fetched, 5 blocked registered; 15 projects indexed (no hobbyist MHz transducer build found).
- 2026-12-09 — lee2022fpcb: note + guide (flex PCB = interconnect + ground + λ/4 matching; stock flex ≈ λ/4 at 3–5 MHz).
- 2026-12-09 — literature/REVIEW.md (comparison table of 16 sources, cross-cutting findings, gaps) + guides/SINGLE_ELEMENT.md (combined off-the-shelf recipe, frequency/part table, 3.5 MHz recommendation).
- 2026-12-09 — Snowball (OpenAlex refs+citations of 19 seeds → 1416 candidates → 46 selected): 7 PDFs fetched incl. roberts2021module; 32 INDEX rows; ACTION_LUC.md (42 papers to download by hand); GitHub search → 11 repos (xMasonV2 design tool); scripts/snowball.py, scripts/fetch_oa.py; skill literature-snowball.
- 2026-12-10 — Literature round 2: targeted OpenAlex keyword search (scripts/oa_search.py, 19 queries), 15 papers selected, 8 PDFs fetched, 7 added to ACTION_LUC.md (data/snowball/*_2026-12-10.*, data/articles/INDEX.md, ACTION_LUC.md)
- 2026-12-10 — Literature round 3: 10 more OpenAlex queries, 12 papers selected, 7 PDFs fetched, 5 added to ACTION_LUC.md (data/snowball/*_2026-12-10b.*, INDEX.md, ACTION_LUC.md)
- 2026-12-10 — Triaged incoming/ (2 PDFs from the owner): le2025fabrication, poorman2016opensource → data/articles/, INDEX + ACTION_LUC ticked
- 2026-12-10 — Triaged incoming/ (6 files): casavant2026accessible (the owner's reference thesis), roberts2019flexuct, hu2022affordable, mitra2024pcb, eames2008sonicwindow; duplicate of le2025fabrication deleted; javid2024modular added to ACTION_LUC
- 2026-12-10 — One-pager per article: paper-onepager skill + template, 52 onepagers/*.md (7 parallel agents + casavant by hand), materials.md (413 rows) via scripts/build_materials.py, SessionStart hook (scripts/check_onepagers.sh in .claude/settings.json), git pre-commit/pre-push guards against PDFs/binaries (scripts/git-hooks, core.hooksPath), owner TODO to contact Casavant; triaged wilson2024local + yddal2014opensource
- 2026-12-10 — README.md rewritten: status table, where to start, actions for Luc (mirrors TODO Owner section), next steps, how it works; TODO owner items consolidated (stale drop requests removed); commit-and-log now refreshes README at main steps
