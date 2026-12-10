# joyce2014crossed — crossed-array 1-3 composite transducer for real-time 3-D (PhD thesis)

**Source:** A. W. Joyce, 2014, *PhD thesis, Queen's University (Kingston, ON)*, 255 pp. · PDF `data/articles/joyce2014crossed.pdf` (not in git)
**Type:** array (crossed 1-D arrays on one 1-3 composite disc) + electronics · **Band:** 5 MHz design (~3 MHz measured in air) · **DIY relevance:** ★★☆

## In one sentence
A large-aperture (~45 mm) 1-3 PZT/EpoFix composite with array electrodes on both faces defined by **polyimide flex circuits**, where the 125 µm polyimide also serves as the λ/4 matching layer. It adds apodisation by **graded poling**, a defocusing RTV-11 lens cast against a ball bearing, and a 288-channel ±100 V bipolar pulser that actively grounds the electrode afterwards. The thesis documents its failures in detail, including capacitive bond loss and exothermic runaway.

## Build intel
- **Piezo:** Ferroperm **Pz27** (§3.5.1; §3.1 says "PZT5A", the same soft family). εr ≈ 1800 (§4.2). Coercive voltage about 500 V and composite epoxy breakdown about 1 kV were seen in practice, far below the bulk prediction of about 7 kV, because sharp pillar edges concentrate the field (§5.1.1).
- **1-3 composite, dice-and-fill:** Disco DAD-321 saw with 30 µm blades and a Logitech PM5 lapper. Cut two perpendicular sets of partial-depth kerfs at 150 µm pitch, fill, lap, then **repeat with cuts interleaved between the first set** to reach a 75 µm pitch. The first fill holds the pillars during the second cut, giving "near perfect yields". Result: **45 µm pillars, 30 µm kerfs, 36 vol %**, lapped to 360 µm for 5 MHz. The first lateral (Lamb) mode is at 9.5 MHz (FEM) (§3.2, §3.6.1, Fig. 3.12). 45 µm was the finest pillar that survived at about 300 µm thickness (§3.2).
- **Kerf filler:** **Struers EpoFix**, warmed to lower its viscosity and drawn in by capillarity from a single injection point. Degas under vacuum, then **remove from the vacuum before the exotherm** so the part can cool (§3.6.1). Even EpoFix's small shrinkage cracked a 300 µm ceramic base, so sacrificial ceramic plates were glued on with **cyanoacrylate** (Tg ~115 °C, above the 55 °C mounting wax) (§3.6.1). Lap the meniscus off with a 5 µm alumina slurry (§3.6.1).
- **Graded poling (apodisation):** Ferroperm supplied a **bowl-shaped** Pz27 blank with R = 270 mm and 700 µm minimum thickness. It was poled in-house at **1200 V**, which fully polarises the thin centre while the thick edge stays unpoled, then lapped flat. This cut range secondary lobes by 35 dB (one-way) on a 3 MHz test disc (§3.5.1–3.5.3, Fig. 3.10, Fig. 3.7).
- **Electrodes & interconnect:** evaporate 5 nm Cr + 50 nm Au over the whole face, then rub with **acetone-soaked cotton swabs** to lift gold off the epoxy only, leaving electrodes on the pillars (§3.6.3, §4.2.1). Flex circuit (MicroConnex): **125 µm polyimide** (λ/4 at 5 MHz = 126 µm), Cu traces 90 µm wide × 12 µm thick, 60 µm gap, pitch 150 µm (half-λ). The ground plane makes each trace a 76 Ω microstrip with 1.8 Ω, 2.7 pF and 1.7 µH (§4.2, Fig. 4.6). Bonded with EpoFix warmed to 60 °C, spread very thin, flex **set slightly askew** to the pillar grid, **15 kN hydraulic press, 24 h**, on a flat carrier with PVdC (Saran wrap) on wax to stop squeeze-out. Release with heat, GooGone and tetrachloroethylene (§4.2.1).
- **Failure, capacitive bond:** after lapping, the pillars sat **4–5 µm below the epoxy** because the epoxy compresses and rebounds (Dektak profilometer, Fig. 3.16–3.17). The flex therefore coupled capacitively through epoxy. A 5 µm epoxy layer on 360 µm PZT gives an **87 % field loss (−18 dB)** (Eq. 4.5, §3.6.3, §4.2.1). The proposed fix is a blanket electrode diced into segments (§4.2.1). Anisotropic conductive film was tried and failed: the press force needed to thin it broke the composite (§4.2.1).
- **Backing:** KLM chose 7 vol % alumina/EpoFix, near the maximum-attenuation fraction of 7–9 vol % for alumina or W. The polyimide on the rear face means a lighter backing gives better resolution (§4.3.1, Fig. 4.11). 7 % W attenuates more and is non-conductive enough (inter-element > 50 kΩ), but no W-backed device was built (§4.3.1). **Thermal runaway:** a large backing pour exceeded **180 °C**, damaging the composite and partly depoling it. The fix is to seal the aluminium housing with **DC-150 vacuum grease** and cure in a **water bath** (§4.3.2, Fig. 4.12).
- **Lens:** **RTV-11 (GE Momentive)**, DBT catalyst, degassed, cast in place under an **R45 mm stainless ball bearing** held on a vented spacer ring so the centre is **1 mm** thick. Release agent Ease Release 200, seams sealed with DC-150, **2-day cure**. RTV cures with atmospheric moisture, so the mould needs enough open surface or the interior stays uncured (§4.4.3, Fig. 4.15). FEM predicted a 90° (−6 dB) spread; 45° was measured (§4.4.2, §6.5).
- **Pulser (one per element, 288 in total):** Supertex **TC6320** N/P MOSFET pair (200 V) + **MD1211** gate driver at ±100 V, followed by a series N/P FET pair (ZXMN10A07F / ZXMP10A13F, 1.3 Ω) that **actively grounds** the electrode in receive, because diode expanders cannot pass mV-level echoes when the opposite face is the receive electrode. Also BAT46J bypass and SMAJ12CA gate TVS; 8.5 × 32 mm per channel, 8 channels per card; 5 ns delay steps (§5.1.3–5.1.4, §6.4, App. C).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 5 MHz design; thickness resonance ~3 MHz measured in air (with flex) | §3.6.1, §4.2.2, Fig. 4.10 |
| −6 dB bandwidth | not reported numerically; pulser output 5 MHz, 100 % BW | Fig. 5.5 |
| sensitivity loss from bond gap | ~87 % (−18 dB) | Eq. 4.5, §3.6.3 |
| range-lobe reduction (graded poling) | 35 dB one-way | §3.5.3 |
| 3 dB lateral width, one-way | 2 mm at 60 mm, 3 mm at 80 mm; 0.42 mm at 75 mm after re-indexing | §6.5 |
| defocused axis | 45° (−6 dB) | §6.5 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT Pz27 (bowl blank R270 mm) | Ferroperm | composite active phase | ρ 7700 kg/m³, εr ~1800, coercive ~500 V | §3.5, App. G.1 |
| epoxy-adhesive | EpoFix | Struers | kerf fill, flex bond, backing matrix | ρ 1120 kg/m³, VP 2630 m/s, VS 1460 m/s, 2.9 dB/m at 5 MHz | §3.6.1, App. G.2 |
| matching | polyimide (Kapton) flex 125 µm | MicroConnex (flex maker) | λ/4 matching and electrode pattern | Z 3.1 MRayl, ρ 1420 kg/m³, VP 2420 m/s | Table 4.2, App. G.3 |
| backing | alumina/EpoFix 7 vol % | in-lab | backing (KLM choice) | maximum attenuation at 7–9 vol % | §4.3.1 |
| lens | RTV-11 silicone + DBT catalyst | GE Momentive | defocusing lens R45 mm, 1 mm centre | ρ 1294 kg/m³, VP 1022 m/s, αP 2000 dB/m at 5 MHz | §4.4, App. G.5 |
| conductive | Cr/Au 5/50 nm evaporated | in-lab | pillar electrodes (acetone lift-off on epoxy) | — | §4.2.1 |
| epoxy-adhesive | cyanoacrylate | not reported | glue sacrificial support plates | Tg ~115 °C | §3.6.1 |
| other | DC-150 vacuum grease | Dow Corning | seal mould and housing | — | §4.3.2, §4.4.3 |
| other | Ease Release 200 | Mann Release Technologies | mould release for lens | — | §4.4.3 |
| other | PVdC film (Saran wrap) on wax | Dow | anti-squeeze-out carrier | epoxy does not stick | §4.2.1 |
| other | aluminium housing | not reported | body and heat sink during cure | — | §4.3.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The ±100 V bipolar pulser is functionally what the STHV748 provides at ±90 V, and Joyce's active-ground receive path is the same idea as the STHV748's built-in damping/clamp switch. The composite elements are long thin strips (75 µm × tens of mm) with small capacitance and 76 Ω traces, so they would load an AD8334 reasonably well, but 288 channels are far beyond our 4. What transfers to our builds: the double-interleaved dice-and-fill recipe (needs a saw), acetone selective-electrode lift-off, the water-bath cure against exotherm, and casting an RTV lens against a ball bearing.

## Gaps / not reported
Tables 3.1, 3.2 and 4.3 are images and not readable in text. Measured in-water bandwidth, insertion loss and element impedance in water are not reported. The 5 MHz design versus ~3 MHz measured is not explained (possibly variable poling/flex loading — *inference*). Final backing thickness is not given.
