# wang2026nickelfoam — nickel-foam / W-powder / epoxy backing: 3x the attenuation of W-epoxy

**Source:** H. Wang, Y. Li, K. Zhu, C. Zheng, J. Ma, E. Sun, X. Qi, R. Zhang, 2026, *Sensors* 26, 2630, 10.3390/s26092630 · PDF `data/articles/wang2026nickelfoam.pdf` (not in git)
**Type:** material (backing) + single element · **Band:** 5 MHz (tested 5 / 7.5 MHz) · **DIY relevance:** ★★★

## In one sentence
Casting ~80 wt % W/epoxy into a 100 PPI open-cell nickel foam gives a backing with Z 10.8 MRayl and 62.6 dB/cm at 5 MHz (vs 20.3 dB/cm for the same W/epoxy alone), so 5 mm of it does the job of 16.5 mm of conventional backing on a 4.5 MHz 1-3 PZT-5H transducer.

## Build intel
- **Backing recipe (Group B):** W powder 3–5 µm (Macklin), ~80 wt % in E51 epoxy + W93 amine hardener, resin:hardener 4:1 by mass (Table 1, §2.1). Slurry injected into a mould holding the Ni foam (Kunshan Xingzhenghong, 20–130 PPI, relative density < 5 %), then spun in a custom high-speed centrifuge rotor to force the slurry into the foam and expel bubbles; cured at room temperature (time not given for B; 12 h for the Ni/epoxy Group A) (§2.1). Centrifuge speed/time: **not reported**. Faces cut, lapped parallel within ±0.02 mm (§2.1).
- **PPI choice:** attenuation rises with PPI up to 100 PPI; at 130 PPI the pores block W agglomerates, epoxy-rich zones appear, density drops to 5.40 g/cm³ and α falls to 52.7 dB/cm (§3.2, Fig. 4d, Table 3). 80 PPI foam had anomalously low relative density (1.73 %) and dips in both groups (§3.1). → Use ~100 PPI.
- **Rule used for thickness:** two-way backing loss ≥ 60 dB → t (mm) ≥ 300/α (dB/cm) (Eq. 3): 14.8 mm for plain W/epoxy, 4.8 mm for Ni-foam composite (§3.3).
- **Piezo:** PZT-5H discs Ø12 mm × 1.52 mm, c 4438 m/s, ρ 7.614 g/cm³, Z 33.8 MRayl, d33 687 pC/N (§2.4 step 1). Diced into 1-3 composite: 50 µm blade, 300 µm pitch, two orthogonal passes, kerfs back-filled with 20 wt % Al2O3/epoxy under vacuum (step 3). Final thickness 0.360 mm (step 5).
- **Electrodes & wiring:** H65 brass electrode pillar bonded beside the ceramic and locked by a cast 20 wt % Al2O3/epoxy "damping ring" that also clamps radial modes and supports the plate during lapping (step 2). 0.010 mm sputtered Au on each face links ceramic to pillar (steps 4-5) — 10 µm is unusually thick for sputtering, possibly a typo for 10 nm–1 µm (*inference*).
- **Matching layer:** 20 wt % Al2O3/epoxy cast 2 mm thick directly on the composite (no glue line), Z 3.633 MRayl (KLM optimum 3.672), lapped to 0.139 mm = λ/4 at 5 MHz (steps 4-5).
- **Backing bonding:** pre-made backing block (13.5 × 13.5 mm) glued with degassed neat epoxy under ~5 kg load → ~15 µm bond line; backing kept clear of the electrode pillar to avoid shorts (step 5, §3.3).
- **Pitfalls:** 5 mm of plain W/epoxy leaves backing echoes every 6.0 µs (5.5, 11.5, 17.5 µs) and drops BW to 48.8 % (§3.3, Fig. 7c). The paper's keff gain for B7 is attributed to the foam's "conductivity" — unsupported (*inference*).
- **Measurement:** c by pulse-echo on 2 mm samples, ρ by Archimedes, α by through-transmission in water (13 mm transducers, sample at 1.5 N) on 28 × 28 × 5 mm samples (§2.3). The text calls the transducers both "focused" and "unfocused disk-shaped", and Eq. 2 corrects for only one water/sample interface (*inference*: two interfaces would be expected) — treat absolute α with some caution; the relative 3x gain is the robust result.

