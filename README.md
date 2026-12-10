# piezOpen

How to build **immersion piezoelectric ultrasound transducers** in a DIY way:
- single elements and arrays;
- centre frequency 1–10 MHz, flat or focused;
- driven by the quad_fpga stack (STHV748 HV pulser, AD8334 VGA, AD9633 ADC);
- off-the-shelf parts preferred, with in-lab processes (lapping, dicing, casting, 3D printing) kept as alternatives.

Every claim here cites a paper key plus a section, figure or table. Our own reasoning is marked *inference*.

## Status (2026-12-10)

| | |
|---|---|
| Articles in hand | **52 PDFs** (local only, never committed) — catalogue in [`data/articles/INDEX.md`](data/articles/INDEX.md) |
| One-pagers | **52 / 52**: one page of transducer-making intel per article in [`onepagers/`](onepagers/) |
| Article tags | [`TAGS.md`](TAGS.md): every article tagged by kind, layout, focus, piezo, band, actions, materials, equipment, **complexity 1–5**, fit with our stack, with a **Doable builds** shortlist |
| Materials tracker | [`materials.md`](materials.md): **413 rows** (piezo, epoxies, conductive pastes, silicones, backing, matching, lenses, fillers, 3D-print resins, cables), each linked to its source |
| Literature notes + build guides | 6 detailed notes in [`literature/`](literature/), 6 guides + the synthesis [`guides/SINGLE_ELEMENT.md`](guides/SINGLE_ELEMENT.md) |
| Literature review | [`literature/REVIEW.md`](literature/REVIEW.md) |
| Papers to download by hand | **47 open / 55** in [`ACTION_LUC.md`](ACTION_LUC.md) |
| DIY projects & tools | 27 entries in [`data/projects/INDEX.md`](data/projects/INDEX.md); no hobbyist MHz transducer builds exist on GitHub, only design and simulation tools |

## Where to start

- **Filter by what you can build:** [`TAGS.md`](TAGS.md) → *Doable builds* lists in-band single-element/array builds that need at most maker-lab tools (complexity ≤ 3).

- **The reference build:** [`onepagers/casavant2026accessible.md`](onepagers/casavant2026accessible.md) covers Casavant's 2026 Penn State thesis, *Development of an Accessible Ultrasound Tomography System*.
  - A 16-element, 1.3 MHz array for about $22 of parts.
  - An APC 850 slab is bonded to a PCB with silver paste and epoxy, diced in place, and sealed in Sylgard 184.
- **Open array, no dicing saw:** [`onepagers/roberts2023openust.md`](onepagers/roberts2023openust.md) and the guide [`guides/roberts2023openust.md`](guides/roberts2023openust.md) (open-UST, UCL).
  - Separate PZT bars and a tungsten-epoxy matching layer and backing.
- **Single element:** [`guides/SINGLE_ELEMENT.md`](guides/SINGLE_ELEMENT.md) has three variants: A air-backed, B tungsten-epoxy-backed, C with a lens. The first build to try is variant B at 3.5 MHz.
- **Focused, cheap:**
  - [`onepagers/hu2022affordable.md`](onepagers/hu2022affordable.md): a pre-focused PZT bowl in a 3D-printed housing, about $80.
  - [`onepagers/stevenson2025fresnel.md`](onepagers/stevenson2025fresnel.md): a printed Fresnel lens on a flat disc.
- **Arrays on flex or PCB:** [`lee2022fpcb`](onepagers/lee2022fpcb.md) (the flex is also the matching layer), [`le2025fabrication`](onepagers/le2025fabrication.md) (bonding elements to a flex without ACF), [`eames2008sonicwindow`](onepagers/eames2008sonicwindow.md) (PZT directly on FR-4).
- **Matching to the pulser and protecting the receiver:** [`rathod2019impedance`](onepagers/rathod2019impedance.md), [`choi2025protection`](onepagers/choi2025protection.md), [`yddal2014opensource`](onepagers/yddal2014opensource.md) (transformer matching).
- **Materials recipes:** [`materials.md`](materials.md), then [`wilson2024local`](onepagers/wilson2024local.md) (a tungsten-epoxy mix that actually cures, and gravity-graded backing) and [`stevenson2024miniaturised`](onepagers/stevenson2024miniaturised.md) (acoustic properties of SLA resins).

## Actions for Luc

Taken from the *Owner* section of [`.claude/TODO.md`](.claude/TODO.md):

