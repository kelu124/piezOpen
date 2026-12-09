# TODO

## Literature
- [ ] Owner: drop Roberts PhD thesis (UCL eprint 10180081) + roberts2021module + roberts2019flexuct PDFs into incoming/ (UCL is Cloudflare-blocked)
- [ ] Once thesis available: extend literature/roberts2023openust.md with thesis-only details (KLM attempts, prototyping of backing/matching, IEV study)
- [ ] Owner: drop into incoming/ — hu2022affordable (IEEE TBME, PMC9443669) + hu2023protocol (STAR Protocols): $80 3D-printed focused 1.5/3/6 MHz transducer, top priority; also wilson2024local, barakat2023matching/backing, hidayat2023tungsten
- [ ] paper-to-guide (single element, priority order): sunol2018immersion (2 MHz, APC disc, off-the-shelf epoxy), zhu2022gradient (3 MHz W-epoxy gradient ML), smets2026opensource (all-catalogue BOM, sub-MHz), jang2016double (lens focusing, 7 MHz), randad2018renal (lens design method)
- [ ] Reference notes (no build guide): rathod2020matching (matching review), ferri2019lens (3D-print material properties for lenses)
- [ ] Owner: drop into incoming/ — eames2008sonicwindow (PMC2564607, PZT-on-PCB 2D, high priority), mitra2024pcb (PMC10947080), kang2022interposer (PMC10353697)
- [ ] paper-to-guide (arrays, priority order): joyce2014crossed (flex electrodes under monolithic composite, row-column), woerdman2023neurostimulator (PZT-5A sheet + ACF + flex, 4 MHz 2D), xue2023vagus (2 MHz 2D on PCB, dicing failure modes), li2020sparse (2 MHz sparse 2D), angerer2020singlefibre (yield/QC lessons), kratkiewicz2019photoacoustic (array from commercial elements), han2021phased (dice-and-fill reference), hou2026rca (RCA reference, local only)
- [ ] guides/ARRAY.md — synthesis: routes (individual bars à la open-UST / dice plate on flex / flex electrodes under monolithic plate / commercial elements in printed holder), by frequency
- [ ] Search & fetch papers on matching / backing layers (epoxy + alumina/tungsten), focusing (lenses, curved PZT)

## Writing
- [ ] Read stevenson2024miniaturised thesis for extra fabrication detail (lens printing settings, backing recipe)
- [ ] scripts/klm.py — free KLM model (1-D) to design stacks; validate against kim2023rapid Table 1 / Fig. 3 (31 % vs 44 % FBW)
- [ ] literature/REVIEW.md — keep updated as each 'todo' row gets a guide
- [ ] guides/<key>.md — one build guide per relevant paper
- [ ] guides/ARRAY.md — synthesis guide (after joyce2014crossed / woerdman2023 guides)
- [ ] Owner: build & measure guides/SINGLE_ELEMENT.md variant B at 3.5 MHz; feed results back
- [ ] Electrical interface notes for the pulser/AFE (impedance, tuning, cabling)
