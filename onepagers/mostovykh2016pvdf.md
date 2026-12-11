# mostovykh2016pvdf — Handmade floating hydrophone from a 25 µm PVDF Bauer shock gauge

**Source:** P. Mostovykh, M. Arrigoni, 2016, *15es Journées de l'Hydrodynamique* (ENSTA Bretagne), French conference paper (French title and abstract, body in English), no DOI · PDF `data/articles/mostovykh2016pvdf.pdf` (not in git)
**Type:** measurement (receive-only hydrophone) · **Band:** 40–200 kHz calibrated · **DIY relevance:** ★☆☆

## In one sentence
A commercial 25 µm PVDF Bauer shock gauge, wrapped in adhesive insulator and aluminium tape and hung
unbacked in water, works as a linear but strongly orientation-dependent hydrophone calibrated at
40–200 kHz against a RESON TC4034; the packaging recipe is reusable for a DIY PVDF receiver, but the
5 × 5 mm active area is far too large for 1–10 MHz work.

## Build intel
- **Piezo:** commercial Bauer PVDF shock gauge, strip 25 × 60 mm × 25 µm, Au electrodes, largest active area chosen: 5 × 5 mm (p.3 §2.2, Fig. 2). Supplier not named.
- **Electrodes & wiring:** gauge leads extended with copper conductive tape → Amphenol FFC/FPC card connector → soldered to the inner conductors of two identical 6 m RG174 coax with BNC; the two shields joined together (each lead read on its own channel) (p.3 §2.2).
- **Backing:** none on purpose — the gauge "floats"; PVDF/water Z mismatch ≈2.5×, so it reflects little and is minimally intrusive (p.2 §2.1).
- **Housing & sealing:** 50 µm PVDF adhesive insulator film on both faces; then 80 µm adhesive aluminium tape rolled around the gauge end, overlapping itself 10 mm on each side — this is both the electrical shield and the waterproofing. Final thickness 0.59–0.63 mm, width 50 mm, active area 10 mm from the bottom edge, total length > 100 mm; hung from a long screw to set depth and angle (p.3 §2.2).
- **Electrical:** each lead to a Kistler charge amplifier (5011 and 5018), 1 MHz passband, into an NI 10-channel DAQ; gain settings per drive level in Table 1 (p.4, p.7 Table 1).
- **Calibration procedure:** source 100 kHz nominal (up to 398 V supply), tank 3 × 4 × 2.75 m, depth 780 mm, distances 500 and 1000 mm, 100 shots averaged; amplitude from Hilbert-transform envelope over 30–95 % of the tone burst (p.3–6 §2.2).
- **Process tips & pitfalls:** (1) the handmade cable picks up several times more noise than the RESON one before the acoustic arrival (Fig. 3, p.4) — shielding is the weak point; (2) the two leads differ by 1.2×, attributed to the two charge amplifiers (§2.3.2); (3) a 5 mm square aperture has its first spatial-averaging null at ≈300 kHz (p.2 §2.1); (4) angle could only be set to ±5° by eye (p.3); (5) unexplained ≈2× sensitivity difference between the 500 and 1000 mm series (§2.3.2); (6) a 35 kHz drive produced a dominant 105 kHz harmonic — check the actual frequency (p.6).

## Measured performance
| quantity | value | locator |
|---|---|---|
| calibrated band | 40–200 kHz | §3, Fig. 6 |
| sensitivity, normal incidence | ≈0.10–0.22 fC/Pa (500 mm), ≈0.23–0.41 fC/Pa (1000 mm) | Fig. 5 |
| sensitivity peak | ≈90 kHz at normal incidence, ≈110 kHz at 135° | §2.3.3, Fig. 6 |
| angular dependence | 2–3× higher at oblique incidence than normal | §2.3.4, Fig. 7 |
| linearity | linear and hysteresis-free over ~2 decades (≈150–450 kPa range shown) | §2.3.2, Fig. 5 |
| theory (1D strain) | 0.13–0.88 fC/Pa depending on PVDF data set | Table 2, Fig. 9 |
| −6 dB bandwidth | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PVDF Bauer shock gauge | commercial, supplier not named | sensing element | 25 µm, Au electrodes, 5 × 5 mm active area | §2.2, Fig. 2 |
| conductive | copper conductive tape | not reported | lead extension | not reported | §2.2 |
| cable-connector | FFC/FPC card connector | Amphenol | joins tape leads to coax | not reported | §2.2 |
| cable-connector | RG174 coax, 6 m, BNC | not reported | signal leads, shields joined | not reported | §2.2 |
| other | PVDF adhesive insulator film | not reported | electrical insulation both faces | 50 µm | §2.2 |
| other | adhesive aluminium tape | not reported | shield and waterproofing wrap | 80 µm, 10 mm overlap | §2.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Receive-only and characterised far below our band, so it is not a transducer we would
drive. The reusable idea is a cheap PVDF reference receiver for checking our 1–10 MHz transducers: keep
the PVDF/insulator/Al-tape wrap but cut the active area to ≤ 0.5–1 mm (spatial averaging), and replace
6 m of RG174 + charge amplifier by a short lead into a high-impedance voltage preamp near the film
before the AD8334 (a 25 µm, 25 mm² film is ~100 pF; metres of coax would divide the signal heavily).
Calibrate against a commercial hydrophone, keep orientation fixed and normal, as this paper shows how
angle-sensitive an unbacked film is.

## Gaps / not reported
Gauge supplier and part number, film capacitance, MHz response, −6 dB bandwidth, phase/polarity of the
charge (flagged as open, footnote 3 p.11), explanation of the distance-dependent sensitivity.
