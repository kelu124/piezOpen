# hou2026rca — Row-column-addressed (RCA) 2D arrays: PMN-PT 1-3 and PZT "1-3-2" composites on flex (PhD thesis)

**Source:** Hou Shilin, 2026, *PhD thesis, The Hong Kong Polytechnic University (Dept. Applied Physics)*, "Fabrication and Application of Advanced 2D Array Ultrasound Transducers", no DOI · PDF `data/articles/hou2026rca.pdf` (not in git)
**Type:** array (2D, row-column) · **Band:** 2.4–13 MHz (prototypes at 12.5, 8.15, 4.8 MHz) · **DIY relevance:** ★★☆

## In one sentence
The thesis gives three RCA (128 + 128 channel) array recipes. Each uses a diced composite with Epo-Tek 301 kerf fill, flex circuits glued to the electrodes with **M-Bond 610 epoxy at 35–45 °C**, an alumina/epoxy backing and a diamond-epoxy + Epo-Tek 301 double matching layer. The "1-3-2" trick keeps the ceramic's own fired electrode continuous along each row or column, so no sputtering is needed.

## Build intel
- **Piezo (ch. 2, 13 MHz):** PMN-0.28PT single crystal, 1-3 composite. 12 µm blade (DAD3220), "secondary cutting": first pass at 120 µm pitch leaves 88 µm pillars, then fill, cure, polish and re-cut to 47 µm pillars. Kerf 15 µm in text, 13 µm in Table II. Depth 75 µm. Volume fraction 0.56 (text) vs 0.61 (Table II) (§2.1.1, Table II). Kerf rule: d ≤ Vs/(4√2·f) keeps lateral modes > 2× thickness mode (§2.1.1 Eq. 1).
- **Piezo (ch. 3, 8 MHz):** PZT-5H with fired silver electrodes, 180 µm. Diced at 120 µm pitch with a 25 µm blade (DISCO Z09-SD4500-Y1-90), kerf ≈ 30 µm, depth 180 µm. Rods 90 × 90 µm. The un-diced part should be < 10 % of thickness and w/t < 0.6 (§3.1.1, Table IV).
- **Piezo (ch. 4, 4.8 MHz):** L-145N high-permittivity ceramic with Ni electrodes, 330 µm. 40 µm blade at 200 µm pitch, depth 300 µm. Kerf 40 µm (text) vs 43 µm (Table V). w/t 0.48, VF 0.62 (§4.1.1, Table V). The text says "dice the PZT-5H" here, which looks like a copy-paste error. Table V is titled "8 MHz".
- **Electrodes & wiring:** 2D is made from two orthogonal 1D dicings: rows → fill → bond 2 flexes → backing → flip → dice columns → fill → bond 2 more flexes (§3.1.1, §4.1.1). Each flex carries 64 traces, aligned under an optical microscope. **M-Bond 610** (Micro-Measurements) bond, clamped ≥ 24 h at 45 °C (ch. 2) or 35 °C (ch. 3–4) (§2.1.1, §3.1.1, §4.1.1). Ch. 2 uses sputtered Cr/Au 50/100 nm after poling (§2.1.1). Electrode-strip resistance after division: fired-Ag 1-3-2 goes 0.1 → 1.3 Ω, sputtered 1-3 goes 14 → 153.5 Ω (Fig. 3.2). The §3.2.1 text lists the values in an order that swaps them.
- **Backing:** 5 µm alumina powder + epoxy, 5 mm thick (Tables II, IV, V). Ch. 4 adds a second layer of 20 µm tungsten powder + epoxy (§4.1.1), which Table V does not list. Ratios not reported.
- **Matching layers:** Souquet double layer. Targets 8.1 and 3 MRayl for Zp = 23.4 MRayl into water (§2.1.1). ML1 = diamond powder (1–2 µm in ch. 2, 3–4 µm in ch. 3–4) in epoxy, centrifuged/cast at 3000 rpm for 15 min, RT cure overnight, polished. ML2 = pure Epo-Tek 301, cast and polished. Thicknesses ML1/ML2: 75/51 µm (13 MHz), 125/83 µm (8 MHz), 205/140 µm (4.8 MHz) (Tables II, IV, V). Velocities: diamond-epoxy 3900 m/s, Epo-Tek 301 2650 m/s (Table II). Diamond loading fraction not reported.
- **Kerf filler:** Epo-Tek 301, vacuum degassed, cured ≥ 24 h at 35 °C (ch. 2) or 23 °C (ch. 3–4) (§2.1.1, §3.1.1, §4.1.1).
- **Array specifics:** 128 + 128 channels. 120 µm pitch and 15.36 mm aperture (13 and 8 MHz), 200 µm pitch and 25.6 mm aperture (4.8 MHz) (Tables). The 8 MHz crosstalk is quoted as "26.2 dB" at fc, presumably −26.2 dB (§3.2.1, Fig. 3.4f). The thesis admits residual lateral crosstalk in 1-3-2 (§5.1).
- **Process tips & pitfalls:** Vpp spread between channels came from uneven M-Bond 610 bond lines. Mismatch with the PiezoCAD simulation came from dicing accuracy and adhesive thickness (§3.2.1). Also built: 2.4 MHz RCA (transcranial), transparent PZN-PT RCA, and a 45°-bent linear-convex 4 MHz RCA. These are figures only (§5.2).

