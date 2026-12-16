# TODO

## Owner (Luc)
- [ ] **Reach out to Taylor S. Casavant** (Penn State, Almekkawy Ultrasound Lab; thesis `casavant2026accessible`) — his future-work plan (§4.1.1: FPGA burst generation + HV amplifier + multi-channel ADCs synced to TX, all 16 RX elements at once; §4.1.2: 256 × 8-element helmet) is what the quad_fpga stack already does (STHV748 HV pulser, AD8334 TGC, AD9633 4-ch ADC, FPGA). Offer the boards/gateware to replace his SDG1032X + ADA4805 + PIC32 chain and fix his TX→RX pickup (§3.1.3). Talking points in `onepagers/casavant2026accessible.md` ("Fit with our stack"). Also ask him for the javid2024modular PDF and for C0/impedance of his elements.
- [ ] **Download the 48 remaining papers in `ACTION_LUC.md`** — prioritised shortlist in README → *What to get next*: (1) roberts2023phd, javid2024modular, smets2026opensource **supplement**, kim2014rapid, woodacre2018lowcost, roberts2022matching, lemaire2024rochelle (Rochelle salt, DIY piezo), clinard2022tank (hydrophone scanning tank); (2) the free/one-click ones; (3) paywalled material recipes via a library.
- [ ] **Build & measure** `guides/SINGLE_ELEMENT.md` variant B (3.5 MHz, Ø10–12.7 mm, W-epoxy backing) and feed results (impedance sweep, pulse-echo) back.
- [ ] **Shopping list** from `materials.md` once guides settle — best-sourced so far: Liqcreate StrongX resin, Araldite 2020 + 25 µm Goodfellow W, Sylgard 184, MG Chemicals 8331 silver epoxy, Epo-Tek 301, APC 850 plates.
- [ ] On any other clone: `git config core.hooksPath scripts/git-hooks` (PDF/binary push guard).

