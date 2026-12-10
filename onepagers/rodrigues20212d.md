# rodrigues20212d — 4 × 4 1–3 piezocomposite 2-D array (480 kHz) for underwater 3-D imaging

**Source:** Rodrigues, de Oliveira, Matuda, Buiochi, 2021, *Sensors* 21:3501, doi:10.3390/s21103501 · PDF `data/articles/rodrigues20212d.pdf` (not in git)
**Type:** array (2-D, 16 elements) · **Band:** 480 kHz · **DIY relevance:** ★★★ (process), band below our 1–10 MHz target

## In one sentence
A fully described, low-tech 2-D array build: a commercial Ferroperm Pz37 plate diced and filled twice with Araldite into 16 five-mm 1–3 composite elements, alumina-epoxy λ/4 matching lapped to 1.5 mm, air vs epoxy backing compared, and 330 µH series inductors to tune each ~1.2 kΩ element — directly scalable in frequency to our band.

## Build intel
- **Piezo:** Ferroperm Pz37 plate, 500 kHz, 2.8 mm thick, 20.6 mm square (Fig. 1). Pz37 chosen for low Z (18 MRayl) (§2.1). Diced to 4 × 4, pitch 5.2 mm (1.7 λ), 5 mm elements, kerf 0.2 mm with a 150 µm Buehler blade (vibration widens the cut) on an ISOMET 4000: 5000 rpm, 2.5 mm/min feed, water lubricated (§3). Second dice-and-fill: 9 pillars per element, 1.53 mm pillars at 1.73 mm steps, **leaving a 0.2 mm uncut over-layer every two cuts** to keep the original electrodes and pillar positions; pillar aspect 0.55, ceramic volume fraction 78 % → composite Z ≈ 15.2 MRayl (§2.1, §3, Fig. 4).
- **Kerf filler:** Huntsman Araldite GY 279 + Aradur 951, low viscosity, ~3 MRayl; leakage stopped by a thin phenolic plate dam held with wax/melted paraffin around the array (§2.1, §3).
- **Electrodes & wiring:** ground face: all pillar electrodes joined with Chemtronics CW2400 conductive epoxy; signal face keeps the original electrode per element; 0.15 mm enamelled wire soldered to each element and to a connector board (§3, Fig. 8a). Element aspect ratio 1.78 would be lateral-mode prone as monolithic — reason for the 1–3 sub-dicing (§2.1).
- **Matching layer(s):** alumina powder in the same GY 279 epoxy, **30 vol %** → 4.8 MRayl (geometric mean of water and composite), c 3003 m/s, λ/4 = 1.5 mm; cast on the ground electrode, cured, then hand-ground on a Struers Tegramin-25 to 1.5 mm; avoid bubbles (§2.2, §3, Fig. 5, Fig. 7). Sayers–Tait model used to pick the fraction (§2.2).
- **Backing:** T1 = air, closed with an acrylic plate glued with silicone; T2 = 20 mm Araldite AW 106 + HV 953U (2300 m/s, 2.5 MRayl) (§3, Table 2). Air backing gave +2.6 dB echo and slightly more bandwidth (§4, Table 3). Air backing risks collapse at depth (§2.2).
- **Housing & sealing:** foam tape strips bonded with Loctite instant adhesive (§3). Soft housing caused edge elements to be weaker ("apodization") — likely unrestrained lateral modes (§4, Fig. 16).
- **Electrical:** abs Z at resonance in air 4058 Ω ∠−31° (T1), 5128 Ω ∠−44° (T2); **in water** 1261 Ω ∠−80° at 536 kHz and 1230 Ω ∠−82° at 540 kHz (§4). Series inductor L = X/(2πf0) computed 369 / 359 µH; standard 330 µH ± 10 % axial inductors used → abs Z ≈ 135–142 Ω at ~585 kHz, phase ≈ 0 (§3, §4, Fig. 12). Always measure impedance in water, not air (§4).
- **Process tips & pitfalls:** fc dropped from 500 → 480 kHz after conversion to 1–3 (§4). Claim: kerf width variations are negligible for reproducibility; same ceramic/epoxy/mixtures are what matter (§4).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 479 ± 5 kHz (T1), 480 ± 6 kHz (T2) | Table 3 |
| −6 dB bandwidth | 54 ± 1 % (T1 air), 50 ± 2 % (T2 epoxy) | Table 3 |
| pulse-echo amplitude, brass plate at 50 mm | 2.16 ± 0.36 Vpp (T1), 1.60 ± 0.26 Vpp (T2) | Table 3 |
| drive | Panametrics 5077PR, −100 V square pulse, 1 µs, 0 dB gain | §4 |
| angular resolution (calc.) | 8.7° | Table 3 |
| crosstalk / insertion loss | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | soft PZT plate | Ferroperm Pz37 | 1–3 composite active phase | 18 MRayl, 500 kHz plate, 2.8 mm thick | §2.1, Fig. 1 |
| epoxy-adhesive | low-viscosity epoxy | Huntsman Araldite GY 279 + Aradur 951 | kerf filler, matching binder | ~3 MRayl | §2.1, §3 |
| conductive | conductive epoxy | Chemtronics CW2400 | common ground electrode across pillars | not reported | §3 |
| matching | alumina powder in GY 279 | powder supplier not reported | λ/4 matching layer | 30 vol %, 4.8 MRayl, 3003 m/s, 1.5 mm | §2.2, §3 |
| backing | epoxy | Huntsman Araldite AW 106 + HV 953U | T2 backing, 20 mm | 2.5 MRayl, 2300 m/s | Table 2, §3 |
| backing | air + acrylic plate | not reported | T1 air backing | ~400 rayl | Table 2, §3 |
| silicone-encapsulant | silicone glue | not reported | seal acrylic back plate | not reported | §3 |
| housing-3dprint | foam tape | not reported | soft housing | lowers edge-element output | §3, §4 |
| epoxy-adhesive | cyanoacrylate | Loctite instant adhesive | bond housing strips | not reported | §3 |
| cable-connector | enamelled copper wire | not reported | element leads | 0.15 mm diameter | §3 |
| other | axial inductors | not reported | series tuning per element | 330 µH ± 10 % | §3, §4 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Their drive (−100 V unipolar 1 µs pulse) is within reach of the STHV748 at ±90 V, and the series-inductor trick (abs Z ~1.2 kΩ → ~140 Ω) is exactly what our AD8334 receive path needs (the inductor sits in series for both Tx and Rx). 480 kHz is below our band and needs a long 1 µs half-period pulse; scaling the same recipe to 2–5 MHz means a 0.3–0.7 mm Pz37 (or PZ27) plate, ~10× finer dicing (≈50 µm kerf blade) and a 150–380 µm alumina-epoxy layer (*inference*, λ/4 = 3003/(4f)).

## Gaps / not reported
Alumina particle size/supplier; cure schedules; plate electrode type; crosstalk; transmit pressure; per-element capacitance (C0); hydrostatic durability of the air backing.