- [ ] **Reach out to Taylor S. Casavant** (Penn State, Almekkawy Ultrasound Lab).
  - His future-work plan (§4.1.1) is what the quad_fpga stack already does: FPGA-generated bursts, a high-voltage transmit stage, and multi-channel ADCs synchronised with transmit so all 16 receive elements are read at once.
  - Offer the boards and gateware. They would also fix his transmit-to-receive pickup of about 4 Vpp (§3.1.3).
  - Ask him for the Javid 2024 procedure paper and for C0 and impedance data on his elements.
  - Talking points are in [the one-pager](onepagers/casavant2026accessible.md), under "Fit with our stack".
- [ ] **Download the 47 remaining papers** listed in [`ACTION_LUC.md`](ACTION_LUC.md) and drop them in `incoming/`. Start with P1:
  - `roberts2023phd` (the open-UST thesis, UCL)
  - `javid2024modular` (the procedure Casavant follows)
  - `hu2023protocol`, `kim2014rapid`, `woodacre2018lowcost`, `roberts2022matching`, `mitra2024volumetric`
  - the supplement of `smets2026opensource`

  Then P2 (17 material recipes), P3 (11) and rounds 2–3 (11).
- [ ] **Build and measure** variant B of [`guides/SINGLE_ELEMENT.md`](guides/SINGLE_ELEMENT.md) (3.5 MHz, Ø10–12.7 mm). Feed back an impedance sweep and a pulse-echo trace.
- [ ] **Shopping list** from [`materials.md`](materials.md) once the guides settle. Best-sourced so far:
  - Liqcreate StrongX resin
  - Araldite 2020 with 25 µm Goodfellow tungsten
  - Sylgard 184
  - MG Chemicals 8331 silver epoxy
  - Epo-Tek 301
  - APC 850 plates
- [ ] On any new clone, run `git config core.hooksPath scripts/git-hooks` once to enable the guard that refuses to commit or push PDFs and other binaries.

## Next on Claude's side

- A build guide for `casavant2026accessible`, then `guides/ARRAY.md`. It will compare four array routes: separate bars, a plate diced on flex, flex electrodes under one undiced plate, and commercial elements in a printed holder.
- An electrical-interface note: tuning the elements to the STHV748, T/R protection in front of the AD8334, and cabling.
- A design tool: check whether the open-source xMasonV2 model reproduces open-UST's measured 1.1 kΩ at 1.22 MHz, otherwise write `scripts/klm.py`.
- Build guides for the remaining relevant papers. The full list is in [`.claude/TODO.md`](.claude/TODO.md); finished work is in [`.claude/DONE.md`](.claude/DONE.md).

## How it works

- **Drop files in `incoming/`.** It is git-ignored. Claude files each PDF under `data/articles/<key>.pdf`, ticks it in `ACTION_LUC.md` and writes its one-pager.
- **Whenever a tool call touches articles, one-pagers or tags**, a hook (`scripts/hook_article_check.py`) regenerates `TAGS.md` and flags untagged articles.
- **At the start of each Claude Code session** a hook runs `scripts/check_onepagers.sh`, which lists articles without a one-pager and anything waiting in `incoming/`.
- **Original PDFs never reach GitHub.** `.gitignore` excludes them, and `scripts/git-hooks/pre-commit` and `pre-push` refuse binaries and any file over 1 MB.
- **Scripts in `scripts/`:**
  - `tungsten_epoxy.py`: tungsten-epoxy masses for a given volume and wt %
  - `snowball.py`: citation snowballing through OpenAlex
  - `oa_search.py`: OpenAlex keyword search
  - `fetch_oa.py`: fetches open-access copies
  - `build_materials.py`: rebuilds `materials.md` from the one-pagers
  - `build_tags.py`: validates `data/articles/tags.json`, rebuilds `TAGS.md`
- **Repo skills** in [`.claude/skills/`](.claude/skills/): `triage-incoming`, `fetch-paper`, `paper-onepager`, `paper-to-guide`, `literature-snowball`, `transducer-design`, `commit-and-log`.
- **Commit log:** one note per pushed commit in [`.claude/commits/`](.claude/commits/). Conventions are in [`CLAUDE.md`](CLAUDE.md).

## Layout

```
README.md            this file
ACTION_LUC.md        papers to download by hand (checklist)
materials.md         materials tracker (generated)
TAGS.md              article tags table (generated)
onepagers/<key>.md   one page of build intel per article
literature/          REVIEW.md + detailed notes
guides/              build guides (+ SINGLE_ELEMENT.md synthesis)
data/articles/       INDEX.md (PDFs local only)
data/projects/       INDEX.md of DIY projects and tools
data/snowball/       literature-search seeds, queries, candidates, fetch reports
scripts/             helper scripts + git hooks
incoming/            drop folder (git-ignored)
.claude/             skills, TODO/DONE, commit notes, settings (SessionStart hook)
```
