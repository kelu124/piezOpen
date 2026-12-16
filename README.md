[![Docs license: CC BY-SA 3.0](https://img.shields.io/badge/docs-CC--BY--SA--3.0-lightgrey.svg)](LICENSE)
[![Software license: GPL v3+](https://img.shields.io/badge/software-GPL--3.0--or--later-blue.svg)](scripts/LICENSE)
![GitHub last commit](https://img.shields.io/github/last-commit/kelu124/piezOpen)
[![Documentation](https://img.shields.io/badge/documentation-build%20guides-green.svg)](guides/)
[![Website: un0rick.cc](https://img.shields.io/badge/website-un0rick.cc-green.svg)](https://un0rick.cc)
[![Email: kelu@un0rick.cc](https://img.shields.io/badge/email-kelu%40un0rick.cc-informational.svg)](mailto:kelu@un0rick.cc)
[![un0rick.cc Matrix](https://img.shields.io/badge/un0rick.cc-Matrix-black.svg?logo=matrix)](https://matrix.to/#/!dEbJSiragnEvzVBdUa:matrix.org?via=matrix.org)
[![OSII Matrix](https://img.shields.io/badge/OSII-Matrix-black.svg?logo=matrix)](https://matrix.to/#/#osii-ultrasound:matrix.org)
[![Buy on Tindie](https://img.shields.io/badge/Tindie-store-17aeb9.svg)](https://www.tindie.com/stores/kelu124/)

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
| Articles in hand | **63 PDFs** (local only, never committed) — catalogue in [`data/articles/INDEX.md`](data/articles/INDEX.md) |
| One-pagers | **63 / 63**: one page of transducer-making intel per article in [`onepagers/`](onepagers/) |
| Article tags | [`TAGS.md`](TAGS.md): every article tagged by kind, layout, focus, piezo, band, actions, materials, equipment, **complexity 1–5**, fit with our stack, with a **Doable builds** shortlist |
| Materials tracker | [`materials.md`](materials.md): **502 rows** (piezo, epoxies, conductive pastes, silicones, backing, matching, lenses, fillers, 3D-print resins, cables), each linked to its source |
| Literature notes + build guides | 6 detailed notes in [`literature/`](literature/), 6 guides + the synthesis [`guides/SINGLE_ELEMENT.md`](guides/SINGLE_ELEMENT.md) |
| Literature review | [`literature/REVIEW.md`](literature/REVIEW.md) |
| Papers to download by hand | **48 open / 60** in [`ACTION_LUC.md`](ACTION_LUC.md) |
| DIY projects & tools | 28 entries in [`data/projects/INDEX.md`](data/projects/INDEX.md); no hobbyist MHz transducer builds exist on GitHub, only design and simulation tools |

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
  - His future-work plan (§4.1.1) is what the quad_fpga stack already does: FPGA-generated bursts, a high-voltage transmit stage, and multi-channel ADCs synchronised with transmit.
  - Offer the boards and gateware. They would also fix his transmit-to-receive pickup of about 4 Vpp (§3.1.3).
  - Ask him for the Javid 2024 procedure paper and for C0 and impedance data on his elements.
  - Talking points are in [the one-pager](onepagers/casavant2026accessible.md), under "Fit with our stack".
- [ ] **Get the next papers.** See [What to get next](#what-to-get-next) below. 48 are still open in [`ACTION_LUC.md`](ACTION_LUC.md).
- [ ] **Build and measure** variant B of [`guides/SINGLE_ELEMENT.md`](guides/SINGLE_ELEMENT.md) (3.5 MHz, Ø10–12.7 mm). Feed back an impedance sweep and a pulse-echo trace. For a quicker focused first build, Hu's step-by-step protocol ([`hu2023protocol`](onepagers/hu2023protocol.md)) takes 0.5–1 h with a bought PZT bowl. Its CAD is on [GitHub](https://github.com/ChenUltrasoundLabWUSTL/stereotactic-system).
- [ ] **Shopping list** from [`materials.md`](materials.md) once the guides settle. Best-sourced so far:
  - Liqcreate StrongX resin
  - Araldite 2020 with 25 µm Goodfellow tungsten
  - Sylgard 184
  - MG Chemicals 8331 silver epoxy
  - Epo-Tek 301
  - APC 850 plates
- [ ] On any new clone, run `git config core.hooksPath scripts/git-hooks` once to enable the PDF and binary guard.

## What to get next

Save each as `<key>.pdf`, or any name, and drop it in `incoming/`. Check that you saved the **PDF**: Elsevier sometimes saves a "security verification" HTML page instead.
Last drop (2026-12-10): `kang2022interposer`, `hu2023protocol`, `barakat2023matching`, `barakat2023backing` were filed. Five other files were copies of papers already here.
Round 4 search (2026-12-11): 7 new PDFs fetched automatically (`zhang2025endoscope`, `speicher2025wearable`, `li2024radial`, `jiang2019microscale`, `mostovykh2016pvdf`, `kim2018ring`, `maclennan2010micromoulded`); 3 more need you (below).

**1. Highest value: these feed the next build guides**

| key | why | where |
|---|---|---|
| `roberts2023phd` | open-UST PhD thesis: the prototyping of backing and matching that the paper leaves out | [UCL Discovery](https://discovery.ucl.ac.uk/id/eprint/10180081) (free; blocks bots) |
| `javid2024modular` | the 16-element PZT-on-PCB procedure that Casavant follows step by step | search the title "A modular 16-channel high-voltage ultrasound phased array system for therapeutic medical applications" (*Neuroelectronics* 2024), or ask Casavant |
| `smets2026opensource-supp` | the **supplementary file** of Smets 2026. The main letter is already here; the build details are in the supplement | [article page](https://doi.org/10.1016/j.brs.2026.103087), Supplementary data |
| `kim2014rapid` | rapid prototyping of focused transducers | [IEEE](https://doi.org/10.1109/tuffc.2014.3070) |
| `woodacre2018lowcost` | low-cost array build | [IEEE](https://doi.org/10.1109/tuffc.2018.2869689) |
| `lemaire2024rochelle` | **new:** lead-free Rochelle salt you can grow yourself as the piezo of an ultrasonic transducer — the most DIY piezo route found so far | [HAL](https://hal.science/hal-05125969) (free; blocks bots) |
| `roberts2022matching` | how open-UST deposits its matching layer, and how much elements vary | [IEEE](https://doi.org/10.1109/ius54386.2022.9957739) (maybe also on UCL Discovery) |
| `clinard2022tank` | **new:** low-cost 3-D hydrophone scanning tank, to map the beams of your builds | [Elsevier](https://doi.org/10.1016/j.ultrasmedbio.2021.09.022) (paywalled) |

**2. Free, about one click each** (blocked for bots only)

- **Materials:**
  - `hidayat2023tungsten` [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2590048X23001413)
  - `hidayat2024control` [doi](https://doi.org/10.1016/j.jsamd.2024.100793)
  - `nicolaides2010effect` [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1875389210001355)
  - `bakaric2021measurement` [JASA](https://pubs.aip.org/asa/jasa/article-pdf/150/4/2798/18627085/2798_1_10.0006668.pdf)
  - `maimbourg20183dprinted` [IOP](https://iopscience.iop.org/article/10.1088/1361-6560/aaa037/pdf)
  - `pramanik2019effective` [IOP](https://doi.org/10.1088/1361-665x/ab350a)
  - `fei2015matching` [AIP](https://doi.org/10.1063/1.4931703)
  - `islam2014understanding` [IOP](https://doi.org/10.1088/0964-1726/23/12/125037)
- **Electronics and measurement:**
  - `garciarodriguez2010low` [doi](https://doi.org/10.1016/j.phpro.2010.01.132)
  - `bertoluzzo2025fft` [IEEE Access](https://doi.org/10.1109/access.2025.3609970)
  - `lewis2008costeffective` [IOP](https://doi.org/10.1088/0957-0233/19/10/105102)
  - `harris2022hydrophone` [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10079648/)
  - `mariello2019coatings` [MDPI](https://doi.org/10.3390/mi10110739) (waterproof coatings)
- **Arrays:**
  - `sun2025high` [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12182227/)
  - `wei2022sparse` [Erasmus](https://pure.eur.nl/en/publications/120daa07-8ae5-4e90-9189-f0e8812383ec)
  - `chen2022laser` [IEEE OJ-UFFC](https://doi.org/10.1109/ojuffc.2022.3188746)
  - `zapf2026commissioning` [KITopen](https://doi.org/10.5445/ir/1000195511)
  - `qian2011array` [Southampton](https://eprints.soton.ac.uk/336225/1/Thesis_final.pdf) (low priority, mostly high frequency)
  - `tudelft_fee801ae` [TU Delft](https://repository.tudelft.nl/file/File_fee801ae-f05f-40c7-8f4e-fc666f96b63f) (campus-only; only if you have access)

**3. Paywalled: needs a library login or an email to the authors**

- **Material recipes:**
  - `eames2009filled`, `eames2007p3k3`, `grewe1990acoustic`, `wang2001high`, `zhou2009aluminaepoxy`
  - `tiefensee2009nanocomposite`, `toda2010multilayer`, `toda2012detailed`, `park2020acoustic`
  - `sun2022az31b`, `itsumi2009low`, `zia2022estimation`
- **Classics and arrays:**
  - `desilets1978efficient`, `kossoff1966effects`, `nascimento2003influence`, `greenstein1997mhz`
  - `mitra2024volumetric`, `angerer2020semiautomated`, `zapf2018singlefiber`, `smiley2019conformal`, `taghaddos2018bnt`

Links for all of these are in [`ACTION_LUC.md`](ACTION_LUC.md).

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

## License

- **Documentation and data** (everything outside `scripts/`): [CC BY-SA 3.0](LICENSE).
- **Software** (`scripts/`): [GPL-3.0-or-later](scripts/LICENSE).

The papers, theses and projects cited here stay under their own authors' or publishers' terms, as do any quoted passages. The PDFs are not distributed in this repo.
