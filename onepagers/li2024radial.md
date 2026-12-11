# li2024radial — 64-element 2.5 MHz 1-3 composite radial array by bending flat quarters on a flex PCB

**Source:** Li, Zhu, Chen, 2024, *Micromachines* 15:1363, doi:10.3390/mi15111363 (CC BY 4.0) · PDF `data/articles/li2024radial.pdf` (not in git)
**Type:** array (radial/ring, 64 el.) · **Band:** 2.70–2.72 MHz measured (2.5 MHz design) · **DIY relevance:** ★★☆

## In one sentence
A 12.8 mm diameter, 64-element radial array made by splitting a commercial PZT-5H/epoxy 1-3 composite into four flat quarters, bonding each to a flex PCB with thin EPO-TEK 301 under clamp pressure, bending each quarter 90° in a fixture and gluing the four onto a cylindrical backing — no matching layer besides 10 µm parylene; 36 % bandwidth, 31.9 dB two-way IL, −26.6 dB adjacent crosstalk.

## Build intel
- **Piezo:** PZT-5H/epoxy 1-3 composite bought from Zhongshan Shengnuo Instrument Equipment (China): ρ 3400 kg/m³, kt 0.74, Z 13.43 MRayl, c 3950 m/s, εr(clamped) 479, t 620 µm, ceramic volume fraction 0.36 (Table 1). Pillars 120 µm, epoxy 80 µm (aspect ratio ~5 → k33 mode) (§2, §4.3). *Contradiction:* text says bought and "dice-and-fill", Fig. 1a labels the step "DRIE". Thickness ≈ λ/2 (*inference:* 3950/(2×620 µm) ≈ 3.2 MHz free; loaded/measured fr 2.71 MHz).
- **Electrodes & wiring:** both faces polished and sputtered Cr/Au 50/100 nm; 45 × 45 mm² plate cut into 9.6 × 11 mm quarter units; negative electrode of each quarter cut into 16 elements (§2). Each element = 2 rows of pillars, kerf = 1 pillar row + 1 epoxy row (200 µm) (§2).
- **Flex PCB interconnect:** 10 × 15 mm flex per quarter, pads 270 µm wide (68 % of element width), 1 mm long, 600 µm pitch, aligned to elements; bonded with **insulating EPO-TEK 301**, clamped between two stainless cuboids with thread at 40 °C for 2 h → 3–5 µm bond line (capacitive/asperity contact) (§2). After 24 h, bent to 90° in a 1st fixture with 3 mm screws tightened at 80 °C (§2, Fig. 1c).
- **Backing:** cylindrical, 3 mm thick, Z 5.8 MRayl chosen as bandwidth/sensitivity compromise; composition not reported; metal pillar inside as support (§2, Table 2). Authors blame this metal pillar for bandwidth loss (§4).
- **Assembly:** four 90° modules glued to the backing with EPO-TEK 301 in a transparent 2nd fixture with 90° alignment marks, radial pressure from 5 mm nuts; gaps between quarters filled with EPO-TEK 301; outer (ground) electrodes joined with E-Solder 3022 conductive epoxy; 64 signal + 2 ground wires (§2, Fig. 1b–d).
- **Matching layer(s):** none designed (composite Z close to water); 10 µm Parylene C (SCS) vapour-deposited with Diener P6 coater acts as matching/protection (§2).
- **Array specifics:** 64 el., pitch 600 µm (= λ in water at 2.5 MHz), element width 400 µm, elevation 11 mm, diameter ~12.8 mm (§2, Table 2). Simulated adjacent CTL agrees with measurement (§4).
- **Electrical:** element C 178 pF average (Fig. 7a); abs Z at resonance ≈ 1 kΩ measured vs 51.6 Ω simulated — gap attributed to smaller effective aperture, EPO-TEK 301 layer, uneven E-Solder ground (§4, Fig. 8b). No tuning used.
- **Test method:** ProCheck SC5 analyser, −75 V impulse (energy given as "1 J" in text, likely a typo), 50 Ω, 500 Hz PRF, quartz barrel reflectors at near/far-field transition; IL with Rigol DG4162 20-cycle burst + SDS5104X at 1 MΩ (§3).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 2.70 MHz (abstract 2.72 MHz); simulated 2.69 | §4, Fig. 7b, Abstract |
| −6 dB bandwidth | 36 % (simulated 87.9 %) | §4 |
| fr / fa (mean 64 el.) | 2.71 / 3.24 MHz, keff 0.55 (sim 0.72) | §4, Fig. 8a |
| abs Z at resonance | ~1 kΩ | §4, Fig. 8b |
| capacitance | 178 pF mean, uniform | Fig. 7a |
| two-way insertion loss | 31.86 dB | §4 |
| crosstalk | −26.56 dB adjacent, −34.42 dB next | §4, Fig. 9 |
| yield | no open or shorted elements | §4 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H/epoxy 1-3 composite | Zhongshan Shengnuo Instrument Equipment Co. | active layer | kt 0.74, Z 13.43 MRayl, c 3950 m/s, t 620 µm, vf 0.36 | Table 1 |
| conductive | Cr/Au sputtered electrodes | not reported | electrodes | 50/100 nm | §2 |
| epoxy-adhesive | EPO-TEK 301 | Epoxy Technology | flex bond (insulating, 3–5 µm), backing bond, gap fill | 40 °C 2 h under clamp | §2 |
| conductive | E-Solder 3022 | not reported | common outer ground | silver epoxy | §2 |
| backing | backing (composition not reported) | not reported | cylindrical backing | Z 5.8 MRayl, 3 mm | §2, Table 2 |
| matching | Parylene C | Specialty Coating Systems; Diener P6 coater | matching + protection | 10 µm | §2 |
| cable-connector | flex PCB | custom | element fan-out | 10 × 15 mm, pads 270 µm × 1 mm, 600 µm pitch | §2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 2.7 MHz is well in band. Elements of 178 pF / ~1 kΩ at resonance are drivable directly by the STHV748 (±75 V was used), but receive into a 50–200 Ω-ish AD8334 input will load the element; a short cable and series inductor tuning (~1/(ω²C) ≈ 19 µH for 178 pF at 2.7 MHz) or a high-impedance preamp would help. The reusable DIY trick is the thin insulating-epoxy flex bond under clamp pressure plus scoring only one electrode, which avoids soldering to sub-mm elements.

## Gaps / not reported
Backing recipe, composite dicing details if done in-house, flex PCB stack/supplier, wire/cable type, beam/pressure measurements, image of a target, cost.
