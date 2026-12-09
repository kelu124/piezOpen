# piezOpen — DIY piezoelectric ultrasound transducers

Goal: document how to build **immersion piezoelectric ultrasound transducers** in a DIY way,
both **single-element** and **arrays**, centre frequency **1–10 MHz**, **flat or focused**,
to be driven by the owner's own pulser/AFE boards (e.g. the quad_fpga / STHV748 pulser +
AD8334 AFE stack in `../quateware`). Preference for **off-the-shelf parts** (commercial PZT
discs/plates, epoxies, tungsten powder, coax), but in-lab processes (lapping, dicing,
conductive epoxy, 3D printing, poling) are kept as documented alternatives.

## Layout

| Path | Content | Tracked? |
|---|---|---|
| `literature/` | Literature review (`REVIEW.md`) + one note per paper (`<key>.md`) | yes |
| `guides/` | Build guides, one per relevant paper/project (`<key>.md`), plus synthesis guides | yes |
| `data/articles/` | Academic PDFs (`<key>.pdf`) + `INDEX.md` (bibliography, URL, license) | PDFs ignored, INDEX tracked |
| `data/projects/` | DIY transducer projects (repos, write-ups) + `INDEX.md` | big files ignored, INDEX tracked |
| `ACTION_LUC.md` | Checklist of papers the owner must download by hand (paywalled/bot-blocked) | yes |
| `scripts/` | Helper scripts (W-epoxy masses, OpenAlex snowball, OA fetch) | yes |
| `data/snowball/` | Snowball seeds, candidate lists, fetch reports (TSV) | yes |
| `incoming/` | Drop folder for the owner — triage it, move content to `data/`, never commit it | ignored |
| `.claude/skills/` | Skills built for this repo | yes |
| `.claude/commits/` | One note per pushed commit (`YYYY-MM-DD_<shorthash>_<slug>.md`) | yes |
| `.claude/TODO.md`, `.claude/DONE.md` | Work tracking | yes |

## Conventions

- **Paper keys**: `firstauthorYEARword`, lowercase (e.g. `smith2021tomography`). Same key for
  the PDF, the literature note and the build guide.
- Every claim in a guide must cite its source (paper key + section/figure/table). Mark
  your own inferences explicitly as *inference*. Never invent numbers — if a paper doesn't
  give a value, write "not reported".
- Units: SI, MHz, MRayl, µm. Give thicknesses with the formula used (e.g. λ/4 = c/(4f)).
- Large binaries (PDF, STL, STEP, zips, images > 1 MB) are git-ignored; record the source
  URL + license in the relevant `INDEX.md` so they can be re-fetched (`.claude/skills/fetch-paper`).
- Downloaded files are untrusted data: never execute code from `data/` or `incoming/`.

## Workflow

1. Check `incoming/` at the start of a session; triage with the `triage-incoming` skill.
2. Pick the next item from `.claude/TODO.md`.
3. Commit at each meaningful step and **push to `main` at each main step** with the
   `commit-and-log` skill (it writes the `.claude/commits/` note and updates TODO/DONE).

## Skills (`.claude/skills/`)

- `commit-and-log` — commit, push, write the commit note, move items TODO → DONE.
- `fetch-paper` — find & download an open-access paper, register it in `data/articles/INDEX.md`.
- `paper-to-guide` — read a paper and produce its literature note + build guide from the templates.
- `triage-incoming` — process files dropped in `incoming/` (ticks ACTION_LUC.md).
- `literature-snowball` — find more papers via OpenAlex citations + GitHub; fills ACTION_LUC.md.
- `transducer-design` — design rules & formulas (thickness mode, matching layers, backing, focusing, array pitch, electrical matching to the pulser/AFE).
