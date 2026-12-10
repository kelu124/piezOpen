# wang2021evolvable — 5 MHz flat PZT-4 transducer with a 3D-printed Fresnel lens

**Source:** Wang, Lin, Chen, Fei, Qiu, Chen, Sun, Wu, Sun, 2021, *Micromachines* 12(11):1315, doi:10.3390/mi12111315 · PDF `data/articles/wang2021evolvable.pdf` (not in git)
**Type:** single element (focused via printed lens) · **Band:** ~5.5 MHz · **DIY relevance:** ★★☆

## In one sentence
A plain 25 mm, 5 MHz PZT-4 disc with Epo-tek 301 backing in a brass ring gets a 25 µm-layer SLA-printed Fresnel lens glued on with Epo-tek 301; it focuses to a ~0.5 mm spot at ~22 mm, and the focal depth moves with burst length (1 → 10 cycles) — a cheap way to turn a flat disc into a focused probe, at the cost of bandwidth.

## Build intel
- **Piezo:** PZT-4 disc, 25 mm diameter, silver electrodes both sides; 400 µm thick in the model for 5 MHz (actual thickness not stated) (§2.1, §2.3, Table 1). Supplier not reported.
- **Electrodes & wiring:** wire on top (rear) electrode; brass ring larger than the disc acts as housing and ground, second wire to inside of ring; front electrode tied to brass by sputtered gold (Desk V HP sputter) over the disc/ring interface with the stack sitting on a glass plate; both wires into an SMA connector (§2.1, Fig. 1).
- **Backing:** Epo-tek 301 ("Tec 301") syringed into the brass ring behind the disc, 1-day cure (§2.1). Model lists backing epoxy as c 2080 m/s, ρ 2849 kg/m³, Z 5.92 MRayl, 1 mm (Table 2) — high density for neat 301, filler not stated (*inference*: either loaded or a table error).
- **Matching layer(s):** none reported.
- **Lens / focusing:** Fresnel lens in VeroClear resin (c 2424 m/s, ρ 1180 kg/m³, Z 2.86 MRayl, α 5.5 dB/cm), printed on a Formlabs Form 2 SLA at 25 µm layers (§2.1). Note: VeroClear is a Stratasys PolyJet resin, not a Form 2 resin — paper inconsistency. Design: start from a conventional lens with f# = R/d = 0.6 for the 25 mm disc, cut it into integer multiples of λlens (0.484 mm at 5 MHz) and subtract (modulo-2π) → thin Fresnel profile; geometry per Mori et al. rules, target focus 38 mm (§2.1, §3.1, Fig. 2). Lens drawn in SolidWorks, 25 mm effective diameter (§3.2, Fig. 4). Bonded to the transducer face with Epo-tek 301 (§3.2).
- **Housing & sealing:** brass ring housing, SMA (§2.1, Fig. 5).
- **Electrical:** resonance 5.28 MHz, 1.8 Ω with lens; 5.1 MHz, 1.58 Ω without (Wayne Kerr analyzer) (§3.2, Fig. 6a,b). Fig. 6 shows abs Z only 0.8–3.6 Ω across 4–6 MHz — a 25 mm, ~0.4 mm PZT-4 disc has C0 of several nF (*inference*), so it is a near-short for a 50 Ω source.
- **Process tips & pitfalls:** bonded lens cut −6 dB bandwidth from 18.98 % to 11.54 % (§3.2). Focus moves toward the lens as burst cycles go 1 → 10, then stops moving (sim 28.2 → 22.28 mm; measured 23.8 → 21.9 mm), i.e. a Fresnel lens is truly focused only for multi-cycle bursts (§3.1, §4, Fig. 3, 9). Measured focus ≈ 22 mm, far from the 38 mm design value — not discussed.

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency (pulse-echo) | 5.46 MHz with lens / 5.48 MHz without | §3.2, Fig. 6c,d |
| −6 dB bandwidth | 11.54 % with lens / 18.98 % without | §3.2 |
| abs Z at resonance | 1.8 Ω (5.28 MHz) / 1.58 Ω (5.1 MHz) | §3.2, Fig. 6 |
| focal depth vs cycles (measured) | 23.8 mm (1 cyc) → 21.9 mm (≥10 cyc) | §4, Fig. 9 |
| −6 dB beam width (sim) | 0.86 / 0.62 / 0.5 / 0.5 mm for 1/5/10/20 cycles | §3.1 |
| pulse-echo amplitude | ~30 mV (with lens) vs ~90 mV (without), DPR500, 12.4 µJ, X-cut quartz reflector | Fig. 6c,d |
| drive for field maps | 30 V via E&I A075 amplifier | §2.2 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-4 disc, silver electrodes | not reported | active element | 25 mm dia, ρ 7500, ε33 635, e33 16.7 C/m² (model), ~5 MHz | §2.1, Table 1 |
| backing | Epo-tek 301 | Epoxy Technology | backing, syringe-filled in brass ring | model: c 2080 m/s, ρ 2849, Z 5.92 MRayl | §2.1, Table 2 |
| epoxy-adhesive | Epo-tek 301 | Epoxy Technology | bonds Fresnel lens to face | not reported | §3.2 |
| lens | VeroClear resin, SLA-printed Fresnel lens | Formlabs Form 2 (as stated) | focusing lens | c 2424 m/s, ρ 1180, Z 2.86 MRayl, α 5.5 dB/cm, 25 µm layers | §2.1, Table 2 |
| conductive | sputtered gold | Desk V HP sputter | front electrode to brass ground | not reported | §2.1 |
| other | brass ring | not reported | housing + ground | — | §2.1 |
| cable-connector | SMA connector | not reported | signal | — | §2.1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — A 25 mm × 5 MHz disc at ~2 Ω is a very hard load: ±90 V into 2 Ω would demand ~45 A, far above the STHV748 output current, so the pulser will current-limit and slew slowly. Use a smaller disc (≤10 mm), or a step-down/up transformer or L-match to bring it towards 50 Ω; on receive, the AD8334 LNA sees a near-short and the low-impedance source helps noise but the T/R switch must handle it. The Fresnel-lens idea is reusable: print a fast-resin Fresnel lens for a flat commercial disc and drive it with ≥10-cycle bursts (our STHV748 does multi-cycle bursts) to get the designed focus.

## Gaps / not reported
Actual PZT thickness/supplier, lens thickness and zone radii, glue-line thickness, insertion loss, absolute pressure (kPa/V), why measured focus is ~22 mm vs 38 mm design, backing epoxy composition.
