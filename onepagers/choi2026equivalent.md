# choi2026equivalent — Equivalent-circuit models (Mason, KLM, BVD and variants) for medical piezo transducers

**Source:** H. Choi, 2026, *Sensors* 26(19):6299, doi:10.3390/s26196299 · PDF `data/articles/choi2026equivalent.pdf` (not in git)
**Type:** measurement / modelling (review) · **Band:** examples 4–12 MHz · **DIY relevance:** ★★☆

## In one sentence
Side-by-side review of the circuit models used to predict a piezo element's electrical impedance and
pulse-echo — Mason, KLM, BVD, SPICE-friendly controlled-source/lossy-line versions, multi-branch and lossy
BVDs — with the extraction formulas, so one can pick a model for designing a matching network from a VNA
sweep (BVD) or for designing the stack before building it (KLM/Mason).

## Build intel
- **Electrical — which model when:** KLM / Mason when material and layer data are known (pre-build design;
  PiezoCAD is KLM-based); BVD when only a measured impedance exists — it has no one-to-one link to material
  properties but is compact for circuit design (§1, §2).
- **Electrical — Mason / KLM parameters:** C0 = ε0·εr·A/d, N = h33·C0 (Eq. 1); KLM transformer
  Φ = k·(π/(ω0·C0·Z0))^½·sinc(ω/2ω0) (Eq. 3); clamped εS = εT(1 − kt²) and loss tanδ enter C0 in the Zawada KLM
  (Eq. 32–33) (§2, §3).
- **Electrical — BVD extraction (single mode):** C0 from resonance data (Eq. 5, printed as
  abs(Xres/√(Rres²+Xres²))/ωres — check dimensions before use); C1 = C0·((ωanti/ωres)² − 1) (Eq. 6);
  L1 = 1/(ωres²·C1) (Eq. 7); R1 = loss at resonance (§2, Fig. 1c).
- **Electrical — multi-branch BVD from an impedance analyser:** parallel BVD branches, one per resonance;
  series resonance = max abs Y (imaginary part of the branch term zero) → R1, C01; parallel resonance = min
  abs Y (real part zero) → L1 (Eq. 18–22, Fig. 13). Lossy BVD (Guan) adds R0, R1 for leakage and dielectric
  loss, series RLC branches for each mode (Fig. 9); Fattah adds dielectric, mechanical and radiation R and
  Qm (Eq. 16–17, Fig. 10).
- **Electrical — modified BVD (Choi 2012) on a 6 MHz PZT-5H element:** at anti-resonance abs Z: measured
  91.4 Ω, plain BVD 59.8 Ω, modified BVD 119.6 Ω; phase 2.2°, −38.4°, 2.9° — the extra loss branch fixes the
  phase error (§3, Fig. 14, Eq. 23–31).
- **Electrical — SPICE:** Mason's negative C0 and frequency-dependent transformer break SPICE convergence;
  dropping −C0 gives large kt and fr/fa errors in high-coupling elements; the exact fix is controlled sources
  (Leach), at the cost of transient-convergence trouble (§3, §4, Fig. 3, Fig. 5).
- **Electrical — cable:** lossy-line + controlled-source model with the coax as another lossy line (Shen et
  al. 2021 = shen2021improved) runs in LTspice; long cable lowers echo amplitude (§3, Fig. 17).
- **Model accuracy numbers:** PVDF transducer: measured echo 0.1202 Vpp at 8.27 MHz; KLM 0.1103 Vpp at 8.4 MHz;
  Mason 0.1126 Vpp; controlled-source lossy model matched (text gives 0.1295 and 0.1202 Vpp in two places —
  inconsistent) (§3, Fig. 16). Zawada KLM for 11.75 / 11.30 MHz HIFU elements: fc error 0.08 % / 1.5 %, abs Z
  error < 10 Ω (§3, Fig. 18).
- **Piezo choice (context):** PZT-5H dominates arrays (coupling, Curie T, cost); PMN-PT high d33/k33 but low
  depoling T; LiNbO3 low εr for high-frequency single elements (§1).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 6 MHz PZT-5H example; 8.27 MHz PVDF; 11.3–11.75 MHz HIFU | §3 |
| −6 dB bandwidth | not reported | — |
| abs Z at anti-resonance, 6 MHz PZT-5H | 91.4 Ω, phase 2.2° | §3, Fig. 14 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H | not reported | element modelled with modified BVD | 6 MHz, abs Z 91.4 Ω at anti-resonance | §3 |
| piezo | PVDF film with silver electrodes | not reported | wideband element modelled with lossy line | 8.27 MHz echo | §3, Fig. 16 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — For our workflow the BVD route is the useful one: VNA sweep of the element in water → fit
C0, R1, L1, C1 (Eq. 5–7, or the multi-branch method) → simulate the STHV748 (low-ohm switch, ±90 V) and the
AD8334 input in LTspice with the BVD as load, then choose the shunt/series tuning L and the protection network.
Use the KLM model (or PiezoCAD/an open KLM script) before building, to pick thickness, backing and matching.
Model the coax explicitly above ~5 MHz or when cable > ~1 m.

## Gaps / not reported
No new measurements; few numeric component values; Eq. 5 as printed is dimensionally questionable; no
guidance on fitting tools or VNA calibration.
