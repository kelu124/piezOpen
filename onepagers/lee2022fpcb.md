# lee2022fpcb — FPCB (polyimide/copper stack) as matching layer + interconnect for a 1D array

**Source:** T. Lee, J. Jung, S.-M. Lee, J. Park, J.-H. Park, K.-W. Paik, H.J. Lee, 2022, *Sensors* 22:5557, doi:10.3390/s22155557 (CC BY 4.0) · PDF `data/articles/lee2022fpcb.pdf` (not in git)
**Type:** array · **Band:** ~1.1–1.7 MHz · **DIY relevance:** ★★★

## In one sentence
A 32-element PZT-5H linear array is ACF-bonded to a multilayer flex PCB. The flex is then folded over the front so that the same part is the signal interconnect, the common ground and a λ/4 matching layer (~6 MRayl). It beats a pressed alumina/epoxy layer on pressure, bandwidth and thickness uniformity.

## Build intel
- **Piezo:** CTS 3203HD PZT-5H plate, 7 mm long × 1 mm thick (design: thickness mode at 1 MHz) (§2.4). Measured without a matching layer: fr = 1.4 MHz, fa = 1.88 MHz (§3.3, Fig. 5a).
- **Electrodes & wiring:** anisotropic conductive film (ACF, H&S Hightech CM-1) laminated on the flex element pads. Pre-bond 3 s at 120 °C and 2.1 MPa to align, then final bond 15 s at 150 °C and 3.8 MPa. A second ACF on the far-end common ground pad is bonded to the top electrodes by folding the flex over the array (§2.4, Fig. S3). A male pin header on the flex plugs into a custom PCB (§2.4, §2.6).
- **Backing:** none. The authors say a highly attenuating backing should be studied next (§3.4.1).
- **Matching layer:** flex stack of 6 alternating PI/Cu layers at **85 vol% PI / 15 vol% Cu**, the highest PI fraction the fab could make (§2.1). Made by the standard process: patterned CCL sheets, stacked and laminated (§2.1). Measured ρ = 2630 kg/m³, c = 2248–2460 m/s, Z = 5.69–6.36 MRayl over 1–5 MHz (§3.1, Fig. 2). Measured thickness 478.4 µm (§3.2). Rule-of-mixture design: ρ = Σxρ, c = √(ΣxE/ρ) (§2.1, Eq. 1–2).
- **Reference matching layer:** 2 µm alumina, 87 wt%, in Sanyu Rec EF-288K42 epoxy. Acetone added, ball-milled, imidazole cure, squeezed in a stainless steel mould. ρ = 3585 kg/m³, Z = 8.5–9.3 MRayl, 537 µm thick (§2.2, §3.1–3.2).
- **Array specifics:** 32 elements, pitch 1100 µm, kerf ("space") 35 µm, diced on UV release film, then UV film removed (§2.4). Elevation 7 mm. Crosstalk was not measured. All 32 elements were driven in parallel for every test (§2.6–2.7).
- **Electrical:** with FPCB: fr1/fa1 = 1.14/1.32 MHz, fr2/fa2 = 1.66/1.95 MHz. With alumina/epoxy: 1.04/1.19 and 1.66/2.01 MHz. Impedance-minimum resonance: 1.4 MHz (FPCB) and 1.66 MHz (alumina) (§3.3, Fig. 5). Abs Z of the 32-in-parallel array is a few tens to a few hundred Ω (Fig. 5 axes). Per-element C0 not reported.
- **Process tips & pitfalls:** the FPCB layer's thickness variation (0.057) is lower than the alumina/epoxy layer's (0.099) (§3.2, Fig. 4; the text says "µm", which looks implausible, perhaps mm). The pressed composite shows random particle clusters (Fig. 3c). The multilayer FPCB gives **two resonance peaks** (§3.4.1).
- **Inconsistencies:** Table 1 gives λ/4 at 1 MHz = 583 µm for the FPCB, but the layer as built is 478.4 µm (§3.2). The pitch is called "half-wavelength in water" (§2.4), yet 1.1 mm is ≈ 1 λ at 1.4 MHz (*inference*).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | ~1.4 MHz (FPCB), 1.66 MHz (alumina) | §3.3 |
| −3 dB bandwidth | 27.4 % none / 34.0 % FPCB / 32.7 % alumina | §3.4.1, Fig. 6e |
| max output pressure (5-cycle, 200 mVpp + RF amp, all elements) | 0.39 / 0.61 / 0.48 MPa | §3.4.1, Fig. 6d |
| hydrophone Vpp | 0.183 / 0.314 / 0.249 V | §3.4.1 |
| max beam intensity | 1.28 / 3.75 / 2.92 W/cm² | §3.4.2, Fig. 7b |
| transmission coeff. (ideal λ/4) | FPCB 0.967–0.993, alumina 0.925–0.965 | Table 1 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H plate 1 mm × 7 mm | CTS 3203HD (CTS Ceramics) | 32-element array | fr 1.4 MHz unloaded | §2.4 |
| matching | polyimide/copper multilayer flex (6 layers, 85/15 vol%) | custom FPCB (CCL lamination) | λ/4 matching + ground + interconnect | rho 2630 kg/m³, c 2250–2460 m/s, Z 5.7–6.4 MRayl, 478 µm | §2.1, §3.1 |
| conductive | anisotropic conductive film | H&S Hightech CM-1 | element-to-flex and ground bond | 120 °C/2.1 MPa/3 s pre-bond; 150 °C/3.8 MPa/15 s final | §2.4 |
| matching | alumina 2 µm 87 wt% in epoxy | Sanyu Rec EF-288K42 + imidazole curing agent | reference matching layer | rho 3585 kg/m³, Z 8.5–9.3 MRayl, 537 µm | §2.2, §3.1 |
| filler-powder | alumina (Al2O3) powder, 2 µm | not reported | filler for reference layer | 87 wt% | §2.2 |
| cable-connector | male pin header on flex | not reported | flex to custom PCB | n/a | §2.4 |
| other | UV release film | not reported | dicing carrier | n/a | §2.4 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — At ~1.4 MHz a 1 mm PZT-5H element of 7 mm × ~1.07 mm has C0 ≈ 100–220 pF (clamped vs free permittivity), so it is a light load for the STHV748 at ±90 V. Per-element abs Z at resonance will be in the kΩ range, so the AD8334 LNA will see a high-impedance source. A series inductor or a short coax helps. The 4 pulser channels allow a 4-element sub-aperture or a multiplexed scan. The real value is the recipe: order a flex whose λ/4 is set by the PI/Cu stack. A stock 2-layer flex (~100–200 µm) gives λ/4 at ≈ 3–5 MHz (c ≈ 2300 m/s), which suits our band. ACF needs a hot press; conductive or thin non-conductive epoxy under pressure is the DIY substitute.

## Gaps / not reported
Per-element impedance, C0, crosstalk, element-to-element uniformity, pulse-echo response, insertion loss, PI/Cu individual layer thicknesses, flex fab house, backing, and anything about steering or imaging.
