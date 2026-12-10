# zhu2022gradient — W-nanoparticle/epoxy gradient-impedance matching layer (3 MHz, >170 % BW)

**Source:** K. Zhu, J. Ma, X. Qi, B. Shen, Y. Liu, E. Sun, R. Zhang, 2022, *Sensors* 22, 8025, 10.3390/s22208025 · PDF `data/articles/zhu2022gradient.pdf` (not in git)
**Type:** single element / material (matching layer) · **Band:** 3 MHz · **DIY relevance:** ★★☆

## In one sentence
A 0.2 mm tungsten-nanoparticle/epoxy matching layer whose W fraction decays exponentially from the piezo to the water (Z 8.2 → 3.2 MRayl) lifts a 3 MHz 1-3 PZT-5H transducer from 86.6 % to 136.8 % −6 dB bandwidth (174.7 % with 1-3 PMN-PT), i.e. near single-cycle pulses.

## Build intel
- **Piezo:** 1-3 composites, Ø10 mm (78.54 mm²), 0.56 mm thick; PZT-5H ceramic from Baoding Hongsheng Acoustical Electronics, PMN-30PT crystal from Shanghai Institute of Ceramics (§2, Table 1). Dice-and-fill, 250 µm period, 50 µm kerf, double-side lapped/polished, 500 nm sputtered Au electrodes (§3.2). Composite Z 15.8 (PZT) / 15.9 MRayl (PMN-PT), c 3912 / 3893 m/s (Table 2).
- **Design target:** best simulated profile is exponential, Z(x) = 8.2·e^(−4.7x) MRayl, x in mm, over 0.2 mm (Fig. 2a-b, p. 4); simulated in PiezoCAD as 10 sub-layers of 20 µm (Fig. 1a, Table 2). Thickness sweep 0.1–0.4 mm: optimum 0.2 mm, i.e. same transit time as a λ/4 layer (Fig. 2c-d, p. 4).
- **Matching layer recipe:** tungsten nanoparticles (Aladdin-e) in Epo-Tek 301; several W/epoxy mixtures of decreasing filler ratio deposited layer by layer directly on the piezo, then sedimentation under "appropriate centrifugal conditions" to smooth the gradient (§3.1, Fig. 3a). W volume fraction ≈ 21 % at the piezo face → ≈ 0 % at the front over 0.2 mm (Fig. 3g); measured Z profile 8.2 → 3.2 MRayl tracks the ideal curve (Fig. 3h). Particle size, mix ratios per sub-layer, centrifuge speed/time and cure: **not reported**. Five samples made to check repeatability (§3.1).
- **Z and c vs W vol %** (Fig. 3f): 0 % → ~3.3 MRayl, c ~2.6 km/s; 25 % → ~8.8 MRayl, c ~1.6 km/s (c falls as W rises). Per-sub-layer values in Table 2 (Z, c, attenuation 1.0–3.0 dB/cm at 3 MHz).
- **Reference single layer:** λ/4 SiC-particle/epoxy, 0.20 mm, Z 5.5 MRayl, c 2800 m/s (Table 2, Fig. 4d caption).
- **Backing:** 30 mm thick, Z 10.5 MRayl, c 1500 m/s, ~10 dB/cm at 3 MHz; composition **not reported** (Table 2).
- **Housing:** cylindrical metal case, coax out the back (Fig. 4c-d); details not reported.
- **Test setup:** Olympus 5072PR, 2 µJ, 1 kHz PRF; steel reflector at 3 cm; Tektronix DPO4104 (§3.2).
- **Process tips:** multi-layer stacks usually suffer from poor bonding, porosity and dust between interfaces (§1) — the in-situ sedimented gradient avoids discrete bond lines (*inference*).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 3.02 (single λ/4, PZT) / 2.98 (gradient, PZT) / 3.06 MHz (gradient, PMN-PT) | Table 3 |
| −6 dB bandwidth | 86.6 % / 136.8 % / 174.7 % | Table 3, Fig. 5 |
| insertion loss | −23.1 / −21.3 / −20.3 dB | Table 3 |
| axial / lateral −6 dB resolution (wire phantom, 5 cm) | 0.82/2.3 mm, 0.31/2.5 mm, 0.30/2.4 mm | Table 5 |
| electrical impedance | 1-3 PZT fr ≈ 2.6 MHz, min ≈ 15 Ω; PMN-PT fr ≈ 2 MHz, min ≈ 10 Ω (unloaded, read off plot) | Fig. 4a-b |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | 1-3 PZT-5H/epoxy composite | Baoding Hongsheng Acoustical Electronics (ceramic) | active element | 0.56 mm, Ø10 mm, Z 15.8 MRayl, c 3912 m/s, kt 0.58, d33 ~610 pC/N | Table 1, Table 2 |
| piezo | 1-3 PMN-30PT/epoxy composite | Shanghai Institute of Ceramics (crystal) | active element | 0.56 mm, Z 15.9 MRayl, c 3893 m/s, kt 0.81, d33 ~1230 pC/N | Table 1, Table 2 |
| conductive | sputtered gold electrode | not reported | electrodes | 500 nm | §3.2 |
| epoxy-adhesive | Epo-Tek 301 | Epoxy Technology | matrix of matching layer | neat ≈ 3.2 MRayl, c ≈ 2650 m/s, 1.0 dB/cm @3 MHz | §3.1, Table 2 (layer 10) |
| filler-powder | tungsten nanoparticles | Aladdin-e | gradient filler | 0→~21 vol % over 0.2 mm, gives Z 3.2→8.2 MRayl | §3.1, Fig. 3f-g |
| matching | W/Epo-Tek 301 gradient layer | in-house | broadband matching | 0.2 mm, Z(x)=8.2e^(−4.7x) MRayl, c 1700→2650 m/s | Fig. 3h, Table 2 |
| matching | SiC-particle/epoxy λ/4 layer | not reported | reference single layer | 0.20 mm, Z 5.5 MRayl, c 2800 m/s, 1.0 dB/cm | Table 2, Fig. 4d |
| backing | unspecified backing | not reported | backing | 30 mm, Z 10.5 MRayl, c 1500 m/s, ~10 dB/cm @3 MHz | Table 2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — A 3 MHz, Ø10 mm 1-3 element with ~10–15 Ω minimum impedance is easy to drive from the STHV748 at ±90 V (a single 167 ns half-cycle suits 3 MHz); its broadband response means a short unipolar spike excites it well. Receive into the AD8334 LNA is fine; a series inductor/transformer to raise the low impedance toward 50 Ω would improve SNR, and a T/R limiter is needed. The gradient layer itself is the transferable part: W powder + Epo-Tek 301 on a commercial PZT plate, provided sedimentation can be controlled.

## Gaps / not reported
W particle size, per-sub-layer mix ratios, deposition/centrifuge parameters and cure schedule; backing composition; housing/lens; electrical tuning; drive voltage in volts (only 2 µJ); whether the gradient works on a monolithic PZT disc (Z ~34 MRayl) rather than a 1-3 composite.
