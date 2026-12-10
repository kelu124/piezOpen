# zhu2022increasing — AC poling (ACP) of 1-3 composites for 3 MHz transducers, plus W/Pb/Al2O3-epoxy Z curves

**Source:** K. Zhu, J. Ma, Y. Liu, B. Shen et al. (R. Zhang group, Harbin IT), 2022, *Micromachines* 13, 1715, 10.3390/mi13101715 · PDF `data/articles/zhu2022increasing.pdf` (not in git)
**Type:** single element / piezo process (poling) · **Band:** 3 MHz · **DIY relevance:** ★★☆

## In one sentence
Poling diced 1-3 PZT-5H and PMN-30PT composites with a few cycles of low-frequency triangular AC instead of DC raises d33 / kt (PZT 510 → 661 pC/N, 0.66 → 0.75) and turns 3 MHz Ø10 mm transducers from 89.8 % to 112.1 % BW (PZT) and 107.9 % to 142.8 % (PMN-PT), with ~1 dB better insertion loss; the paper also gives measured Z vs volume fraction for W-, Pb- and Al2O3-loaded Epo-Tek 301.

## Build intel
- **Piezo:** PZT-5H (Baoding Hongsheng Acoustical Electronics) and PMN-30PT (Shanghai Institute of Ceramics) depoled first in silicone oil at "300 degrees" for 1 h (§3.1; note: hot oil at 300 °C is a fire/flash-point hazard — *inference*), then diced into 1-3: pillars 0.18 × 0.18 mm, kerf 0.07 mm (pitch 0.25 mm), thickness 0.63 mm, aspect 0.28, ≈52 vol % ceramic; kerfs filled with Epo-Tek 301; Au sputtered both faces (§2, §3.1, Fig. 2a). Final element Ø10 mm × 0.63 mm (Table 3).
- **DC poling (reference):** room temperature in silicone oil, PZT 2 kV/mm 30 min, PMN-PT 1 kV/mm 30 min (§3.2).
- **AC poling (ACP):** symmetrical triangular wave from an Agilent function generator, amplified by a Trek 10/40A HV amplifier, room temperature, silicone oil (§2). Optimum (Table 1): PZT-based Ep 2 kV/mm, 16 cycles, 1.25 Hz; PMN-PT-based 0.9 kV/mm, 10 cycles, 10 Hz. Swept Ep 0–3 kV/mm, 1–20 cycles, 0–20 Hz, 10 samples per condition (§3.2). Higher remanent polarisation after ACP in P–E loops (Fig. 3a,d).
- **Acoustic layers:** filler/epoxy (Epo-Tek 301) mixes, 0–30+ vol %, stirred, vacuum 10 min, cured 24 h, then cut and lapped (§2). Z rises roughly linearly with filler: at ~35 vol % W ≈ 11.5, Pb ≈ 8, Al2O3 ≈ 6.5 MRayl (Fig. 4a). Powders: 100 nm Al2O3, 5 µm Pb, 5 µm W (§2).
- **Backing:** W/epoxy "compressed to the limit by centrifugation" → Z 11.5 MRayl, c 1758 m/s, ~12 dB/cm @3 MHz, 30 mm thick, Ø11 mm (§3.3, Table 3). PiezoCAD: BW rises steeply with backing Z (≈110 % at 3 MRayl → ≈155 % at 15 MRayl) while IL only drops ~3 dB (Fig. 4b).
- **Matching layers (two λ/4, Al2O3/epoxy, Ø15 mm):** inner (on piezo) Z 6.5 MRayl, c 3245 m/s, 0.27 mm; outer Z 3.8 MRayl, c 2144 m/s, 0.18 mm; both ~1 dB/cm @3 MHz (Table 3, Fig. 4c — the paper calls the outer one "layer 1"). Thicknesses check: c/(4·3 MHz) = 0.270 and 0.179 mm. Oddity: an Al2O3-loaded epoxy with c 2144 m/s is slower than neat epoxy (*inference*: possibly porosity or a typo).
- **Assembly:** layers glued to both faces with epoxy, copper wires to the Au electrodes, encapsulated in a metal shell with coax (§2, Fig. 4c-d).
- **Test:** Olympus 5072PR, 2 µJ, 1 kHz, 50 Ω damping, gain 0 (§2).
- **Inconsistencies:** the Conclusions swap the ε33/d33 percentage gains vs §3.2 and Table 2 (Table 2 is self-consistent: PZT ε +16.8 %, d33 +29.6 %; PMN-PT ε +18.6 %, d33 +14.05 %, kt +20.5 %).

