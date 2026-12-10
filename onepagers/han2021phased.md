# han2021phased — 64-element 9 MHz 1–3 PZT-5H phased array with "encase" wrap-around ground on a flex

**Source:** Z. Han, N. Wang, Z. Li, X. Zhu, Y. Chen, X. Jian, Y. Cui, 2021, *Frontiers in Materials* 8:663926, doi:10.3389/fmats.2021.663926 (CC BY) · PDF `data/articles/han2021phased.pdf` (not in git)
**Type:** array (phased, catheter) · **Band:** 9 MHz (6.5–11.5 MHz usable) · **DIY relevance:** ★★☆

## In one sentence
A 64-element, 100 µm pitch 1–3 PZT-5H phased array uses a wrap-around ("encase") Cr/Au electrode, so the top ground and the element signals both land on one flex on the back. It is glued with non-conductive Epo-Tek 301 and backed with a 3:7 epoxy:W cast. Measured: −34.5 dB nearest-neighbour crosstalk, 9 MHz, 55 % BW.

## Build intel
- **Piezo:** CTS 3203HD PZT-5H, dice-and-fill 1–3 composite (DISCO DAD3221). Pitch 70 µm, kerf 20 µm (abstract). The design text says pillars "50 µm height, 20 µm width", which is ambiguous. VF 51 %, ground to 170 µm (Design §1–3 Piezocomposite). Lamb-mode rule: fL1 = v/d, fL2 = 2v/d, with v set by the filler's shear velocity (Eq. 1). Composite: c = 3789 m/s, ρ = 4.58 g/cm³, Z = 17.3 MRayl, kt = 0.66 vs 0.55 for bulk PZT-5H, resonance 10.2 MHz (Table 2, Fig. 7).
- **Dicing-angle trick:** elements are cut at **46°** to the pillar grid so each element holds the same pillar volume (50.95 ± 1.61 %). Cutting parallel to the pillar edges causes epoxy "bumps" that crack the Au/Cr electrode (Fig. 2). Pillars get half-cut, which they say is acceptable (Array Acoustic Stack).
- **Electrodes & wiring:** sputtered Au/Cr on both faces, wrapped around the short side ("encase") so the top ground reaches the bottom. The composite is cut to 1.3 × 7.4 mm (Fig. 2B). Stack: polyimide matching layer / composite / flex (PI + Cu foil). Parts are cleaned with acetone and alcohol, bonded with **non-conductive Epo-Tek 301**, cured overnight at 50 °C (Fig. 3). Elements are diced from the flex side with a 15 µm blade, depth "0.12 µm into the centre of the composite" (surely 0.12 mm, a typo) (Fig. 3 text). Pads are soldered to 64 × 48 AWG micro-coax (bundle OD 1.9 mm) leading to 4 L-shaped boards → Verasonics Vantage 128 (Probe Packaging, Fig. 6).
- **Backing:** Epo-Tek 301 + tungsten powder, **3:7 by weight**, vacuum-degassed, poured on the back of the flex and cured 12 h at 60 °C. Z = 7.9 MRayl, 0.6 mm thick (Fig. 3 text, Table 1). The authors blame ringing and a bumpy spectrum on the flex layer sitting between backing and composite (Basic Performance).
- **Matching layer:** single polyimide layer, 40 µm, 3.16 MRayl. The flex (Cu + PI) is also 40 µm (Table 1). The authors say one layer limits bandwidth and sensitivity (Basic Performance).
- **Housing & sealing:** cast in Pebax 2533 except the imaging window. 9 F (3 mm) steerable catheter, overall 2 × 7.4 mm (Probe Packaging, Fig. 5D).
- **Array specifics:** 64 elements, pitch 100 µm (λ ≈ 167 µm at 9 MHz in water), kerf 15 µm, element 85 µm × 1.3 mm. Azimuth aperture 6.4 mm (Table 1). Crosstalk −34.5 / −36.4 / −38.9 dB to the 1st/2nd/3rd neighbours at fc. It falls with frequency, and they attribute it to parasitic capacitance (Fig. 10). One-way −6 dB directivity ±30° (Fig. 11).
- **Electrical:** element abs Z at 9 MHz = 288.5 ± 27.2 Ω, phase 72.4 ± 2.9°, so mostly capacitive (Fig. 8). **1.2 µH series inductor** per element for matching. Elements re-poled at 2 kV/cm for 3 min in polarizing fluid before testing (Basic Performance). A 20 mm hand-made probe lead caused a spurious ~6 MHz peak (Fig. 8 text).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | ~9 MHz | Fig. 9B |
| −6 dB bandwidth | ~55 % | Fig. 9B |
| pulse-echo Vpp (DPR500, 330 V, 0 dB gain) | ~150 mV | Fig. 9B |
| two-way insertion loss | 39.1 dB (5 Vpp, 4 cycles, steel target) | Eq. 2 text |
| crosstalk (1st neighbour) | −34.5 dB | Fig. 10 |
| axial / lateral resolution (−6 dB) | 188 / 321 µm | Fig. 13 |
| imaging penetration | wires visible at 100 mm, SNR > 30 dB | Fig. 14 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H | CTS 3203HD (CTS Tianjin) | 1–3 composite ceramic | composite Z 17.3 MRayl, kt 0.66 | Design, Table 2 |
| epoxy-adhesive | Epo-Tek 301 | Epoxy Technology | kerf filler, non-conductive stack bond, backing matrix | cured overnight at 50 °C | Fig. 3 text |
| backing | Epo-Tek 301 + tungsten powder 3:7 wt | not reported | backing 0.6 mm | 7.9 MRayl; 60 °C 12 h | Table 1 |
| filler-powder | tungsten powder | not reported | backing filler | 70 wt % | Table 1 |
| matching | polyimide film | not reported | single λ/4 matching layer | 3.16 MRayl, 40 µm | Table 1 |
| conductive | Au/Cr sputtered wrap-around electrode | not reported | ground + signal electrodes | n/a | Fig. 2–3 |
| cable-connector | custom flex (PI + Cu foil) | not reported | element interconnect | 40 µm | Table 1 |
| cable-connector | 48 AWG micro-coax ×64 | not reported | catheter cable | bundle OD 1.9 mm | Probe Packaging |
| housing-3dprint | Pebax 2533 | Arkema (inference; not stated) | encapsulation | medical grade | Probe Packaging |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Elements are ~290 Ω capacitive at 9 MHz. The 1.2 µH series inductor tunes it out, and something similar would be needed in front of the AD8334 and STHV748. The authors pulse at 330 V for characterisation and at 50 V for imaging, so ±90 V is comfortable. A 64-element array exceeds our 4 channels. The takeaways are the encase wrap-around ground (one flex for all contacts, no ground foil on the front), the non-conductive Epo-Tek 301 bond of composite to flex, and the 3:7 W/epoxy backing (7.9 MRayl). At 9 MHz the 100 µm pitch is beyond DIY dicing. A 2–3 MHz version at ~0.3–0.5 mm pitch is the realistic adaptation.

## Gaps / not reported
Flex supplier and stack-up, Cr/Au thickness, polyimide film source, epoxy:W mixing details, per-element C0, yield, how the ground wrap survives dicing, the cause of the abstract-vs-text pillar dimension mismatch.
