# wang2015flexible — Flexible 16-element ~2 MHz array: diced bulk PZT blocks in etched polyimide holes, PDMS-encapsulated

**Source:** Z. Wang, Q.-T. Xue, Y.-Q. Chen, Y. Shu, H. Tian, Y. Yang, D. Xie, J.-W. Luo, T.-L. Ren, 2015, *Sensors* 15:2538–2547, doi:10.3390/s150202538 (CC BY) · PDF `data/articles/wang2015flexible.pdf` (not in git)
**Type:** array (flexible) · **Band:** ~2.2 MHz · **DIY relevance:** ★☆☆

## In one sentence
Diced bulk PZT blocks (1 × 1 mm) are dropped into DRIE-etched holes in an 80 µm spin-coated polyimide film on Ti/Au traces, fixed with silver paste, top-electroded by sputtering, and wrapped in ~1 mm medical PDMS. The result is a flexible, waterproof 16-element ~2.2 MHz array with modest coupling (keff ≈ 0.21) and ~21 % bandwidth. The paper is thin on numbers and internally inconsistent.

## Build intel
- **Piezo:** diced bulk PZT blocks, 1 mm × 1 mm. PZT grade, supplier and block thickness not reported. Device thickness "about 100 µm" (§5). FE material constants: c11 135, c12 67.4, c13 68.1, c33 113, c44 22.2 GPa; e31 −1.86, e33 9, e15 9.8 C/m² (Table 3). The paper says it "works in d31 mode" (abstract, §4), which is odd for a 2 MHz 1 mm block (*inference*).
- **Electrodes & wiring:** spin-coated PI (~10 µm) on a Si wafer, then lithography + sputtered **Ti/Au 20/100 nm** bottom electrode by lift-off. A second thick PI (~80 µm) is DRIE-etched for 100 min through a photoresist mask to open the holes, with continuity checked between the bottom pads. PZT is placed in the holes **with silver paste**, then a sputtered Ti/Au 20/100 nm top electrode is patterned by lift-off, and copper wire is "wire-bonded"/welded to the pads (§3, Fig. 4).
- **Release:** heat the wafer on a hotplate with a little water and peel off the hydrophobic PI film (§3).
- **Housing & sealing:** ~1 mm biomedical-grade PDMS coated top and bottom. It holds the copper wires and makes the device waterproof through "hundreds" of in-water tests (§3, abstract). 100 µm PDMS was chosen over the element (sim.) because a thicker layer cuts displacement (§2). PDMS was rejected as the substrate because sputtering Au on it crushes the film (CTE mismatch) (§2).
- **Backing / matching / lens:** none.
- **Poling:** in PDMS (silicone) fluid at ~120 °C, **400 V DC for 40 min** (§4).
- **Array specifics:** 16 elements, 1 mm × 1 mm, pitch 1 mm (Table 1). That implies zero kerf, which is inconsistent with the hole-in-PI concept. The text gives the element spacing as ~1.5–2 λ (λ ≈ 0.7 mm) and then "about 1.4 cm" (§2, §4). The layout is called a "line array" (Table 4) and "2-dimensional" (§5). Crosstalk not measured.
- **Electrical:** impedance on HP4294A. The plot shows abs Z in the ~100–700 Ω range around resonance (Fig. 5). keff² = 1 − (fs/fa)², giving ≈ 0.21 (§4). The abstract gives 22.25 %.

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency (impedance) | ~2.2 MHz | §4, Fig. 5 |
| centre frequency (16 el., in water) | 2.27 MHz mean, 2.14–2.4 MHz | Table 4 |
| bandwidth | ~21 % (definition not given) | §5 |
| keff | ~0.21 / 22.25 % | §4, abstract |
| receive method | "high frequency microphone" (hydrophone), signal generator drive | §4, Fig. 6 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | diced bulk PZT blocks 1 × 1 mm | not reported | array elements | keff ~0.21 in package | §3, §4 |
| other | spin-coated polyimide (10 µm + 80 µm) | not reported | flexible substrate with etched holes | DRIE 100 min | §3 |
| conductive | Ti/Au 20/100 nm sputtered | n/a | bottom and top electrodes, lift-off | n/a | §3 |
| conductive | silver paste | not reported | PZT-to-bottom-electrode bond | n/a | §3 |
| silicone-encapsulant | biomedical-grade PDMS | not reported | encapsulation, waterproofing | ~1 mm coat | §3 |
| cable-connector | copper wire | not reported | pad leads | n/a | §3 |
| other | PDMS (silicone) oil | not reported | poling bath | 120 °C, 400 V, 40 min | §4 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Electrically easy. A few hundred Ω at ~2 MHz and ±90 V drive is fine. The AD8334 can receive, with a series inductor to cancel C0. Low keff, no matching/backing and a ~21 % band mean weak, ringy pulses. The cleanroom steps (spin PI, DRIE, lift-off) are not DIY. A DIY analogue: PZT dice glued with silver epoxy onto a commercial polyimide flex with pads, topped with a copper-tape or flex ground, then PDMS-cast. Not a priority reference beyond "PDMS encapsulation of a flex array survives water".

## Gaps / not reported
PZT grade and thickness, insertion loss, pulse-echo waveform values, crosstalk, abs Z values, bending tests, any measured flexibility limits. Contradictory pitch/spacing statements.
