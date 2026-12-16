# ACTION_LUC — papers to download by hand

Claude could not fetch these automatically: publisher paywalls, bot checks (PMC captcha, UCL Cloudflare), or
publisher links that this session isn't allowed to fetch. Everything else is already in `data/articles/`.

**How to hand them over**
1. Download a PDF, ideally naming it `<key>.pdf` (any name works; Claude identifies files by title).
2. Drop it in `incoming/` (git-ignored).
3. Tell Claude. It runs the `triage-incoming` skill, which moves each file to `data/articles/`, updates
   `data/articles/INDEX.md`, ticks the box here and queues a build guide.

Generated 2026-12-09 by citation snowballing over the 19 seed papers of `literature/REVIEW.md`
(`scripts/snowball.py` → `data/snowball/candidates.tsv`, 1416 candidates, 298 scored, hand-picked) plus earlier
blocked fetches. P1 = feeds a build guide directly; P2 = matching/backing/lens material recipes;
P3 = design classics and array references.

## P1 — directly feeds build guides
| ☐ | key (name the file `<key>.pdf`) | why | where | access |
|---|---|---|---|---|
| ☐ | `roberts2023phd` | M. Roberts PhD thesis (UCL 2023) — the reference open array build; thesis-only detail (prototyping of backing/matching, KLM attempts) | [link](https://discovery.ucl.ac.uk/id/eprint/10180081) | UCL Discovery, CC BY-NC (Cloudflare blocks bots) |
| ☑ | `roberts2019flexuct` | FlexUCT 2019 — open-UST precursor | [link](https://discovery.ucl.ac.uk/10135090/) | UCL Discovery (Cloudflare) |
| ☐ | `roberts2022matching` | open-UST matching-layer deposition method & inter-element variation (IUS 2022) | [doi:10.1109/ius54386.2022.9957739](https://doi.org/10.1109/ius54386.2022.9957739) | IEEE; maybe on UCL Discovery |
| ☑ | `hu2022affordable` | $80 3D-printed focused transducer 1.5/3/6 MHz, design on GitHub — closest to a DIY focused build | [doi:10.1109/tbme.2022.3150781](https://pmc.ncbi.nlm.nih.gov/articles/PMC9443669/) | PMC author manuscript (captcha for bots) |
| ☑ | `hu2023protocol` | STAR Protocols step-by-step for the device above (+ find the GitHub link inside) | [doi:10.1016/j.xpro.2023.102132](https://doi.org/10.1016/j.xpro.2023.102132) | CC BY-NC-ND (Cell Press OA) |
| ☐ | `kim2014rapid` | Rapid prototyping fabrication of focused ultrasound transducers — top snowball hit | [doi:10.1109/tuffc.2014.3070](https://doi.org/10.1109/tuffc.2014.3070) | IEEE (paywalled) |
| ☐ | `woodacre2018lowcost` | Low-cost miniature histotripsy transducer — low-cost focused build | [doi:10.1109/tuffc.2018.2869689](https://doi.org/10.1109/tuffc.2018.2869689) | IEEE (paywalled) |
| ☑ | `eames2008sonicwindow` | 60×60 PZT-on-PCB 5 MHz 2D array, < $200 target — array-on-PCB recipe | [doi:10.1016/j.ultras.2008.01.011](https://pmc.ncbi.nlm.nih.gov/articles/PMC2564607/) | PMC (captcha for bots) |
| ☑ | `mitra2024pcb` | Low-cost scalable PCB-based 2D arrays (PVDF-TrFE on PCB, 9.8 MHz) | [doi:10.1109/jsen.2023.3344824](https://pmc.ncbi.nlm.nih.gov/articles/PMC10947080/) | PMC (captcha) |
| ☐ | `mitra2024volumetric` | Low-cost, easily fabricated planar array transducers (SPIE 2024) | [doi:10.1117/12.3001634](https://doi.org/10.1117/12.3001634) | SPIE (paywalled) |
| ☑ | `wilson2024local` | Locally constructed multi-element imaging transducer for resource-poor settings | [doi:10.1016/j.ipemt.2024.100023](https://doi.org/10.1016/j.ipemt.2024.100023) | CC BY-NC-ND (Elsevier OA) |
| ☑ | `poorman2016opensource` | Open-source small-animal MR-guided FUS system (hardware files) | [doi:10.1186/s40349-016-0066-7](https://jtultrasound.biomedcentral.com/track/pdf/10.1186/s40349-016-0066-7) | OA (BMC) — one click |
| ☑ | `yddal2014opensource` | Open-source high-throughput ultrasound treatment chamber | [doi:10.1515/bmt-2014-0046](https://hal.science/hal-03192888) | OA (HAL) — one click |
| ☐ | `smets2026opensource-supp` | Supplementary methods (build instructions) of the already-fetched Smets 2026 letter | [doi:10.1016/j.brs.2026.103087](https://doi.org/10.1016/j.brs.2026.103087) | CC BY — supplement tab |

| ☐ | `javid2024modular` | The 16-element PZT-on-PCB array procedure that Casavant 2026 (the reference thesis) follows step by step | search the title "A modular 16-channel high-voltage ultrasound phased array system for therapeutic medical applications" (Neuroelectronics, 2024) | unknown |

## P2 — material recipes (matching, backing, lenses)
| ☐ | key (name the file `<key>.pdf`) | why | where | access |
|---|---|---|---|---|
| ☐ | `eames2009filled` | Filled/unfilled epoxy blends for lossy backing substrates — backing recipes | [doi:10.1109/tuffc.2009.1110](https://doi.org/10.1109/tuffc.2009.1110) | IEEE (OpenAlex flags an OA copy somewhere) |
| ☐ | `eames2007p3k3` | Low-Tg epoxy blends for lossy, machinable substrates | [doi:10.1109/ultsym.2007.483](https://doi.org/10.1109/ultsym.2007.483) | IEEE |
| ☐ | `grewe1990acoustic` | Classic: acoustic properties of particle/polymer composites for backing | [doi:10.1109/58.63106](https://doi.org/10.1109/58.63106) | IEEE |
| ☐ | `wang2001high` | Properties of passive materials (matching/backing) — data tables | [doi:10.1109/58.895911](https://doi.org/10.1109/58.895911) | IEEE |
| ☐ | `zhou2009aluminaepoxy` | Alumina/epoxy nanocomposite matching layers | [doi:10.1109/tuffc.2009.1021](https://doi.org/10.1109/tuffc.2009.1021) | IEEE (PMC version may exist) |
| ☐ | `tiefensee2009nanocomposite` | CeO₂-polymer matching layers tunable 4–7 MRayl | [doi:10.1016/j.ultras.2009.08.012](https://doi.org/10.1016/j.ultras.2009.08.012) | Elsevier |
| ☐ | `toda2010multilayer` | Polymer/metal multilayer matching & backing — theory behind flex-PCB matching | [doi:10.1109/tuffc.2010.1755](https://doi.org/10.1109/tuffc.2010.1755) | IEEE |
| ☐ | `toda2012detailed` | Detailed investigation of the above | [doi:10.1109/tuffc.2012.2183](https://doi.org/10.1109/tuffc.2012.2183) | IEEE |
| ☐ | `park2020acoustic` | B-stage thermoset film matching layers (thickness control without lapping) | [doi:10.1109/tuffc.2020.2999178](https://doi.org/10.1109/tuffc.2020.2999178) | IEEE |
| ☐ | `hidayat2023tungsten` | W-epoxy composites by shaker ball-milling | [doi:10.1016/j.rinma.2023.100503](https://www.sciencedirect.com/science/article/pii/S2590048X23001413) | CC BY-NC-ND (Elsevier OA) |
| ☐ | `hidayat2024control` | W-epoxy porosity control by ball-milling | [doi:10.1016/j.jsamd.2024.100793](https://doi.org/10.1016/j.jsamd.2024.100793) | Elsevier (OA journal) |
| ☑ | `barakat2023matching` | Metal–polymer matching layers for 2/4/6 MHz NDT transducers | [doi:10.1007/s10854-023-10458-y](https://link.springer.com/content/pdf/10.1007/s10854-023-10458-y.pdf) | CC BY (Springer) |
| ☑ | `barakat2023backing` | PVAc composite backing material | [doi:10.1557/s43578-022-00881-y](https://link.springer.com/content/pdf/10.1557/s43578-022-00881-y.pdf) | CC BY (Springer) |
| ☐ | `nicolaides2010effect` | Effect of backing material on transmit level & bandwidth | [doi:10.1016/j.phpro.2010.01.134](https://www.sciencedirect.com/science/article/pii/S1875389210001355) | CC BY-NC-ND (Physics Procedia) |
| ☐ | `bakaric2021measurement` | Attenuation & dispersion of 3D-printed photopolymers 1–3.5 MHz — lens materials | [doi:10.1121/10.0006668](https://pubs.aip.org/asa/jasa/article-pdf/150/4/2798/18627085/2798_1_10.0006668.pdf) | OA (JASA) |
| ☐ | `maimbourg20183dprinted` | 3D-printed acoustic lens for transcranial therapy (single element) | [doi:10.1088/1361-6560/aaa037](https://iopscience.iop.org/article/10.1088/1361-6560/aaa037/pdf) | OA (IOP) |
| ☐ | `sun2022az31b` | Mg-alloy (AZ31B) matching layer for lens-focused transducer | [doi:10.1016/j.ultras.2022.106844](https://doi.org/10.1016/j.ultras.2022.106844) | Elsevier |

## P3 — design classics & array references
| ☐ | key (name the file `<key>.pdf`) | why | where | access |
|---|---|---|---|---|
| ☐ | `desilets1978efficient` | Classic Desilets broadband matching design (formulas we use) | [doi:10.1109/t-su.1978.31001](https://doi.org/10.1109/t-su.1978.31001) | IEEE |
| ☐ | `kossoff1966effects` | Classic Kossoff: effects of backing & matching | [doi:10.1109/t-su.1966.29370](https://doi.org/10.1109/t-su.1966.29370) | IEEE |
| ☐ | `nascimento2003influence` | Influence of backing & matching layers on performance | [doi:10.1117/12.479924](https://doi.org/10.1117/12.479924) | SPIE |
| ☐ | `greenstein1997mhz` | 2.5 MHz 2D array with z-axis conductive backing | [doi:10.1109/58.655621](https://doi.org/10.1109/58.655621) | IEEE |
| ☐ | `angerer2020semiautomated` | Semi-automated packaging of USCT arrays (KIT) | [doi:10.1109/sensors47125.2020.9278720](https://doi.org/10.1109/sensors47125.2020.9278720) | IEEE |
| ☐ | `zapf2018singlefiber` | Single-fibre piezocomposite transducers for 3D USCT | [doi:10.1002/adem.201800423](https://doi.org/10.1002/adem.201800423) | Wiley |
| ☑ | `kang2022interposer` | 2D array with pitch-shifting interposer, 4–10 MHz | [doi:10.1109/tuffc.2022.3216602](https://pmc.ncbi.nlm.nih.gov/articles/PMC10353697/) | PMC (captcha) |
| ☐ | `wei2022sparse` | Sparse 2D PZT-on-PCB arrays with density tapering | [doi:10.1109/tuffc.2022.3204118](https://pure.eur.nl/en/publications/120daa07-8ae5-4e90-9189-f0e8812383ec) | Erasmus repository |
| ☐ | `smiley2019conformal` | 456-element conformal transcranial UST array | [doi:10.1088/2057-1976/aafcfc](https://iopscience.iop.org/article/10.1088/2057-1976/aafcfc/pdf) | IOP |
| ☐ | `taghaddos2018bnt` | Single-aperture 3.5 MHz lead-free (BNT) transducer | [doi:10.1109/tuffc.2018.2793874](https://doi.org/10.1109/tuffc.2018.2793874) | IEEE (OpenAlex flags OA) |
| ☐ | `bertoluzzo2025fft` | Low-cost FFT-based electrical characterisation of a piezo transducer | [doi:10.1109/access.2025.3609970](https://doi.org/10.1109/access.2025.3609970) | CC BY (IEEE Access) |

## Round 2 (2026-12-10) — electrical matching, characterisation, arrays
Targeted OpenAlex keyword searches (`data/snowball/selected_2026-12-10.txt`). Already fetched in this round:
`kim2026lowcost`, `an2014broadband`, `rathod2019impedance`, `wang2021evolvable`, `zhu2022increasing`,
`boujenoui2025advances`, `yildiz2024driving`, `chen2021recent`.

| ☐ | key (name the file `<key>.pdf`) | why | where | access |
|---|---|---|---|---|
| ☐ | `garciarodriguez2010low` | Low-cost matching network for ultrasonic transducers — tuning elements to the STHV748/AD8334 | [doi:10.1016/j.phpro.2010.01.132](https://doi.org/10.1016/j.phpro.2010.01.132) | Elsevier OA (one click) |
| ☐ | `lewis2008costeffective` | Cheap broadband impedance-spectroscopy circuit for piezo transducers — measure impedance without a VNA | [doi:10.1088/0957-0233/19/10/105102](https://doi.org/10.1088/0957-0233/19/10/105102) | IOP, OA per OpenAlex |
| ☐ | `harris2022hydrophone` | Review of hydrophone measurement practice — how to characterise the builds | [PMC10079648](https://pmc.ncbi.nlm.nih.gov/articles/PMC10079648/) | PMC (captcha for bots) |
| ☐ | `sun2025high` | 2D array with 3D-printed interposers — printed-interconnect route for arrays | [PMC12182227](https://pmc.ncbi.nlm.nih.gov/articles/PMC12182227/) | PMC (captcha for bots) |
| ☐ | `zapf2026commissioning` | KIT 3D USCT III thesis — the Karlsruhe transducer line (follows `zapf2017diceandfill`, `angerer2022single`) | [doi:10.5445/ir/1000195511](https://doi.org/10.5445/ir/1000195511) | KITopen OA (automatic download failed) |
| ☐ | `itsumi2009low` | Low-attenuation silicone-rubber lens material — lens recipe for focused elements | [doi:10.1109/tuffc.2009.1111](https://doi.org/10.1109/tuffc.2009.1111) | IEEE (paywalled) |
| ☐ | `pramanik2019effective` | Review of 1-3 piezocomposite effective properties — needed if we dice-and-fill | [doi:10.1088/1361-665x/ab350a](https://doi.org/10.1088/1361-665x/ab350a) | IOP, OA per OpenAlex |

## Round 3 (2026-12-10) — modelling, bonding, protection, flexible arrays
Selected in `data/snowball/selected_2026-12-10b.txt`. Already fetched in this round: `choi2026equivalent`,
`shen2021improved`, `sherrit2007characterization`, `ding2021modeling`, `choi2025protection`, `wang2015flexible`,
`mohammadi2026experimental`.

| ☐ | key (name the file `<key>.pdf`) | why | where | access |
|---|---|---|---|---|
| ☐ | `zia2022estimation` | Sound speed and attenuation of common 3D-printing filaments — housings, lenses, printed matching layers | [doi:10.1109/ius54386.2022.9958029](https://doi.org/10.1109/ius54386.2022.9958029) | IEEE (paywalled) |
| ☐ | `fei2015matching` | Matching-layer design method (APL) | [doi:10.1063/1.4931703](https://doi.org/10.1063/1.4931703) | AIP, OA per OpenAlex |
| ☐ | `islam2014understanding` | Effect of the adhesive layer on a bonded piezo's impedance — bond-line control | [doi:10.1088/0964-1726/23/12/125037](https://doi.org/10.1088/0964-1726/23/12/125037) | IOP, OA per OpenAlex |
| ☐ | `chen2022laser` | Laser-micromachined flexible line array — a dicing alternative | [doi:10.1109/ojuffc.2022.3188746](https://doi.org/10.1109/ojuffc.2022.3188746) | IEEE OJ-UFFC (OA) |
| ☑ | `le2025fabrication` | Piezo array fabrication steps (dicing, interconnect) | [doi:10.1007/s00542-025-05892-3](https://doi.org/10.1007/s00542-025-05892-3) | Springer (OA) |

## Round 4 (2026-12-11) — build resources

| ☐ | key (name the file `<key>.pdf`) | why | where | access |
|---|---|---|---|---|
| ☐ | `lemaire2024rochelle` | Rochelle salt grown in the lab as a lead-free, kitchen-chemistry piezo for ultrasonic transducers — a true DIY piezo route | [HAL](https://hal.science/hal-05125969) · [doi:10.1109/ojuffc.2024.3475348](https://doi.org/10.1109/ojuffc.2024.3475348) | OA; HAL and IEEE refuse bots, one click in a browser |
| ☐ | `qian2011array` | Southampton PhD on array transducers (piezo layer, single-element chapter) — mostly high frequency, low priority | [eprints.soton.ac.uk/336225](https://eprints.soton.ac.uk/336225/1/Thesis_final.pdf) | free; bot check |
| ☐ | `tudelft_fee801ae` | TU Delft MSc: small low-cost PZT phased array, dicing optimisation, flip-chip flow — only if you have TU Delft access or can ask the author | [repository.tudelft.nl](https://repository.tudelft.nl/file/File_fee801ae-f05f-40c7-8f4e-fc666f96b63f) | campus-only / embargoed |

## Round 5 (2026-12-16) — characterisation, waterproofing

| ☐ | key (name the file `<key>.pdf`) | why | where | access |
|---|---|---|---|---|
| ☐ | `clinard2022tank` | **High.** Low-cost 3-D hydrophone scanning tank with MATLAB GUI — to map the beams of the builds | [doi:10.1016/j.ultrasmedbio.2021.09.022](https://doi.org/10.1016/j.ultrasmedbio.2021.09.022) · build files reportedly at [OSF ys7jr](https://osf.io/ys7jr/) (not checked) | Elsevier (paywalled) |
| ☐ | `mariello2019coatings` | Medium. Parylene-C / PDMS / PMMA / PVDF coatings compared in water; parylene-C best against corrosion but micro-cracks under cycling. Flexible microdevices, not bulk PZT | [doi:10.3390/mi10110739](https://doi.org/10.3390/mi10110739) | MDPI (open access) |
