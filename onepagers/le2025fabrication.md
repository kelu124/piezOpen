# le2025fabrication — 80-element PZT array on flex, bonded with non-conductive epoxy (roughness contact)

**Source:** D.H. Le, A.S. Savoia, T. Manh, H.-V. Nguyen, L. Hoff, 2025, *Microsystem Technologies* 31:2641–2656, doi:10.1007/s00542-025-05892-3 (CC BY 4.0) · PDF `data/articles/le2025fabrication.pdf` (not in git)
**Type:** array · **Band:** 3.5 MHz (+6.1 MHz mode), air-loaded · **DIY relevance:** ★★★

## In one sentence
A matching/PZT/WC stack is bonded to a 2-layer flex with **thin non-conductive 3M DP460 epoxy** at 60 °C and 1.2 MPa. Electrical contact comes from surface roughness. The result is 0.11 Ω contact resistance, 2.7 N/mm peel strength, and 80-element arrays with up to 100 % yield. This is the low-temperature, no-ACF array interconnect recipe.

## Build intel
- **Piezo:** CTS 3257HD PZT, 150 µm thick, Ni/Au electrodes, Rz ≤ 0.35 µm (§3.2, Table 1).
- **Electrodes & wiring:** no conductive adhesive. **3M DP460** two-part epoxy between Ni/Au PZT, the WC layer and the Au-coated Cu flex traces. Cured **2 h at 60 °C under 1.2 MPa** in an in-house pin-aligned jig (§3.2, Fig. 3). Bond line ≤ 0.7 µm, Cu touches WC through roughness (§4.1.1, Fig. 6). Before bonding, the flex is treated with **3-mercaptopropyl trimethoxysilane, 93 µl in 100 ml ethanol**, dried ≥ 3 h at room temperature, to improve epoxy-to-gold adhesion (§3.2). Selection criteria: process < 100 °C (depoling), contact R < 5 Ω, bond line < 2 µm (§2). ACF is rejected because its tens-of-µm bond line hurts performance above a few MHz (§2).
- **Backing ("dematching"):** tungsten carbide plate, 150 µm, Rz 0.25 µm (waviness 0.71 µm p-v over 49 µm). It also carries the current from the PZT to the flex (§3.1–3.2, Table 1). The WC is diced into 3 strips (middle = signal, outer = ground) with a 120 µm blade, then oven-dried overnight at 40 °C (§3.2). WC is stored vacuum-packed and bonded in dry air below 100 °C to avoid oxide (§4.1.3).
- **Matching layer:** cast alumina + tungsten powder-loaded epoxy, lapped to 110 µm. Ratios and Z not reported (§3.2, Table 1).
- **Array specifics:** 96 elements diced, 80 used. Pitch 160 µm, kerf 30 µm (design); measured kerf 36 µm, element width 124 µm (§4.2.1, Fig. 11). Elevation 9.0 mm, element height 11.0 mm (Table 1). Array 11.0 × 16.32 mm² (Fig. 4). Air kerfs. Dicing goes through the WC and the top flex Cu layer but not through the flex (§3.2). Disco DAD 3220 saw, 30 µm blade. **Interval blade dressing** is needed to hold the kerf on the soft/brittle/hard stack (§4.2). Flex: top Cu = common ground, inner Cu = signals via vias (§3.2). Optional partial kerf fill: 30 µm Epotek 301-2 spun on plexiglass, array pressed face-down, then onto the die, RT cure 3 days. Fill < 30 % of kerf depth, ≤ 1 µm bond line at ~1.0 MPa (§3.3, §4.3).
- **Electrical:** element resistance at resonance 50–70 Ω (air). Flex trace parasitic tuned out with a **0.16 µH series inductor** (§4.2.2). Contact R 0.03–0.17 Ω, mean 0.11 Ω (§4.1.3, Fig. 9).
- **Process tips & pitfalls:** pressure must be high enough for metal contact but below what breaks PZT (§4.1.1). Most failures are open ground contacts at the 1 mm edge contact area. The 9 mm signal area fails less (§4.2.3, Fig. 15). Diagnosis by impedance: short ≈ 0 Ω; open signal → higher abs Z with broadened resonance; open ground → > 1 kΩ, very broad resonance (Fig. 16). The worst step was **releasing the flex from UV tape** exposed through the glass spacer: adhesion stayed uneven after 15–20 min UV, so a scalpel was needed (§4.2.3). Dicing-head clearance needs a glass spacer (±5 µm) (§3.2).
- **Inconsistency:** the abstract says yield "up to 100 %"; the conclusion says 82.5 % → 96 % and 100 % (§5, Fig. 14).

