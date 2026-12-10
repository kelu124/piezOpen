# fang2016anodic — anodic-alumina (AAO) template / epoxy 1-3 matching layer, 12 MHz PZT-5A

**Source:** H. J. Fang, Y. Chen, C. M. Wong, W. B. Qiu, H. L. W. Chan, J. Y. Dai, Q. Li, Q. F. Yan, 2016, *Ultrasonics* 70, 10.1016/j.ultras.2016.04.003 · PDF `data/articles/fang2016anodic.pdf` (not in git; accepted manuscript, CC BY-NC-ND, page numbers = manuscript pages)
**Type:** single element / material (matching layer) · **Band:** ~12 MHz · **DIY relevance:** ★☆☆

## In one sentence
A commercial anodic aluminium oxide membrane (200 nm pores) vacuum-infiltrated with diluted Epo-Tek 301 gives a 1-3 alumina/epoxy matching layer with ~58 vol % alumina and Z 9.5 MRayl — a loading hard to reach with powder/epoxy — used as layer 1 of a two-layer stack on a 2 × 2 mm, 11.6 MHz PZT-5A element (68 % BW, −22.7 dB IL).

## Build intel
- **Piezo:** PZT-5A plate, 2.0 × 2.0 mm, 170 µm thick, re-poled at 30 kV/cm, 120 °C, 15 min in silicone oil (§2.1, §2.2). Properties: ε33S/ε0 850, kt 0.51, ρ 7760 kg/m³, c 4500 m/s, N 1900 Hz·m, Z 34.9 MRayl (Table 1).
- **Design:** two λ/4 layers from KLM optima Z1 = (Zc⁴Zm³)^(1/7) = 9.1, Z2 = (Zc Zm⁶)^(1/7) = 2.4 MRayl for Zc 34.9, Zm 1.5 (Eq. 1-2, §2.1). PiezoCAD predicted fc 11.2 MHz, 70 % BW (§2.1, Fig. 2). (The KLM formula is cited to ref. [20], which is actually troge2010properties — a citation slip.)
- **Matching layer 1 (AAO-epoxy):** commercial AAO template (Lesson Nano Technology Co.) soaked in Epo-Tek 301 diluted with acetone, vacuum-pumped to remove trapped air, cured overnight, lapped to λ/4 (§2.2). Pores ~200 nm, nearly all filled; epoxy nanofibres seen twisted/peeled in SEM (§2.1, §3, Fig. 1b). Alumina fraction 58 % from rule of mixtures (Eq. 8, §3); ρ 2745 kg/m³, c 3460 m/s, Z 9.5 MRayl (Table 2). Z can be raised by smaller pores / pitch (§3). Final layer thicknesses: **not reported in text** (Fig. 1a schematic is blank in this manuscript copy).
- **Matching layer 2:** Epo-Tek 301 cast on layer 1, cured, lapped to λ/4; ρ 1048 kg/m³, c 2640 m/s, Z 2.8 MRayl (§2.2, Table 2).
- **Backing:** Epo-Tek 301 + tungsten powder + microbubbles, Z 6.5 MRayl (ρ 3570 kg/m³, c 1820 m/s), cast directly on the rear electrode to fill a metal housing (§2.1, §2.2, Table 2). Ratios and attenuation: **not reported** (recipe referenced to their ref. [23]).
- **Electrodes & wiring:** rear electrode bonded to a copper wire → BNC; front electrode 500 nm Cr/Au sputtered over the element onto the metal housing as ground; the pre-made matching stack bonded on top under ~20 kPa from a metal weight (§2.2).
- **Why AAO:** powder/epoxy above ~40 vol % traps bubbles and wets poorly; at > 10 MHz particle scattering and non-uniformity hurt thin (20–200 µm) layers (§1, §3).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 11.6 MHz (sim. 11.2) | §3, Fig. 4 |
| −6 dB bandwidth | 68 % (sim. 70 %) | §3, Fig. 4 |
| two-way insertion loss | −22.7 dB (20-cycle burst at fc, 1 MΩ receive) | §2.2, §3 |
| fr / fa, keff | 12.5 / 14.5 MHz, 0.51 | §3, Fig. 3 |
| abs Z at fr | ≈ 52 Ω (read off plot), phase ≈ −30° max | Fig. 3 |
| axial / lateral −6 dB resolution | 192.5 µm / 810 µm | §3, Fig. 5 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5A plate | not reported | active element | 2 × 2 mm × 170 µm, Z 34.9 MRayl, c 4500 m/s, kt 0.51, ε33S/ε0 850 | Table 1, §2.2 |
| matching | AAO template / epoxy 1-3 composite | Lesson Nano Technology Co. (AAO) | first λ/4 layer | ~58 vol % alumina, 200 nm pores, ρ 2745 kg/m³, c 3460 m/s, Z 9.5 MRayl | §2.1-2.2, Table 2 |
| epoxy-adhesive | Epo-Tek 301 | Epoxy Technology | 2nd matching layer, infiltrant, backing matrix | ρ 1048 kg/m³, c 2640 m/s, Z 2.8 MRayl; thinned with acetone for infiltration | §2.2, Table 2 |
| backing | Epo-Tek 301 + W powder + microbubbles | in-house | backing | ρ 3570 kg/m³, c 1820 m/s, Z 6.5 MRayl; ratios not reported | §2.1, Table 2 |
| conductive | sputtered Cr/Au | not reported | front electrode to housing ground | 500 nm | §2.2 |
| cable-connector | copper wire + BNC | not reported | signal lead | — | §2.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Out of our band and the AD9633 at 64 MSPS would undersample a 12 MHz echo only marginally (Nyquist 32 MHz, fine), but the element is tiny. Electrically it is benign: ~52 Ω at resonance, so it sits directly on 50 Ω without tuning; their own imaging front end used a 96 Vpp bipolar TC6320 MOSFET pulser at 12 MHz (§2.2) — the same class as the STHV748 at ±48 V. For 1–10 MHz builds the AAO idea is less needed (λ/4 layers are 70–700 µm and powder/epoxy works), and AAO membranes are typically ≤ 100 µm thick, so they fit mainly ≥ 10 MHz (*inference*).

## Gaps / not reported
Matching layer thicknesses, AAO membrane thickness and supplier part number, backing ratios and attenuation, attenuation of the AAO layer, housing dimensions, focusing (natural focus only), bond-line thickness.
