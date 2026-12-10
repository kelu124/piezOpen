# sherrit2007characterization — Characterization of piezoelectric materials for transducers

**Source:** S. Sherrit, B.K. Mukherjee, 2007, *arXiv preprint* (JPL & Royal Military College of Canada), doi:10.48550/arxiv.0711.2657 · PDF `data/articles/sherrit2007characterization.pdf` (not in git, 45 p)
**Type:** material / measurement · **Band:** any (thickness-mode examples ~2 MHz) · **DIY relevance:** ★★☆

## In one sentence
How to turn an impedance-analyser/VNA sweep of a piezo plate or disc into its material constants (fs, fp →
kt, c33D, εS, h33, losses) and into BVD / complex-circuit / Mason / KLM models — with the measurement
precautions and a full complex property set for commercial PZTs (CTS 3203HD, Ferroperm Pz27, EDO, Channel).

## Build intel
- **Piezo — rule of thumb:** commercial PZT ≈ 2 MHz per mm in the resonance dimension (N ≈ 2000 Hz·m,
  v ≈ 4000 m/s) (§1.3, p. 11).
- **Characterisation — thickness mode (IEEE 176-1987):** fs = max conductance G, fp = max resistance R;
  kt² = (π/2)(fs/fp)·tan[(π/2)(1 − fs/fp)] (Eq. 0.55); c33D = 4ρ·t²·fp² (Eq. 0.51); εS33 = permittivity
  well above resonance (ideally ~2fp) (Eq. 0.56), low-frequency εLF = εS/(1 − kt²) (Eq. 0.57);
  h33 = kt·√(c33D/εS), e33 = h33·εS, c33E = c33D·(1 − kt²) (Eq. 0.58–0.60) (§1.3.1, p. 13–14).
  Dielectric loss tanδ only from the high-frequency (clamped) capacitance (p. 14).
- **Characterisation — losses:** imaginary part of fp = half-width at half max around fp; Im kt from the
  ratio of widths at fs and fp (§1.3, p. 10–11). Smits' 3-point iterative fit gives complex c, ε, k exactly
  from three impedance points around resonance (§1.3.2, Eq. 0.72–0.89). Mechanical Q from complex stiffness;
  attenuation ∝ frequency (§1.2.1).
- **Characterisation — radial mode of a disc:** needs fs1, fs2, fp1; rs = fs2/fs1 → Poisson ratio and η via
  cubic/quartic polynomials (Table 4), then c11p, s11E, s12E, kp (§1.3.1, Eq. 0.61–0.71).
- **Measurement precautions:** (a) impedance spans up to 6 decades between fs and fp — check the instrument's
  accuracy range; (b) always apply open/short fixture compensation, especially with home-made holders; (c) use
  recommended aspect ratios so modes are isolated (Fig. 1); (d) attach leads at nodal points, light contact
  force and mass, symmetric mounting; (e) electrode sheet resistance ≪ resistance at resonance (§1.3.1, p. 12).
- **Electrical — models:** BVD (C0, C1, L1, R1) is IEEE-recommended but 4 real parameters cannot represent
  a lossy resonance (needs 3 complex constants); complex circuit: C_LF = C0 + C1, fp = 1/(2π√(L1·C1C0/(C1+C0))),
  fs = 1/(2π√(L1C1)) with complex C0, C1, L1 (Eq. 0.94–0.99, Fig. 4); collapse to BVD by moving losses into R1
  at resonance (§1.3.4). Mason and KLM with complex constants give identical spectra to the exact solution;
  layers (backing, matching, tuning parts, medium) can be cascaded (§1.3.5, Fig. 5–8, Table 6).
- **Worked numbers — CTS 3203HD disc, t = 1 mm, Ø 15 mm:** ρ 7800, c33D 1.77×10¹¹ (1 + 0.023i) N/m²,
  εS33 1.06×10⁻⁸ (1 − 0.053i) F/m, h33 2.19×10⁹ V/m, kt 0.536, C0 1.87 nF, vD 4674 m/s; epoxy layer 1 mm:
  ρ 1100, c33D 5.3×10⁹ (1 + 0.1i) (Table 7, Fig. 9).
- **High drive (pitfalls):** impedance meters drive ~1 V, i.e. linear regime only; at high drive, self-heating
  shifts and "hops" the resonance (sweep-up vs sweep-down hysteresis, hard PZT Channel 5800), can melt leads or
  crack the sample; use burst/duty-cycled measurement (§1.4.5, Fig. 20–21). Poled ceramics age
  logarithmically; high field/stress accelerates depoling (§1.1).

## Measured performance
| quantity | value | locator |
|---|---|---|
| kt, CTS 3203HD | 0.536 (1 − 0.005i) | Table 7 |
| C0, 1 mm × Ø 15 mm 3203HD | 1.87 nF | Table 7 |
| d33 (pC/N): 3203HD / Pz27 / Channel 5804 / EDO EC-65 / EC-69 | 584 / 336 / 219 / 357 / 201 (real parts) | Table 5 |
| centre frequency, bandwidth | not applicable (material chapter) | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | soft PZT | CTS 3203HD (ex-Motorola) | characterised plate/disc | ρ 7800, d33 584−18i pC/N, ε33T 3.01e-8 F/m, vD 4674 m/s, kt 0.536 | Table 5, Table 7 |
| piezo | PZT | Ferroperm Pz27 | full matrix | ρ 7700, d33 336−7.2i pC/N, ε33T 1.37e-8 F/m | Table 5 |
| piezo | hard PZT | Channel Industries 5804 | full matrix | ρ 7550, d33 219−1.3i pC/N, ε33T 0.977e-8 F/m | Table 5 |
| piezo | PZT | EDO EC-65 / EC-69 | full matrix | ρ 7500, d33 357 / 201 pC/N | Table 5 |
| piezo | porous PZT (P = 21 %) | Ultrashape UPC 8 | full matrix | ρ 6250, d33 254 pC/N | Table 5 |
| piezo | 1-3 PZT-polymer composite (30 % PZT) | MSI | full matrix | ρ 3190, d33 406 pC/N | Table 5 |
| epoxy-adhesive | epoxy layer (generic) | not reported | modelled backing | ρ 1100, c33 5.3e9 (1 + 0.1i) N/m² | Table 7 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Use this as the procedure for qualifying each bought PZT plate before building: VNA sweep in air
with fixture compensation → fs, fp → kt and εS (Eq. 0.55–0.57) to check vendor data and poling. The 3203HD
example (1 mm, Ø 15 mm, C0 ≈ 1.9 nF, ~2.3 MHz) gives abs X ≈ 37 Ω at 2.3 MHz — a heavy capacitive load for one
STHV748 channel (2 A peak) at ±90 V; a shunt inductor (~2.5 µH) would tune it. Our ±90 V on a 1 mm plate is
~90 V/mm, well under typical coercive fields, so linear small-signal constants should hold; heating is
negligible at imaging duty cycles.

## Gaps / not reported
Transducer construction, backing/matching recipes, immersion data; full Table 7 stainless-steel values only
partly legible in the text extraction.
