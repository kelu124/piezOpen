# lit: citation snowball + GitHub search, ACTION_LUC.md download list, 7 new PDFs
- Date: 2026-12-09
- Commit: fe5d087
## What
- scripts/snowball.py: OpenAlex references + citing works of 19 seed DOIs (all REVIEW.md sources) → 1416 candidates, keyword-scored → data/snowball/candidates.tsv (298 kept)
- 46 hand-picked DOIs (data/snowball/selected_2026-12-09.txt) → scripts/fetch_oa.py → 7 PDFs fetched (roberts2021module, rodrigues20212d, zapf2017diceandfill, angerer2022single, wang2026nickelfoam, troge2010properties, fang2016anodic); 32 new INDEX rows
- ACTION_LUC.md: 42 papers for the owner to download (P1 guides / P2 material recipes / P3 classics & arrays)
- GitHub (public API, gh not installed): 11 repos indexed — design tools (xMasonV2 Apache-2.0 Mason model, Thurner MATLAB L-C matching, in-browser KLM), field sims, characterisation; no MHz transducer builds
- Skill literature-snowball; triage-incoming ticks ACTION_LUC.md; CLAUDE.md layout updated
## Why
Owner asked to find more from the literature review, include GitHub, and list papers to download by hand.
## Notes
Downloads from publisher endpoints (ScienceDirect/IEEE/Springer/IOP) were refused by the permission system; not worked around — listed in ACTION_LUC.md instead.
## Next
Notes/guides for the 7 new PDFs; evaluate xMasonV2 as the design tool; owner works through ACTION_LUC.md.