## Measured performance
| quantity | value | locator |
|---|---|---|
| resonance / antiresonance (air) | 3.5/3.9 MHz and 6.1/6.7 MHz | Fig. 12 |
| after Si-die lamination | 5.1/5.8 MHz | §4.3.3, Fig. 21 |
| −6 dB bandwidth | not reported (no pulse-echo) | — |
| contact resistance | 0.11 Ω mean (0.03–0.17) | §4.1.3 |
| peel strength (90°) | 32.9 ± 6.8 cN → 2.7 ± 0.5 N/mm | §4.1.2, Fig. 7 |
| lamination shear strength | 4.2–9.7 MPa | §4.3.2, Fig. 19 |
| yield | 82.5 % (array 1), 100 % (arrays 2, 4) | §4.2.3, Fig. 14 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT, Ni/Au electrodes | CTS 3257HD | array piezo, 150 µm | Rz ≤ 0.35 µm | §3.2 |
| epoxy-adhesive | two-part structural epoxy | 3M DP460 | stack + flex bonding, roughness contact | 60 °C 2 h, 1.2 MPa, bond line ≤ 0.7 µm | §3.2, §4.1 |
| epoxy-adhesive | low-viscosity epoxy | Epoxy Technology Epotek 301-2 | lamination + partial kerf fill | 30 µm spun film, RT 3 days, < 1 µm bond line | §3.3 |
| backing | tungsten carbide plate | not reported | dematching layer + conductor | 150 µm, Rz 0.25 µm | §3.2, Table 1 |
| matching | alumina + tungsten powder-loaded epoxy | not reported | λ/4 matching layer | 110 µm, cast and lapped | §3.2, Table 1 |
| cable-connector | 2-layer flex, Au-coated Cu traces | not reported | interconnect (ground top, signal inner) | Cu 14 µm, Rz 0.11 µm | §3.2, §4.1.3 |
| other | 3-mercaptopropyl trimethoxysilane in ethanol | not reported | adhesion promoter on Au | 93 µl / 100 ml, dry ≥ 3 h | §3.2 |
| other | UV-curable dicing tape + glass spacer | not reported | dicing carrier | spacer ±5 µm | §3.2, §4.2.3 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 50–70 Ω per element at resonance is close to ideal for both the STHV748 output and the AD8334 LNA, so no transformer is needed, only the series inductor if the cable is long. At 3.5 MHz the 160 µm pitch is ≈ 0.37 λ in water, fine for steering. With 4 channels we would drive sub-apertures or multiplex. The DP460 roughness-contact bond is the most DIY-transferable trick here: no ACF press, 60 °C oven, a clamp at ~1.2 MPa (≈ 12 kg/cm²), and an ENIG-finish flex from any PCB fab. A WC plate can be replaced by a lapped brass/tungsten shim (*inference*). Dicing a 30 µm kerf needs a saw. For DIY, a coarser pitch (≥ 0.3 mm, wire-saw or a cheap dicing service) is realistic.

## Gaps / not reported
Pulse-echo response, bandwidth, sensitivity, crosstalk measurement, matching-layer recipe/Z, WC supplier and Z, flex stack-up/vendor.