## Measured performance
| quantity | value (DCP PZT / ACP PZT / DCP PMN-PT / ACP PMN-PT) | locator |
|---|---|---|
| d33 (pC/N) | 510 / 661 / 1238 / 1412 | Table 2 |
| ε33T/ε0 | 2480 / 2896 / 1145 / 1358 | Table 2 |
| kt | 0.66 / 0.75 / 0.73 / 0.88 | Table 2 |
| composite Z (MRayl), c (m/s) | 22.3, 3828 / 22.4, 3855 / 22.4, 3912 / 22.5, 3930 | Table 3 |
| centre frequency | 3.0 / 3.1 / 3.0 / 3.1 MHz | Table 4 |
| −6 dB bandwidth | 89.8 / 112.1 / 107.9 / 142.8 % | Table 4, Fig. 5 |
| two-way insertion loss | −18.8 / −17.6 / −17.0 / −16.1 dB | Table 4 |
| −6 dB axial / lateral resolution | 0.71/6.29, 0.56/5.92, 0.59/5.79, 0.33/4.08 mm | Table 5 |
| min abs Z (bare composite) | a few Ω near fr ≈ 1.6–2.5 MHz (read off plot) | Fig. 3b,c,e,f |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H 1-3 composite | Baoding Hongsheng Acoustical Electronics (ceramic) | active element | Ø10 × 0.63 mm, 0.18 mm pillars, 0.07 mm kerf, ~52 vol %, ACP d33 661 pC/N, kt 0.75 | §3.1, Table 2-3 |
| piezo | PMN-30PT 1-3 composite | Shanghai Institute of Ceramics | active element | same geometry, ACP d33 1412 pC/N, kt 0.88 | §3.1, Table 2-3 |
| epoxy-adhesive | Epo-Tek 301 | Epoxy Technology | kerf filler, layer matrix, adhesive | 24 h cure after 10 min vacuum | §2 |
| filler-powder | tungsten 5 µm | not reported | backing filler | ~35 vol % → Z ≈ 11.5 MRayl | §2, Fig. 4a |
| filler-powder | lead 5 µm | not reported | candidate filler | ~35 vol % → Z ≈ 8 MRayl | §2, Fig. 4a |
| filler-powder | alumina 100 nm | not reported | matching-layer filler | ~35 vol % → Z ≈ 6.5 MRayl | §2, Fig. 4a |
| backing | W/Epo-Tek 301, centrifuged | in-house | backing | Z 11.5 MRayl, c 1758 m/s, ~12 dB/cm @3 MHz, 30 mm | Table 3, §3.3 |
| matching | Al2O3/Epo-Tek 301 (inner) | in-house | λ/4 layer next to piezo | Z 6.5 MRayl, c 3245 m/s, 0.27 mm, ~1 dB/cm | Table 3 |
| matching | Al2O3/Epo-Tek 301 (outer) | in-house | λ/4 layer to water | Z 3.8 MRayl, c 2144 m/s, 0.18 mm, ~1 dB/cm | Table 3 |
| conductive | sputtered Au | not reported | electrodes | thickness not reported | §2 |
| other | metal shell + coax | not reported | housing | — | Fig. 4c-d |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 3 MHz Ø10 mm, 0.63 mm, εT ≈ 2500–2900 gives C0 of order 2–3 nF, i.e. only ~15–30 Ω reactance at 3 MHz and a few-Ω minimum near resonance (Fig. 3): the STHV748 (±90 V, ~2 A class) can drive it but current-limits on a single short spike, and receive SNR into the AD8334 would benefit from a step-up transformer/L-match toward 50 Ω and a T/R switch. The ACP recipe itself is DIY-accessible only with a kV-range HV amplifier (Trek 10/40A); on bought pre-poled PZT plates it does not apply unless one depoles and re-poles.

## Gaps / not reported
Exact filler fractions used for each layer, centrifuge settings, Au thickness, bond-line thickness, electrical impedance of finished transducers, tuning, drive voltage (only 2 µJ), long-term stability/ageing of ACP vs DCP.
