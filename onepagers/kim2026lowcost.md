# kim2026lowcost — PVDF transducer with Al electrodes and FDM-printed ABS housing (24.5 MHz, 6.74 USD)

**Source:** H. Kim, W. Jin, D.-K. Kim, J. Kim, J. Park, 2026, *Biosensors* 16, 455, 10.3390/bios16090455 · PDF `data/articles/kim2026lowcost.pdf` (not in git)
**Type:** single element (focused, PVDF) · **Band:** 24.5 MHz (out of our 1–10 MHz band) · **DIY relevance:** ★★☆

## In one sentence
A press-focused 18 µm PVDF film (pre-metallised with Al instead of Au) in a 3D-printed ABS block, backed with Epo-Tek 301, wired with conductive epoxy and sealed with 6 µm Parylene C, matches a gold/copper-housing twin in bandwidth (60.9 vs 62.6 %) at one third the cost and one seventh the weight, but loses ~7 dB SNR, partly from lack of shielding.

## Build intel
- **Piezo:** PolyK PVDF-P0018, 18 µm, pre-metallised both sides with ~100 nm Al (APUT) or Au (GMUT reference); cut to Ø6 mm discs (§2.1-2.2). Measured electrode thickness 110 nm Al / 99 nm Au; sheet resistance 0.80 ± 0.03 vs 0.69 ± 0.04 Ω/sq (§3.1, Fig. 3). Al film sheet price 250 vs 450 USD for Au (Table 1).
- **Housing:** FDM-printed ABS block 26 × 12 × 5 mm with an Ø8 mm aperture and side screw holes; reference is CNC copper of identical design (§2.2). ABS housing 4.22 USD (outsourced print quote) vs 11.63 USD copper (Table 1).
- **Electrodes & wiring:** top electrode → signal wire with Chemtronics CW2400 silver conductive epoxy, cured 65 °C / 10 min (low enough to avoid PVDF depoling and ABS deformation); same epoxy fixes an MMCX female connector (§2.2). Ground on the plastic housing: a thin trace of the conductive epoxy from the edge of the bottom Al electrode along the housing to the connector (§2.2). (GMUT instead sputters 50 nm Cr + 100 nm Au to tie the electrode to the copper housing: Ar 45 sccm, 5 mTorr, Cr 100 W ~460 s, Au 80 W ~430 s.)
- **Backing:** degassed Epo-Tek 301 poured into the housing behind the film, cured 65 °C / 2 h; it also locks the film to the housing (§2.2). 0.34 g per device (Table 1).
- **Lens / focusing:** press-focusing: device heated to 65 °C, Ø30 mm steel ball pressed repeatedly onto the film over the Ø8 mm hole with a jig, cooled in the jig → spherical concave aperture, F = 15 mm, effective D ≈ 5.96 mm (F# ≈ 2.5) (§2.2, §2.5).
- **Sealing / matching:** Parylene C, 15 g dimer in an SCS PDS 2010, ~6 µm conformal coat, coax region masked; serves as insulation and matching layer (§2.2).
- **Pitfalls:** plastic housing gives no EMI shield — a grounded copper-foil wrap cut RMS noise 9.7 → 5.1 mV and lifted SNR 11.6 → 17.1 dB, still short of the copper housing (§4, Fig. S1). APUT capacitance rose 128.7 → 139.9 pF (+8.7 %) in the first 10 min of pulsing then stabilised (§3.6, Fig. 7a).

## Measured performance
| quantity | value (APUT Al/ABS ; GMUT Au/Cu) | locator |
|---|---|---|
| centre frequency | 24.5 ; 21.8 MHz | §3.3, Fig. 4 |
| −6 dB bandwidth | 60.9 ; 62.6 % | §3.3 |
| echo Vpp (quartz reflector at 15 mm) | 146.8 ; 175.2 mV | §3.3 |
| single-shot SNR (16 avg − 12 dB) | 13.2 ; 20.5 dB | §3.3, Eq. 2 |
| axial / lateral FWHM | 51 / 152 µm ; 56 / 172 µm | §3.4 |
| capacitance | 128.7 → 139.9 pF (APUT) | §3.6 |
| material cost / weight | 6.74 USD, 1.6 g ; 19.57 USD, 11.3 g | Table 1 |
| insertion loss, pulser voltage | not reported (JSR DPR300 settings not given) | §2.3 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PVDF film, Al-metallised | PolyK PVDF-P0018 | active element | 18 µm, Ø6 mm, ~110 nm Al, 0.80 Ω/sq | §2.1, §3.1 |
| piezo | PVDF film, Au-metallised | PolyK PVDF-P0018 | reference element | 18 µm, ~99 nm Au, 0.69 Ω/sq | §2.1, §3.1 |
| conductive | silver conductive epoxy | Chemtronics CW2400 | signal and ground connections | cure 65 °C 10 min | §2.2 |
| epoxy-adhesive | Epo-Tek 301 | Epoxy Technology | backing and film fixation | degassed, cure 65 °C 2 h | §2.2 |
| housing-3dprint | ABS, FDM printed | outsourced print | housing | 26 × 12 × 5 mm, ρ ≈ 1.05 g/cm³, 4.22 USD | §2.2, §3.2 |
| silicone-encapsulant | Parylene C | SCS PDS 2010 coater | insulation + matching | ~6 µm, 15 g dimer | §2.2 |
| cable-connector | MMCX female coax connector | not reported | RF connector | 2.00 USD | §2.2, Table 1 |
| conductive | sputtered Cr/Au (reference only) | Juwon Tech sputter | ground link to Cu housing | 50 nm Cr + 100 nm Au | §2.2 |
| other | copper foil wrap | not reported | EMI shield on plastic housing | noise 9.7 → 5.1 mV | §4 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Not usable as-is: 24.5 MHz exceeds the AD9633 Nyquist (32 MHz at 64 MSPS) margin and the AD8334 bandwidth is tight; a 130 pF PVDF element is ~50 Ω reactive at 24 MHz but PVDF is a weak transmitter. What transfers to 1–10 MHz builds: FDM housings work if wrapped in grounded copper foil (EMI is the real cost); Al-metallised PVDF and CW2400 at 65 °C for cheap connections; Parylene C as sealant; ball press-focusing for PVDF receivers. A 1–10 MHz PVDF element would need ~110–200 µm film and would be a poor transmitter at ±90 V — better as a receive-only hydrophone/element.

## Gaps / not reported
Pulser energy/voltage and receiver gain, electrical impedance numbers (only plotted for bare films), insertion loss, reproducibility over several builds, water-immersion lifetime of the parylene-sealed ABS.