## Measured performance
| quantity | value | locator |
|---|---|---|
| backing Z / α (plain W-epoxy, B1) | 12.10 MRayl; 20.3 dB/cm @5 MHz, 32.3 @7.5 MHz | Table 3, §3.2-3.3 |
| backing Z / α (100 PPI Ni foam, B7) | 10.81 MRayl; 62.6 dB/cm @5 MHz, 84.2 @7.5 MHz | Table 3, §3.2 |
| centre frequency | 4.52 (B1, 16.5 mm) / 4.46 (B7, 5 mm) / 4.50 MHz (B1-2, 5 mm) | Table 4 |
| −6 dB bandwidth | 56.96 % / 63.82 % / 48.75 % | Table 4 |
| keff | 0.391 / 0.429 / 0.447 | Table 4 |
| insertion loss | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H disc, diced 1-3 | not reported | active element | Ø12 mm, 1.52→0.36 mm, Z 33.8 MRayl, c 4438 m/s, d33 687 pC/N, 300 µm pitch | §2.4 |
| epoxy-adhesive | E51 epoxy + W93 amine hardener | Shanghai Macklin | matrix of backing, kerf fill, bond line | 4:1 by mass, RT cure; neat ρ 1.186 g/cm³, c 2683 m/s, 12.9 dB/cm @5 MHz | Table 1, Table 2, §3.1 |
| filler-powder | tungsten powder 3–5 µm | Shanghai Macklin | backing densifier | ~80 wt %; agglomerates | Table 1, §3.2 |
| backing | Ni foam 100 PPI + W/epoxy | Kunshan Xingzhenghong (foam) | high-loss backing | ρ 6.184 g/cm³, c 1748 m/s, Z 10.81 MRayl, 62.6 dB/cm @5 MHz, 84.2 @7.5 MHz | Table 3, §3.2 |
| backing | W/epoxy (no foam) | in-house | reference backing | ρ 6.868 g/cm³, c 1761 m/s, Z 12.10 MRayl, 20.3 dB/cm @5 MHz | Table 3, §3.3 |
| other | Ni foam 130 PPI + epoxy (no W) | Kunshan Xingzhenghong | low-Z lossy composite | ρ 1.527 g/cm³, c 2535 m/s, 47.5 dB/cm @5 MHz, 72.5 @7.5 MHz | Table 2, §3.1 |
| matching | Al2O3/epoxy 20 wt % | not reported | λ/4 layer, kerf fill, damping ring | Z 3.633 MRayl, 0.139 mm @5 MHz | §2.4 steps 2-5 |
| conductive | sputtered Au | not reported | electrodes | 0.010 mm as stated | §2.4 steps 4-5 |
| other | H65 brass pillar | not reported | front-electrode lead-out | — | §2.4 step 2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — A Ø12 mm, 4.5 MHz 1-3 element is a standard load for the STHV748 at ±90 V (one ~110 ns half-cycle), and the 64 MHz AD9633 samples it comfortably. Electrical impedance values are only plotted (Fig. 8), so tuning to the AD8334 is unknown; budget a series inductor and a T/R limiter. The backing recipe is the takeaway: Ni foam sheets, W powder and epoxy are all cheap off-the-shelf; the hard part is centrifugal infiltration (a vacuum + pressure cast might substitute, untested).

## Gaps / not reported
Centrifuge rpm/time, cure schedule for Group B, W volume fraction, foam thickness/compression, insertion loss, electrical impedance numbers, housing/cable, drive voltage; α at frequencies below 5 MHz (relevant for 1–3 MHz builds).