## Measured performance
| quantity | value | locator |
|---|---|---|
| 13 MHz PMN-PT: fc / −6 dB BW | 12.5 ± 0.3 MHz / 81.7 ± 2.1 % (256 ch) | §2.2.1, Fig. 2.9 |
| 13 MHz: fr, Z at fr, kt | 9.5 ± 0.2 MHz, 45.2 ± 2.9 Ω, kt 0.86 | §2.2.1 |
| 13 MHz: two-way IL | −30.4 dB | §2.2.1 |
| 8 MHz PZT-5H 1-3-2: fc / BW / Vpp | 8.15 ± 0.23 MHz / 69.2 ± 3.6 % / 1.31 ± 0.13 V | §3.2.1 |
| 8 MHz: fr, Z at fr, kt | 7.48 ± 0.15 MHz, 45.9 ± 3.1 Ω, kt 0.72 | §3.2.1 |
| 8 MHz: two-way IL, crosstalk | −33.7 dB, 26.2 dB (sign as printed) | §3.2.1 |
| 4.8 MHz L-145N: fc / BW | 4.8 MHz / 80 % (one channel) | Fig. 4.2 |
| pulse-echo settings | 5900PR, 1 µJ, 200 Hz PRF, 50 Ω damping | §2.1.2, §3.1.2 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PMN-0.28PT single crystal | not reported | 1-3 composite, 13 MHz | d33 ≥ 1500 pC/N, k33 > 0.85, 75 µm | §2.1.1 |
| piezo | PZT-5H, fired Ag electrode | not reported | 1-3-2 composite, 8 MHz | 180 µm | §3.1.1 |
| piezo | L-145N, Ni electrodes | not reported | 1-3-2 composite, 4.8 MHz | 330 µm | §4.1.1 |
| epoxy-adhesive | Epo-Tek 301 | Epoxy Technology | kerf filler + 2nd matching layer | c 2650 m/s; RT–35 °C cure 24 h | §2.1.1, Table II |
| epoxy-adhesive | M-Bond 610 | Micro-Measurements (Vishay) | flex-to-electrode bond | clamp 35–45 °C, ≥ 24 h | §2.1.1, §3.1.1 |
| matching | diamond powder (1–2 or 3–4 µm) in epoxy | not reported | 1st matching layer | c 3900 m/s, target 8.1 MRayl | §2.1.1, Table II |
| backing | 5 µm alumina powder in epoxy | not reported | backing block, 5 mm | ratio not reported | Tables II, IV, V |
| backing | 20 µm tungsten powder in epoxy | not reported | 2nd backing layer (4.8 MHz) | ratio not reported | §4.1.1 |
| conductive | Cr/Au sputtered 50/100 nm | VNANO sputter system | electrodes on PMN-PT 1-3 | strip R up to 153.5 Ω after division | §2.1.1, Fig. 3.2 |
| cable-connector | custom 64-trace flex circuits (×4) | not reported | row/column interconnect | n/a | §2.1.1, §3.1.1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Elements of ~45 Ω at resonance match the STHV748 output and the AD8334 input well. The authors drive at 25 V on a Verasonics (§3.1.3), so ±90 V is ample. The full RCA needs 256 channels. With 4 TX/RX channels only a mux'd row/column scan would work, so the useful takeaways are the recipes: the M-Bond 610 flex bond at ≤ 45 °C and the fired-electrode 1-3-2 sub-dicing trick that avoids sputtering. The 4.8 MHz L-145N stack (200 µm pitch, 40 µm kerf, 205/140 µm diamond-epoxy/301 matching) is in our band and is the most relevant numerical template.

## Gaps / not reported
Powder loading ratios for backing and matching layers, matching-layer Z measured, flex stack-up and supplier, piezo suppliers, crosstalk method details, yield, 4.8/2.4 MHz IL and impedance.
