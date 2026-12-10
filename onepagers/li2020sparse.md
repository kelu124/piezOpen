# li2020sparse — 79-element 2 MHz log-spiral sparse 2D array: random-fibre CECAT vs 1–3 composite, on flex with conductive epoxy

**Source:** X. Li, A. Gachagan, P. Murray, 2020, *Sensors* 20:5370, doi:10.3390/s20185370 (CC BY 4.0) · PDF `data/articles/li2020sparse.pdf` (not in git)
**Type:** array (2D sparse) · **Band:** ~2 MHz · **DIY relevance:** ★★☆

## In one sentence
Two 30 mm aperture, 79-element (13 arms × 6 + 1) log-spiral sparse 2D arrays at ~2 MHz. One uses PZT-5A fibres in a jig ("CECAT"), the other a dice-and-fill 1–3 composite. Both use evaporated Ag electrodes through a mask, a flex PCB bonded with anisotropic conductive epoxy, twisted-pair wiring and a W-epoxy matching layer. A low-element-count 2D design that a 4–8 channel system could realistically sub-sample.

## Build intel
- **Array layout:** log spiral r = a·e^{b(γ+θ)}, with a = 4.5 mm, b = 1.2, θ = 27.69°, 13 arms × 6 elements + 1 centre. Element radius 0.95 mm, 0.5 mm gap along an arm (§2.3, p. 7, Fig. 3g). Simulated PSL −19.33 dB, ISLR 2.71 dB, vs random −17.85 dB and sunflower −17.38 dB (Table 2). Far field via 2D FFT of the aperture (§2.2). Element radius ≥ 0.7 mm so ≥ 9 fibres sit under each electrode. Gaps ≥ 0.2 mm (random/sunflower) or ≥ 0.4 mm (log spiral) to stop fibres crossing between elements (§2.3, Table 1).
- **Piezo (CECAT):** 250 µm PZT-5A fibres (Smart Material Corp.) held in a jig at the element positions, 28 fibres per element, 50 % VF. Potted in **CIBA-GEIGY CY221-HY956** (medium-set) epoxy, chosen for low longitudinal and high shear attenuation and good machinability. Machined to **0.75 mm** for 2 MHz (§3.1 steps 1–3, Fig. 5a). The fibres reach only ~75 % of bulk PZT properties (§2.3).
- **Piezo (C1–3):** standard dice-and-fill with the same epoxy and VF. Pillar 0.22 mm, kerf 0.09 mm, ~29 pillars per element, 0.78 mm thick (§3.1).
- **Poling & electrodes:** fully electroded with **silver paint (Agar AGG302)**, poled at **1.5 kV for 15 min at room temperature** (fibre-maker guideline), paint removed. Then ~20 nm Cr + ~500 nm Ag evaporated through a log-spiral shadow mask on one face, full ground on the other (§3.1 steps 4–5).
- **Electrodes & wiring:** active layer bonded to a flexible PCB with **anisotropic conductive epoxy (Creative Materials Inc.)**, conductive only through the thickness. **Twisted-pair wires** soldered to the PCB to cut inter-channel noise. Packaged in a metal housing, wires run out through plastic tubing (§3.1, Fig. 4).
- **Matching layer:** λ/4 of **4 % tungsten in CIBA-GEIGY CY1301-HY1300** (hard-set) epoxy, chosen from the CUE materials database. Whether the 4 % is vol or wt is not stated, and Z is not reported (§3.1).
- **Backing:** none mentioned (air-backed per Fig. 4, *inference*).
- **Housing & sealing:** metal housing, sealed with silicone rubber and **Araldite Rapid** 5-min epoxy to make it waterproof (§3.1, Fig. 4).
- **Crosstalk:** measured with a 3D laser Doppler vibrometer (Polytec) on the matching-layer face, one element fired. Mechanical cross-coupling contours are ~10 dB lower for CECAT thanks to polymer damping between fibres (§3.3, Fig. 8, abstract). Neighbours sit at roughly −40 to −90 dB (Fig. 8 contours).
- **Process tips & pitfalls:** three CECAT elements gave no satisfactory echo, while all 79 C1–3 elements worked (§3.4). The CECAT has the better kt and bandwidth, the C1–3 has ~50 % more sensitivity and better kt uniformity (Table 3, Table 4).

## Measured performance
| quantity | value | locator |
|---|---|---|
| fr / fa (air, mean) | CECAT 2061/2587 kHz; C1–3 2030/2440 kHz | Table 3 |
| kt | CECAT 0.64 ± 0.014; C1–3 0.59 ± 0.007 | Table 3 |
| centre frequency | CECAT 1.95 MHz; C1–3 1.85 MHz | Table 4 |
| −20 dB bandwidth (as labelled) | CECAT 47.44 %; C1–3 30.95 % | Table 4 |
| −20 dB pulse length | CECAT 1.72 µs; C1–3 2.67 µs | Table 4 |
| echo Vpp (80 V half-cycle, glass block ~105 mm) | CECAT 11.17 mV; C1–3 16.67 mV | §3.4, Table 4 |
| element abs Z at fr (air) | ~10² to 10³ Ω range (log plot) | Fig. 6 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5A fibres 250 µm | Smart Material Corp. | CECAT active fibres | ~75 % of bulk properties; poled 1.5 kV 15 min | §2.3, §3.1 |
| epoxy-adhesive | CY221-HY956 medium-set epoxy | CIBA-GEIGY (Huntsman) | composite polymer phase | low long./high shear attenuation, machinable | §3.1 |
| matching | 4 % tungsten in CY1301-HY1300 hard-set epoxy | CIBA-GEIGY (Huntsman) | λ/4 matching layer | Z not reported | §3.1 |
| filler-powder | tungsten powder | not reported | matching-layer filler | 4 % (vol/wt not stated) | §3.1 |
| conductive | anisotropic conductive epoxy | Creative Materials Inc. | active layer to flex PCB | z-axis conductive | §3.1 |
| conductive | silver paint AGG302 | Agar Scientific | temporary poling electrode | removed after poling | §3.1 |
| conductive | evaporated Cr 20 nm / Ag 500 nm | n/a | element and ground electrodes | through shadow mask | §3.1 |
| silicone-encapsulant | silicone rubber | not reported | waterproof sealing | n/a | §3.1 |
| epoxy-adhesive | Araldite Rapid 5-min epoxy | Huntsman | sealing | n/a | §3.1 |
| cable-connector | twisted-pair wires + flex PCB | not reported | per-element wiring | reduces inter-channel noise | §3.1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — This is close to our use case. Their FIToolbox drove each element with an **80 V half-cycle at 2 MHz**, about the STHV748's ±90 V capability. Echo amplitudes are ~11–17 mV from a glass block at 105 mm, comfortably within the AD8334's gain range. 1.9 mm diameter elements at 2 MHz have abs Z of hundreds of Ω to kΩ, so the 50–200 Ω LNA input will load them. Expect some loss, and consider a series inductor or a short lead. With 4 channels, fire/receive on 4 elements at a time and synthesise (FMC-style) across the 79. The mask-evaporated layout could be swapped for a PCB-patterned spiral of pads glued under a solid 1–3 or even a plain PZT disc with isolated electrodes. Solid PZT will raise crosstalk.

## Gaps / not reported
Matching layer Z and thickness, tungsten fraction basis, ACE cure schedule, flex supplier, backing, per-element capacitance, electrical crosstalk, insertion loss.
