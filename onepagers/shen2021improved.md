# shen2021improved — LTspice equivalent circuit (Leach + lossy lines) of HF transducers incl. long cable

**Source:** Z. Shen, J. Xu, Z. Li, Y. Chen, Y. Cui, X. Jian, 2021, *Frontiers in Materials* 8:663109, doi:10.3389/fmats.2021.663109 · PDF `data/articles/shen2021improved.pdf` (not in git)
**Type:** single element / measurement (modelling) · **Band:** 11–20 MHz · **DIY relevance:** ★★☆

## In one sentence
A SPICE-runnable transducer model — Leach controlled-source piezo + lossy transmission lines for matching,
backing and the coax, all from measured material parameters — that predicts the impedance of three PZT-5H
single elements (11.3–19.6 MHz) with and without 0.5–2.5 m of 42 AWG cable better than PiezoCAD/KLM.

## Build intel
- **Piezo:** PZT-5H (CTS Electronic Components); No. 1: 170 µm PZT + 57 µm matching; No. 2: 185 µm + 53 µm;
  No. 3: 100 µm + 35 µm; aperture area 4.5 mm² (Table 1) (§Simulations). Designed fc from f = c/2d: 13.5,
  12.4, 23 MHz; measured 11.75, 11.3, 19.63 MHz — real elements run ~10–15 % low (§Discussion).
- **Backing:** conductive silver epoxy E-Solder 3022 (Von Roll Isola): 3200 kg/m3, 2250 m/s, α 4272 Np/m (Table 1).
- **Matching layer(s):** two "self-made" materials: 1773 kg/m3, 3300 m/s, 427 Np/m; and 2025 kg/m3, 2874 m/s,
  850 Np/m (Table 1); recipes not given. *inference*: Z ≈ 5.9 and 5.8 MRayl.
- **Electrodes & wiring:** bonded by Epo-tek 301 (thin, neglected in the model); 42 AWG coax (§Simulations, Fig. 5).
- **Electrical — model parameters for PZT-5H:** ρ 7850 kg/m3, c 4600 m/s, α 160 Np/m, εS 1050, "e33" 21
  (×10⁻¹² m²/N) (Table 1); C0 = εS·ε0·A/d; Leach integrator R1 = 1 kΩ, C1 = 1 F (§Theory, Eq. 1–7, Fig. 1).
- **Electrical — cable characterisation procedure (VNA/impedance analyser):** measure the cable input
  impedance with far end shorted and open; Zin = Z0·(ZL + Z0 tanh γL)/(Z0 + ZL tanh γL) (Eq. 10) gives Z0 and γ;
  then R, L, G, C from Z0 = √((R+jωL)/(G+jωC)) and γ = √((R+jωL)(G+jωC)) (Eq. 8–9, 11–14). For 42 AWG at 12 MHz:
  Z0 = 40.11 + 37.82i Ω, R 11.72, L 442.47 nH, C 59.68 pF, G 0.011 S; at 20 MHz: Z0 = 34.46 − 14.14i Ω, R 5.27,
  L 172.78 nH, C 109.72 pF, G 0.008 S (Table 2; per-length units not stated). Parameters taken at fc only, so
  the model drifts above ~35 MHz (§Results).
- **Electrical — cable effect:** longer cable raises abs Z at fc and shifts the resonance; effect grows with
  length (0.5/1.5/2.5 m) and frequency (Fig. 8–9).
- **Process tips & pitfalls:** fit the model to impedance magnitude, not phase (phase error larger); measured
  phase is sensitive to poling and test conditions; matching layer produces a second resonance peak that the
  KLM/PiezoCAD run missed (§Results, Table 3).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency (No. 1 / 2 / 3) | 11.75 / 11.3 / 19.63 MHz | §Results |
| abs Z at fc (No. 1 / 2 / 3), no cable | 89.58 / 82.65 / 41.67 Ω | §Results |
| phase at fc (No. 1 / 2 / 3) | −34.35° / −43.95° / −43.35° | §Results |
| model error (fc / abs Z / phase), No. 3 | 0.25 % / 3.63 Ω / 3.73° (PiezoCAD >10 % / >10 / 14.31°) | Table 3 |
| −6 dB bandwidth, insertion loss | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H | CTS Electronic Components | active element 100–185 µm | 7850 kg/m3, 4600 m/s, εS 1050, α 160 Np/m | Table 1 |
| backing | silver conductive epoxy | E-Solder 3022, Von Roll Isola | backing + electrode | 3200 kg/m3, 2250 m/s, α 4272 Np/m | Table 1 |
| matching | self-made matching material 1 | not reported | λ/4 matching | 1773 kg/m3, 3300 m/s, α 427 Np/m | Table 1 |
| matching | self-made matching material 2 | not reported | λ/4 matching | 2025 kg/m3, 2874 m/s, α 850 Np/m | Table 1 |
| epoxy-adhesive | Epo-tek 301 | Epoxy Technology | bonding layers | not reported | §Simulations |
| cable-connector | 42 AWG micro-coax | not reported | 0.5–2.5 m lead | Z0 ≈ 35–55 Ω complex at 12–20 MHz | Table 2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — These elements present ~40–90 Ω at fc, a convenient load for the STHV748 and close to what the
AD8334 front end prefers, so little tuning would be needed at 10–20 MHz; at our 1–10 MHz larger/thicker
elements will be more capacitive. The real value is the method: build an LTspice deck with our element
(Leach + lossy lines), the actual coax length measured open/short on the VNA, the STHV748 as a switched source
and the AD8334 input as load, to size tuning and see the cable's effect before soldering.

## Gaps / not reported
Matching layer recipes, aperture shape/focus, housing, pulse-echo waveform, bandwidth, insertion loss, units
of Table 2 R/L/C/G.
