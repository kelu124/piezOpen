# woerdman2023neurostimulator — Flexible polyimide 2-D PZT arrays (16 × 16 / 30 × 30, 193 µm pitch) via ACF flip-chip (MSc thesis)

**Source:** H. J. Woerdman, 2023, *MSc thesis, TU Delft* (repository uuid:f84088f0-db36-4f7c-93e4-c24f3f2b23c4), doi not reported · PDF `data/articles/woerdman2023neurostimulator.pdf` (not in git)
**Type:** array (2-D, flexible, transmit-only) · **Band:** designed 4 MHz, measured 3.3 MHz · **DIY relevance:** ★☆☆ (cleanroom substrate) / ★★☆ (PZT-on-pads step)

## In one sentence
Cleanroom-made polyimide/Al flex circuits carry a commercial 510 µm PZT-5A sheet bonded with pressure-sensitive ACF, pre-diced 30 % from the back and diced 80 % from the front into 133 µm pillars at 193 µm pitch (98–100 % yield), PDMS-encapsulated — and the pillars resonate at 3.3 MHz, not the sheet's 4.6 MHz, because tall narrow pillars switch to bar mode.

## Build intel
- **Piezo:** piezo.com PZT-5A T120-A4NO-2929, 510 µm, pre-poled, sputtered Ni electrodes; calculated fr 4.4 MHz (§II-D2). Keep below ½ Curie temperature in use (§II-A). Elements 133 µm edge, 193 µm pitch, 60 µm kerf → width < thickness (§III-B, Fig. 11B).
- **Electrodes & wiring:** substrate = Si wafer + 10 µm SiO2 (PECVD 400 °C) + 10 µm cured polyimide (Fujifilm Durimide 7520, 350 °C N2 cure) + 500 nm AlSi1 % pads/traces (5–8.6 µm traces) + 2.5 µm photo-PI insulation (LTC9305) + 200 nm TEOS; backside DRIE releases membranes, cavities filled with Sylgard 184 PDMS partially cured 125 °C/10 min (§II-D1, Fig. 8). Pads 100 µm (16 × 16) and 70 µm (30 × 30) (Table II). PZT bonded with **ARclad 9032-70 pressure-sensitive ACF (25 µm)**: cut ACF to die, hand-roll, bond by **hand roller 1 min on a 60 °C hotplate** (§II-D2). 85 µm PI opening, 1.75 µm step easily bridged by 25 µm ACF (§III-A). Common ground: 25 µm Al film with Alfa Aesar 42469 silver paste; leads 50 µm annealed tungsten wire with silver paste; all pads shorted for plane-wave tests (§II-D2, §II-D3).
- **Dicing:** Disco DAD3240, 50 µm blade, 30 000 rpm for all cuts; dice PZT and ACF together into a die with sharp edges (for blade alignment); pre-dice 30 % from the ACF side at 2 mm/s; align to pads under microscope; final dice 80 % from top at **0.3 mm/s** — at 1 mm/s the PZT came off; align blade with the stage fine control to the die edge so cuts match (§II-D2, §III-B).
- **Backing:** none (PDMS-filled cavities under the PI) (§II-D1).
- **Matching layer(s):** none; suggested as future work, encapsulant could double as matching (§IV).
- **Housing & sealing:** PDMS open mould, 3D-printed (Asiga Max X, Moiin Tech Clear resin), planarised with a blade, cured 125 °C/20 min → 1.4 mm thick device; first PDMS layer glues the curled device into the mould (§II-D3, §III-B). Parylene-C considered too weak structurally (§IV). Min. bending radius 2.2 mm (calc.), tested at 8.8 mm (§II-D2, §III-C).
- **Electrical:** no impedance data; driven by Rigol DG4202, 10 Vpp, 20-cycle bursts (§II-E).
- **Process tips & pitfalls:** fr shift 4.6 → 3.3 MHz from thickness to bar-extension mode when pillar width < thickness — buy thinner/custom sheets for the target frequency (§IV). PDMS non-uniformity may disperse the beam (§IV). 10 µm SiO2 landing layer hard to wet-etch, use thinner (§IV). Full process ~3 days/batch, PI cure ~6 h (§IV).

## Measured performance
| quantity | value | locator |
|---|---|---|
| resonance (pressure peak), arrays | 3.3 MHz (16 × 16 and 30 × 30) | Fig. 13, §III-C2 |
| resonance, single undiced element | 4.6 MHz | §III-C2 |
| peak-to-peak pressure at 6 mm, 10 Vpp | 130–140 kPa (16 × 16), ≈450 kPa (30 × 30), 290 kPa (rigid Si reference) | §III-C2 |
| yield | 100 % / 98 % (16 × 16), 98 % (30 × 30) | §III-B |
| aperture / calc. near field | 2.9 mm / 8.3 mm (16 × 16); 5.7 mm / 29.4 mm (30 × 30) | Table II |
| bandwidth | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5A sheet | piezo.com T120-A4NO-2929 | array active layer | 510 µm, pre-poled, Ni electrodes | §II-D2 |
| conductive | pressure-sensitive ACF | Adhesives Research ARclad 9032-70 | PZT-to-pad bond | 25 µm, 60 °C hand-roll 1 min | §II-D2 |
| conductive | silver paste | Alfa Aesar 42469 | ground foil + wire attach | not reported | §II-D2, §II-D3 |
| conductive | aluminium film | not reported | common ground plane | 25 µm | §II-D2 |
| cable-connector | tungsten wire | not reported | drive leads | 50 µm, 99.95 %, annealed | §II-D3 |
| silicone-encapsulant | PDMS | Dow Corning Sylgard 184 | encapsulation + cavity fill | 125 °C 20 min, 1.4 mm total | §II-D1, §II-D3 |
| housing-3dprint | photopolymer resin | Moiin Tech Clear on Asiga Max X | PDMS mould, curved holder | 8.8 mm radius holder | §II-D3, §II-E |
| other | polyimide | Fujifilm Durimide 7520, LTC9305 | flexible substrate, insulation | 10 µm + 2.5 µm, 350 °C cure | §II-D1 |
| other | AlSi 1 % metallisation | sputtered | pads and traces | 500 nm, 5–20 µm traces | §II-D1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 3.3 MHz is in band and the STHV748 would deliver ~18× the 10 Vpp used here (more pressure, but stress on ACF/pillars). Each 133 µm × 133 µm × 510 µm pillar is well under 1 pF, so receive into an AD8334 is hopeless per element; even all 256 shorted the array is only of order 0.1 nF (*inference*, PZT-5A εr ≈ 1800). The substrate needs a cleanroom; the takeaway for us is the ACF hand-roll at 60 °C + 30 %/80 % two-sided dicing at 0.3 mm/s, which also works on an ordinary fine-pitch PCB (cf. xue2023vagus).

## Gaps / not reported
Electrical impedance, bandwidth, pulse length, receive sensitivity, crosstalk, per-element operation (all pads shorted), ACF contact resistance.
