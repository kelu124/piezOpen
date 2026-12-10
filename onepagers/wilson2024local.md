# wilson2024local — craft-built multi-element transducer for resource-poor settings

**Source:** Wilson, Taylor, Burrows, Dixon, 2024, *IPEM-Translation* 9:100023, doi:10.1016/j.ipemt.2024.100023 (CC BY-NC-ND) · PDF `data/articles/wilson2024local.pdf` (not in git)
**Type:** material / single element (towards a 15-element sparse array) · **Band:** 2–2.5 MHz · **DIY relevance:** ★★★

## In one sentence
Practical materials work for a sparse array of 2 mm PZT discs that can be built with craft tools. It covers which 3D-printing process gives a watertight body, a tungsten/Araldite 2020 mixing procedure that actually cures, and a trick for pourable backing: let tungsten settle under gravity while curing at 20–30 °C. FEM shows that matching thickness and backing Z matter much less than textbook theory says for mm-scale elements.

## Build intel
- **Piezo:** 2 mm diameter, 2 MHz PZT disc, **PI PRYY-0886** (§2.2.2). The FEM model used a 2 mm disc resonant at 2.5 MHz (§2.2.1). The target array is a 15-element random sparse array of 2 mm discs (ref. [3]) (§1).
- **Composite design:** cured Araldite 2020 has ρ = 1140 kg/m³, vL = 2522 m/s, Z = 2.88 MRayl (measured). With **25 µm tungsten powder (Goodfellow)**, the in-house solver gives: matching Z = 7.5 MRayl at **20.4 vol % (80.9 wt %)**; backing Z = Zpzt = 33.7 MRayl at **57.4 vol % (95.7 wt %)**. 38.6 vol % (91.2 wt %, Z 13.4 MRayl) is the highest that is just pourable (§2, §2.2).
- **Mixing procedure that cures:** early composites stayed "spongy" (under-cured), and this got worse with more tungsten. The reliable recipe: **mix the two epoxy parts and stir 10 min at 30 °C, then add the tungsten slowly while stirring thoroughly.** Expect a full cure in about **3× the datasheet cure time** (§3.2.2, §4). 25 µm powder needed **no sieving** to avoid flocculation, and is cheaper than fine powder. It is still Rayleigh-sized at 5 MHz, where λ ≈ 500 µm in Araldite 2020 (§4).
- **Backing:** 57.4 vol % is a thick putty, and 38.6 vol % pours but traps air in a 45 mm mould (§2.2.2). The trick is to **pour 20 vol % and let the W settle during cure at 20–30 °C**. This gives about 30 vol % at the bottom (about 50 % more W than the top) and about 25 % higher Z, with a smooth gradient and no reflecting interface. Cure with the backing's top face up so the dense end sits against the PZT (§2.2.2, §3.2.2, Fig. 4). At 10 °C or 40 °C there is little settling. The 10 °C sample was the hardest to cure (§4).
- **Matching layer:** 20.4 vol % W/Araldite 2020, **cured at 40 °C** (homogeneous, little settling) with the matching layer uppermost. Pour it thicker than needed and **polish back with wet-dry abrasive paper**, which also removes the W-depleted top. The build used 3λ/4 ≈ **0.6 mm** (§2.2.2, §4).
- **FEM findings:** thicknesses from λm/4 to λm give similar ring-down. λ/4 has the lowest FWHM, and odd versus even multiples barely differ (§3.2.1, Fig. 3A). Backing Z between 0 and 38.6 vol % changes FWHM little. Radial modes produce the low-frequency tail (§3.2.1, Fig. 3B). Unpublished modelling suggests surrounding the PZT with matching material reduces radial modes (§4).
- **Housing:** FDM ABS (Upbox+) **leaks water** even at the highest density, and acetone painting helps but does not fully seal it. **Formlabs Form 2 photopolymer** is watertight and tolerates alcohol wipes, but gains 5 % mass after 12 h soaked in IPA. Printed resin: ρ = 1179 kg/m³, vL = 2491 m/s, Z = 2.93 MRayl (§3.1). Printing takes about 4 h, compared with days of machining, at about 1/3 the material cost (§4). Sub-mm printed features are unreliable (§4).
- **Electrical:** driven with an **80 V, 500 ns pulse**. Echo from an acrylic block about 20 mm away; the measured FWHM is consistent with FEM (§2.2.2, Fig. 5).
- **Pitfalls:** hand-soldered or glued connections on the PZT can be **0.5 mm thick** unless done with great care, which matters next to a 0.6 mm matching layer (§4).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 2 MHz element (nominal); not measured | §2.2.2 |
| −6 dB bandwidth | not reported (only envelope FWHM in figure) | Fig. 5 |
| W settling at 20–30 °C | ~20 → ~30 vol % at bottom; Z up ~25 % | §3.2.2, Fig. 4 |
| Araldite 2020 (cured) | ρ 1140 kg/m³, vL 2522 m/s, Z 2.88 MRayl | §2.2 |
| Formlabs resin | ρ 1179 kg/m³, vL 2491 m/s, Z 2.93 MRayl | §3.1 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT disc 2 mm dia, 2 MHz | PI (Physik Instrumente) PRYY-0886 | element | — | §2.2.2 |
| epoxy-adhesive | Araldite 2020 low-viscosity epoxy | Huntsman | matrix for W composites | ρ 1140 kg/m³, vL 2522 m/s, Z 2.88 MRayl; cure ~3× datasheet | §2.2, §3.2.2 |
| filler-powder | tungsten powder 25 µm | Goodfellow Cambridge | filler | no sieving needed | §2.2.2, §4 |
| matching | W/Araldite 2020 20.4 vol % (80.9 wt %) | in-lab | 3λ/4 matching, cured at 40 °C, polished | Z 7.5 MRayl (calculated) | §2.2, §2.2.2 |
| backing | W/Araldite 2020 20 vol %, gravity-settled | in-lab | graded backing, cured at 20–30 °C | ~30 vol % at PZT face, Z +25 % | §3.2.2 |
| backing | W/Araldite 2020 38.6 vol % (91.2 wt %) | in-lab | densest pourable composite | Z 13.4 MRayl | §2 |
| housing-3dprint | photopolymer resin (SLA) | Formlabs Form 2 | watertight body | ρ 1179 kg/m³, vL 2491 m/s, Z 2.93 MRayl | §3.1 |
| housing-3dprint | ABS filament (FDM) | Tiertime Upbox+ | rejected, leaks water | — | §3.1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 80 V, 500 ns drive is easy for an STHV748, which can also give a proper half-period pulse (~250 ns at 2 MHz) instead of 500 ns. A 2 mm, 2 MHz disc (about 1 mm thick) has small C0, roughly 20–60 pF, and high impedance (kΩ range), so a series inductor or transformer and a T/R limiter are needed for the AD8334. A 15-element sparse array maps onto our 4 channels plus a mux. The gravity-graded backing and the "mix at 30 °C, then add W slowly" recipe can be reused directly in our single-element builds.

## Gaps / not reported
Measured fc, bandwidth, sensitivity, insertion loss and abs Z; composite attenuation; exact datasheet cure time used; whether the multi-element array was built.
