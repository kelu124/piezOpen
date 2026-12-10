# troge2010properties — photocured epoxy blends and fillers for matching layers (0.88–6.25 MRayl)

**Source:** A. Trogé, R. L. O'Leary, G. Hayward, R. A. Pethrick, A. J. Mulholland, 2010, *J. Acoust. Soc. Am.* 128(6), 10.1121/1.3483734 · PDF `data/articles/troge2010properties.pdf` (not in git; Strathprints author manuscript, page numbers below are manuscript pages)
**Type:** material (matching layers) · **Band:** measured at 500 kHz · **DIY relevance:** ★★☆

## In one sentence
A data table of UV-cured epoxy formulations: blending rigid Bisphenol-A diglycidyl ether (BisA) with flexible CHDG tunes Z linearly 2.07–3.03 MRayl, Expancel microspheres take it down to 0.88 MRayl and BaSO4 up to 6.26 MRayl, with measured c_l, c_s, density and attenuation — usable as a recipe book for matching-layer Z, keeping in mind the 500 kHz attenuation values.

## Build intel
- **Resin system:** BisA (epoxy equivalent 182–192 g/eq, Huntsman) and 1,4-cyclohexanedimethanol diglycidyl ether (CHDG, Aldrich), cured by a photoacid generator (triarylsulfonium hexafluorophosphate, Aldrich) — no amine hardener (§II, Fig. 1).
- **Recipe:** 20 g monomer + 0.4 g PAG (2 wt %), vacuum degassed; 6.5 g aliquots poured into a PTFE mould (Ø50 mm × 6 mm) and UV-cured at 368 nm, 5 mW/cm² (LIDAM lamp), layer after layer to build thickness (§II, p. 5). Blends with > 49 vol % BisA heated to 60 °C before degassing to drop viscosity (p. 5). Cure time per layer: **not reported**.
- **Mixing rule works:** E, K, G and density follow linear volume-fraction mixing (Eq. 12-13, Fig. 4), so Z of a blend can be predicted from the two end members (Eq. 15, Fig. 5). Attenuation does not: ln(α) falls linearly with BisA fraction over 0–80 % (slopes −0.03783 long., −0.02332 shear) (Fig. 6, p. 17); CHDG's cyclohexane boat-chair relaxation makes it lossy (p. 20).
- **Low-Z (Expancel PVDF hollow spheres in CHDG):** 0.1–0.5 g spheres in 10 g CHDG + 0.2 g PAG → 16–49 vol % (p. 5-6). Pure monomer phase-separated at low loadings → **pre-polymerise the resin** to raise viscosity first (§IV, p. 21). Above 49 vol % polymerisation is inhibited (p. 21).
- **High-Z (BaSO4 8–12 µm in BisA):** 12, 18, 26, 35, 51 g BaSO4 per 20 g BisA + 0.4 g PAG → 13, 19, 25, 31, 39–40 vol % (p. 6, Table 3). **Tungsten could not be used — it inhibited the UV cure** (§V, p. 24). BaSO4 partly inhibits cure too: DSC post-cure peaks at 13–25 vol % → consider a thermal post-cure (§V, p. 26-27).
- **Measurement method worth copying:** through-transmission at 500 kHz in Krytox oil (c 670 m/s, ρ 1870 kg/m³, Z 1.25 MRayl) so shear waves can be excited by rotating the sample; c from cross-correlated time of flight, α by fitting Brekhovskikh transmission coefficients over angle (§III, Eq. 4-11). Transducers: Alba Ultrasound, 500 kHz, 200 kHz BW (p. 8).
- **Internal inconsistencies:** BaSO4 density given as 4100 kg/m³ (p. 6) and 4400 kg/m³ (p. 24); Expancel diameter given as 60 µm (p. 5) and 20–40 µm (p. 21); top BaSO4 fraction 40 % (p. 6) vs 39 % (Table 3); Table 2 headers say 1–5 wt % (consistent with 0.1–0.5 g in 10 g). Treat filler specs as approximate.

## Measured performance
All at 500 kHz, selected rows.

| material | c_l (m/s) | ρ (kg/m³) | Z (MRayl) | α_l (dB/m) | locator |
|---|---|---|---|---|---|
| CHDG homopolymer | 1784.8 | 1157.3 | 2.066 | 573 | Table 1 |
| 50 % BisA / 50 % CHDG | 2246.9 | 1172.4 | 2.634 | 130 | Table 1 |
| BisA homopolymer | 2568.3 | 1177.9 | 3.025 | 35 | Table 1 |
| CHDG + 49 vol % Expancel | 1486.7 | 595 | 0.885 | 1303 | Table 2 |
| BisA + 13 vol % BaSO4 | 2368.4 | 1624.8 | 3.84 | 63 | Table 3 |
| BisA + 39 vol % BaSO4 | 2519.2 | 2486.6 | 6.26 | 200 | Table 3 |

Shear velocity in BisA 1092.7 m/s, CHDG 766.3 m/s; Tg 62 °C (BisA) to 23 °C (CHDG) (Table 1).

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| epoxy-adhesive | BisA diglycidyl ether, UV-cured | Huntsman (resin), Aldrich (PAG) | high-c matrix | c 2568 m/s, ρ 1178 kg/m³, Z 3.03 MRayl, 35 dB/m @0.5 MHz, Tg 62 °C | Table 1, §II |
| epoxy-adhesive | CHDG diglycidyl ether, UV-cured | Aldrich | flexible low-Z matrix | c 1785 m/s, ρ 1157 kg/m³, Z 2.07 MRayl, 573 dB/m @0.5 MHz, Tg 23 °C | Table 1, §II |
| other | triarylsulfonium hexafluorophosphate PAG | Aldrich | photo-initiator | 2 wt %, 368 nm, 5 mW/cm² | §II |
| filler-powder | Expancel PVDF hollow microspheres | Boud Minerals | Z reducer | 60 kg/m³; 16–49 vol % → Z 1.75–0.885 MRayl | §II, Table 2 |
| filler-powder | barium sulphate 8–12 µm | Boud Minerals | Z raiser (UV-transparent) | 13–39 vol % → Z 3.84–6.26 MRayl | §II, Table 3 |
| matching | BisA/CHDG blends | in-house | tunable λ/4 layer | Z 2.07–3.03 MRayl, linear in blend fraction | Table 1, Fig. 5 |
| other | Krytox perfluoropolyether oil | DuPont | measurement couplant | c 670 m/s, ρ 1870 kg/m³, Z 1.25 MRayl | §III |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — A materials paper; nothing to drive. For a PZT disc into water (Z ≈ 34 → 1.5 MRayl) the single-layer optimum (Eq. 1, Desilets) is ≈ 4–7 MRayl, reachable with ~15–35 vol % BaSO4 in BisA. Attenuation at 1–10 MHz will be higher than these 500 kHz figures (paper says α rises with frequency, p. 11), but a λ/4 layer at 5 MHz is only ~0.12 mm so BisA-based layers stay low-loss; avoid CHDG-rich blends. A thermally cured amine epoxy with BaSO4 is the obvious off-the-shelf substitute — the UV route matters mainly for thin, layer-by-layer graded matching.

## Gaps / not reported
UV exposure time per layer and achievable minimum layer thickness; any data above 500 kHz; bond strength to PZT; no transducer built.
