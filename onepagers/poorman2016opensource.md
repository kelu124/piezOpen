# poorman2016opensource — Open-source small-animal MR-guided focused ultrasound system

**Source:** M. E. Poorman, V. L. Chaplin, K. Wilkens, M. D. Dockery, T. D. Giorgio, W. A. Grissom, C. F. Caskey, 2016, *Journal of Therapeutic Ultrasound* 4:22, doi:10.1186/s40349-016-0066-7 · PDF `data/articles/poorman2016opensource.pdf` (not in git)
**Type:** system (therapy table + control software; commercial transducer) · **Band:** 1.1 / 3.68 MHz · **DIY relevance:** ★☆☆

## In one sentence
An open-source (CAD + Matlab on GitHub) MRgFUS table and PID thermometry loop built around a **commercial** Sonic Concepts H101MR focused transducer; no transducer fabrication content, only a few reusable practical bits (water-filled coupling cone with latex membrane, graphite-agar phantom recipe, drive chain).

## Build intel
- **Piezo / transducer:** none built — Sonic Concepts H101MR, MR-compatible single-element spherically focused, 64 mm diameter, focal depth 51.74 mm, dual frequency 1.1 / 3.68 MHz, 400 W (p. 4, "Ultrasound equipment").
- **Lens / focusing:** spherical bowl (commercial). Focal FWHM 1.4 × 1.4 × 10 mm at 1.1 MHz, 0.4 × 0.4 × 3.2 mm at 3.68 MHz (p. 4).
- **Housing & sealing / coupling:** transducer sits in a plastic cone with open tip, filled with **degassed water**, opening covered with an **acoustically transparent latex membrane**, coupled to the sample with ultrasound gel; interchangeable cone heights set focal depth (p. 2–4, Fig. 2). Mounted in a machined Plexiglas table, translated in 2 axes by lead screw (1 mm steps) (p. 2).
- **Electrical:** Agilent 33511B waveform generator → E&I A150 RF amplifier (150 W, 55 dB) → matching network (not described) → transducer via BNC (p. 4). In vivo max 70 mV before 55 dB gain ≈ 1.5 MPa peak negative at 1.1 MHz (p. 7).
- **Process tips & pitfalls:** open delivery window coupled better than a stretched polymer film (p. 4); fibre-optic probe placed just outside the focus to avoid artefacts/damage (p. 7, Fig. 5).

## Measured performance
| quantity | value | locator |
|---|---|---|
| operating frequencies | 1.1 and 3.68 MHz (commercial transducer) | p. 4 |
| −6 dB bandwidth | not reported | — |
| peak negative pressure | ≈ 1.5 MPa at 70 mV generator (1.1 MHz), Onda HNC-0200 hydrophone; 2.5 MPa used for MR-ARFI | p. 7, p. 8 |
| temperature control | steady-state within minutes, < 1 °C max error vs fibre optic | p. 9 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| other | commercial focused transducer | Sonic Concepts H101MR | FUS source (not fabricated) | 64 mm dia., F 51.74 mm, 1.1/3.68 MHz, 400 W | p. 4 |
| other | latex membrane | not reported | acoustically transparent window over water cone | not reported | p. 4 |
| housing-3dprint | Plexiglas (machined) | not reported | therapy table / transducer mount | not reported | p. 2 |
| other | graphite-agar phantom | 1.5 % agar + 4 % graphite (w/v in water) | tissue-mimicking phantom | not reported | p. 7 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Not applicable to building transducers: it is a CW/long-burst therapy chain (generator + 150 W linear amp), not a pulse-echo chain. Reusable ideas only: the water-filled cone with latex membrane as a coupling standoff for our own focused elements, and the graphite-agar phantom (1.5 % agar, 4 % graphite) as a cheap test target for pulse-echo B-scans.

## Gaps / not reported
Nothing on transducer construction, impedance, matching-network design, or bandwidth; latex/membrane supplier and thickness not given.
