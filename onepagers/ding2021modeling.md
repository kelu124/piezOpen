# ding2021modeling — detecting backing / matching-layer delaminations from the electrical admittance (PZ27, 1.7 MHz)

**Source:** W. Ding, M. Bavencoffe, M. Lethiecq, 2021, *Materials* 14, 2269, 10.3390/ma14092269 · PDF `data/articles/ding2021modeling.pdf` (not in git)
**Type:** single element / measurement (QA of bonds) · **Band:** ~1.7 MHz · **DIY relevance:** ★★☆

## In one sentence
FE (COMSOL) and experiments on a Ø16 mm PZ27 disc with a 3D-printed PLA backing and a copper-filled-PLA λ/4 matching layer, bonded with re-meltable salol, show that a debond behind the disc makes the thickness-mode conductance peak taller and narrower, while a debond in front makes the two split matching-layer peaks collapse back to the bare-disc peak — so an impedance sweep in air is a cheap bond-quality check for home-built transducers.

## Build intel
- **Piezo:** Ferroperm PZ27 disc (samples from Meggitt A/S), Ø16 mm × 1.13 mm, fr ≈ 1.71 MHz, ρ 7879.5 kg/m³, Z 33.7 MRayl; full FE constants (c^D, h, β^S, δm 0.45 %, δe 0.27 %) in Table 1 (§2.1).
- **Backing:** FDM-printed PLA (Raise3D filament), Ø16 × 20 mm, ρ 1135 kg/m³, cL 1738 m/s, cT 952.2 m/s, δm 5 %, Z 1.97 MRayl (§2.1, Table 2). Light and only mildly lossy — a test fixture, not a damping backing (*inference*).
- **Matching layer:** copper-filled PLA, printed 500 µm thick then polished on a Buehler Phoenix 1000 to ≈ 0.18 mm because the printer could not print 180 µm directly (§4.1); ρ 3284 kg/m³, cL 1246 m/s, cT 740.2 m/s, δm 5 %, Z 4.09 MRayl vs DeSilets optimum Zm = (Zp·Zf²)^(1/3) = 4.23 MRayl for water (Eq. 1, Table 2). λ/4 = cL/(4 fr) = 0.18 mm (§2.1).
- **Bonding:** phenyl salicylate (salol), melts at 42 °C so parts can be re-bonded; modelled as 2 µm, ρ 1250 kg/m³, cL 2369 m/s, Z 2.96 MRayl, δm 1 % (§2.1, Table 2).
- **Delamination fixtures:** nine printed PLA backings with central hole (DT-I), annular relief (DT-II) or sector cut (DT-III) at 25/50/75 % area (Fig. 10a); for the front, the matching layer was cut down to ¾, ½, ¼ (DT-III only) (§4.1).
- **Measurement:** Hioki IM3570 impedance analyser, 3 kHz–2.4 MHz, 3 kHz step, in air (§4.1); FE in vacuum, PML on backing rear (§3).
- **How to read the sweep (§3.2–3.3, Fig. 5-8):** with a λ/4 layer in air the thickness mode splits into Ts1 ≈ 1.4 MHz and Ts2 ≈ 2 MHz. Rear debond → Ts1 conductance peak AR rises (~29 → 66 mS) and its −3 dB width falls (52.2 kHz → 21 kHz); at 50 % debond BW drops 50.6 % (central), 42.7 % (sector), 14.2 % (edge ring) (§3.2, Fig. 6). Front debond → Ts1/Ts2 fade and a single T1 peak grows at ~1.7 MHz; use RMSD/DI over 1–2.4 MHz (up to 150 % / 1.25 at full debond) (§3.3, Fig. 8). Central (DT-I) debonds hurt most, edge (DT-II) least.
- **Model vs experiment:** max discrepancy AR 14.9 %, BW 16.9 % (rear, Tables 3-4); RMSD 37.6 % (front — thin layer very sensitive to bond state) (§4.2). Fig. 12b axis is labelled "AR (mS)" but the caption and text say RMSD — labelling slip.

## Measured performance
| quantity | value | locator |
|---|---|---|
| bare disc fr | ≈ 1.71 MHz | §2.1 |
| split modes with λ/4 layer, in air | Ts1 ≈ 1.43 MHz, Ts2 ≈ 2.0 MHz | Fig. 5, Fig. 7 |
| Ts1 peak conductance, intact → fully debonded backing | ≈ 29 → 66 mS (FE) | Fig. 6a |
| Ts1 −3 dB width, intact → fully debonded backing | 52.2 → ~21 kHz (FE) | §3.2, Fig. 6b |
| centre frequency / BW / insertion loss in water | not reported (admittance only) | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZ27 soft PZT disc | Ferroperm (Meggitt A/S) | active element | Ø16 × 1.13 mm, fr 1.71 MHz, ρ 7879.5 kg/m³, Z 33.7 MRayl | Table 1 |
| housing-3dprint | PLA, FDM printed | Raise3D filament | backing / test fixture | ρ 1135 kg/m³, cL 1738 m/s, cT 952 m/s, Z 1.97 MRayl, δm 5 % | Table 2, §2.1 |
| matching | copper-filled PLA, printed then polished | not reported (filament) | λ/4 matching layer | ρ 3284 kg/m³, cL 1246 m/s, cT 740 m/s, Z 4.09 MRayl, 0.18 mm, δm 5 % | Table 2, §4.1 |
| epoxy-adhesive | phenyl salicylate (salol) | not reported | re-meltable bonding couplant | melts 42 °C, 2 µm, ρ 1250 kg/m³, cL 2369 m/s, Z 2.96 MRayl | §2.1, Table 2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The transducer itself was never driven acoustically. A Ø16 mm × 1.13 mm PZ27 disc (C0 roughly 1.5–2 nF) at 1.7 MHz is a low-impedance (tens of Ω) load the STHV748 can drive at ±90 V with a ~290 ns half-cycle. The useful part is the QA method: after each build, sweep admittance in air (a NanoVNA or the Hioki-class analyser) and compare Ts1 height/width to a known-good unit; a taller, narrower peak flags a backing debond, a returning single T1 peak flags a matching-layer debond. Copper-filled PLA (~4 MRayl) is a printable λ/4 option at low MHz; salol is handy for re-workable trial stacks, not for a water-immersed final probe (melts at 42 °C).

## Gaps / not reported
Water-loaded pulse-echo results, attenuation of the printed materials vs frequency (only a loss factor δm), copper-PLA filament brand and Cu fraction, print settings/infill, bonding-layer thickness measurement, long-term salol stability.
