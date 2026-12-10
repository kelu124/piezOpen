# chen2021recent — Optimization design methods for piezoelectric ultrasonic transducers (review)

**Source:** D. Chen, L. Wang, X. Luo, C. Fei et al., 2021, *Micromachines* 12(7):779, doi:10.3390/mi12070779 · PDF `data/articles/chen2021recent.pdf` (not in git)
**Type:** measurement / modelling (review) · **Band:** 1–500 MHz examples · **DIY relevance:** ★☆☆

## In one sentence
A short survey of how transducer designs are optimised — analytical models, equivalent-circuit models
(KLM, Mason), FEM (PZFlex, COMSOL, ANSYS), and then wrapping them, or a neural-network surrogate trained on
PiezoCAD runs, in a GA/PSO optimiser — with headline results but almost no build recipes.

## Build intel
- **Electrical / modelling — method ladder:** (1) analytical (Rayleigh–Sommerfeld for fields) and
  equivalent-circuit models (KLM, Mason) with trial-and-error — fast, few parameters, lower accuracy; (2) FEM —
  accurate, slow; (3) model + intelligent optimiser (evolutionary, PSO, nonlinear programming); (4) data-driven
  surrogate (GA-BP neural net trained on simulated data) + PSO — most parameters, needs training data
  (§2, §3, Table 1).
- **Electrical — equivalent circuit:** in an ECM, acoustic layers (piezo, backing, matching) are loads on a
  transmission line, so acoustic and electrical matching networks can be studied separately (§2.2).
- **Examples with numbers (for sanity checks only):**
  - ECM + PSO design (Chen et al.): fc 6.3 MHz, −6 dB BW 68.25 % (§3.1, Fig. 7C).
  - NN surrogate + PSO, transmitting PUT: fc 1.07 MHz, insertion loss 7.2 dB (§3.2, Fig. 8A).
  - 1-3 piezocomposite with multi-matching layers, NN + modified PSO: fc 5.672 MHz, BW 50.08 %, pulse width
    0.295 µs (§3.2, Fig. 8C).
  - Matching-layer thickness optimisation (Ag-epoxy + parylene C) by NN + improved PSO: BW 68.5 %, echo
    width 0.123 µs, better than λ/4 design (§3.2, Fig. 9B).
  - COMSOL-designed medical phased array: fc 3.0 MHz, BW 89.9 %, axial/lateral resolution 0.5/1.8 mm (§2.3,
    Fig. 6B).
  - PZFlex 5 MHz 1-3 piezocomposite vs bulk PZT: BW 40.6 %, 18 mV peak (higher than PZT) (§2.3, Fig. 5D);
    dual-layer PMN-PT + PZT best at 7.5:2.5 thickness ratio (§2.3, Fig. 5E).
  - Mason-designed 2-2 composite: BW 21.28 % → 35.54 % (§2.2, Fig. 4D); ECM model of a 1-3 composite with
    matching layer within 5.3 % of experiment (§2.2, Fig. 3E).
- **Process tips & pitfalls:** none specific; the paper stresses that model accuracy, not the optimiser,
  limits design accuracy (§4).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | e.g. 1.07, 3.0, 5.672, 6.3 MHz (cited works) | §2.3, §3 |
| −6 dB bandwidth | 50.08–89.9 % (cited works) | §2.3, §3 |
| insertion loss | 7.2 dB (1.07 MHz design) | §3.2 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| matching | silver-loaded epoxy | not reported | 1st matching layer, thickness optimised | not reported | §3.2, Fig. 9B |
| matching | parylene C | not reported | 2nd matching layer | not reported | §3.2, Fig. 9B |
| piezo | PZT-5H / PDMS composite | not reported | flexible piezocomposite | bend radius < 5 mm | §2.3 |
| piezo | 1-3 piezocomposite | not reported | imaging element | not reported | §2.3, §3.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Nothing here is stack-specific. The practical idea worth borrowing is cheap: put a KLM model
(e.g. an open-source KLM script) inside scipy's optimiser with an objective that includes the electrical side
— STHV748 source impedance, a tuning inductor value, cable, and AD8334 input — so thickness, matching and
tuning are chosen together rather than by trial-and-error.

## Gaps / not reported
Material recipes, dimensions, electrical impedance and tuning values of the cited designs; it is a pointer
list to the original papers.