## Literature
- [ ] Fix literature/stevenson2025fresnel.md: which material gave 3.8 W is ambiguous — Table 5 says PZ12 3.80 W, PZ37 3.40 W (one-pager is correct)
- [ ] Unreadable figure tables: joyce2014crossed Tables 3.1/3.2/4.3 are images — read visually if needed
- [ ] **TOP: paper-to-guide casavant2026accessible** — the reference thesis the owner named ("Development of an Accessible Ultrasound Tomography System", Penn State MSc 2026, NOT Roberts' open-UST as assumed on 2026-12-09). 16-element 1.3 MHz APC850 array, PZT slab on PCB with silver paste + Loctite Marine epoxy, diced on PCB, 36 AWG wires soldered at 300 °C, Sylgard 184 seal; $22/array + $38 consumables; ADA4805 LNA + PIC32MZ ADC. Note: kerf given as 0.015 mm (Table 2.1) vs 150 µm (text) — flag. Then fold into REVIEW.md and ARRAY.md.
- [ ] Resolve DOI of javid2024modular (Neuroelectronics 2024) when network is back; try OA fetch
- [ ] paper-to-guide for owner-dropped: hu2022affordable (P1, $80 focused 3D-printed), mitra2024pcb (PCB 2-D array), eames2008sonicwindow, roberts2019flexuct (merge into openust note)
- [ ] paper-to-guide le2025fabrication (owner-dropped): 80-element piezo array bonded to a flex PCB, peel strength up to 2.7 N/mm, contact ~0.11 Ω, 100% yield; air- vs epoxy-filled kerfs → array guide / ARRAY.md (flex-PCB route)
- [ ] Literature note poorman2016opensource (owner-dropped): open-source MRgFUS system; mostly system/software, check transducer + drive/matching details
- [ ] Notes for round-3 fetches: choi2026equivalent + shen2021improved + sherrit2007characterization → inputs for klm.py / xMasonV2 check (Sherrit: how to extract complex material constants from |Z|); choi2025protection → T/R protection note for the STHV748/AD8334 interface; ding2021modeling (bond delamination signatures in |Z|) → QA step in SINGLE_ELEMENT.md; wang2015flexible (flexible bulk-PZT array) → ARRAY.md; mohammadi2026experimental (graded backing, check numbers)
- [ ] Notes for round-2 fetches: an2014broadband + rathod2019impedance + yildiz2024driving → electrical-interface note (tuning to STHV748/AD8334); wang2021evolvable (3D-printed Fresnel lens) → lens guide; zhu2022increasing (AC poling 1-3); boujenoui2025advances (array crosstalk); chen2021recent (design optimisation review); kim2026lowcost (Al electrodes + printed housing, 24.5 MHz PVDF)
- [ ] Notes/guides for newly fetched: roberts2021module (merge into openust note), rodrigues20212d (2D array immersed, Sensors 2021), zapf2017diceandfill (KIT USCT dice-and-fill), angerer2022single, wang2026nickelfoam (backing), troge2010properties (photocured epoxy matching), fang2016anodic (AAO-epoxy matching)
- [ ] Once thesis available: extend literature/roberts2023openust.md with thesis-only details (KLM attempts, prototyping of backing/matching, IEV study)
- [ ] paper-to-guide (single element, priority order): zhu2022gradient (3 MHz W-epoxy gradient ML), smets2026opensource (all-catalogue BOM, sub-MHz), jang2016double (lens focusing, 7 MHz), randad2018renal (lens design method)
- [ ] Reference notes (no build guide): rathod2020matching (matching review), ferri2019lens (3D-print material properties for lenses)
- [ ] paper-to-guide (arrays, priority order): joyce2014crossed (flex electrodes under monolithic composite, row-column), woerdman2023neurostimulator (PZT-5A sheet + ACF + flex, 4 MHz 2D), xue2023vagus (2 MHz 2D on PCB, dicing failure modes), li2020sparse (2 MHz sparse 2D), angerer2020singlefibre (yield/QC lessons), kratkiewicz2019photoacoustic (array from commercial elements), han2021phased (dice-and-fill reference), hou2026rca (RCA reference, local only)
- [ ] guides/ARRAY.md — synthesis: routes (individual bars à la open-UST / dice plate on flex / flex electrodes under monolithic plate / commercial elements in printed holder), by frequency
- [ ] Search & fetch papers on matching / backing layers (epoxy + alumina/tungsten), focusing (lenses, curved PZT)

## Writing
- [ ] Tags review (data/articles/tags.json): judgement calls to confirm — lapping-by-hand kept at complexity 2 (sunol2018immersion, wilson2024local); wang2021evolvable at 4 only for sputtered Au; kim2023rapid at 2 (pre-cut plates). Vocabulary requests not yet added: evaporate-electrodes, pot-polyurethane, z-axis-tape/anisotropic-conductive-epoxy, rexolite/steel-ball lens, impedance-meter, pick-and-place, porous-pzt
- [ ] Read stevenson2024miniaturised thesis for extra fabrication detail (lens printing settings, backing recipe)
- [ ] Design tool: evaluate xMasonV2 (Apache-2.0, Python Mason model, impedance only) — add PZT-5A/850, W-epoxy, Al2O3-epoxy, StrongX material YAMLs; reproduce open-UST |Z| (1.1 kΩ @1.22 MHz). If pulse-echo response needed, write scripts/klm.py; validate vs kim2023rapid (31 % vs 44 % FBW)
- [ ] literature/REVIEW.md — keep updated as each 'todo' row gets a guide
- [ ] guides/<key>.md — one build guide per relevant paper
- [ ] guides/ARRAY.md — synthesis guide (after joyce2014crossed / woerdman2023 guides)
- [ ] Electrical interface notes for the pulser/AFE (impedance, tuning, cabling)
- [ ] Tags vocabulary requests (round 4): piezo `2-2-composite`, `cmut`; focus `natural-focus`; actions `micromould`, `press-focus`, `pot-epoxy`, `silver-sputter`; equipment `photolithography`, `charge-amplifier`; materials `aluminium-tape`, `kerf-filler`. Decide, add to tags_vocab.json, retag zhang2025endoscope / kim2018ring / maclennan2010micromoulded.
