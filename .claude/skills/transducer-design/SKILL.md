---
name: transducer-design
description: Design rules and formulas for DIY immersion piezoelectric transducers (1–10 MHz, single element and arrays) — piezo thickness, matching layers, backing, focusing lenses, beam geometry, array pitch/kerf, electrical impedance and tuning to a HV pulser + AD8334-class AFE. Use when computing a design number in a guide or checking a paper's numbers. piezOpen repo only.
---

# transducer-design

Textbook first-order rules (1D, KLM/Mason-level). Typical material values below are **order of
magnitude** — always prefer the supplier datasheet or the paper's value, and cite it.

## Piezo thickness (thickness mode, half-wave)
- `f_r ≈ N_t / t` with `N_t` the thickness frequency constant (datasheet, ~1900–2100 Hz·m for
  PZT-5A/5H/4 discs), equivalently `t = c_p / (2 f)` with `c_p` the longitudinal speed (~4000–4600 m/s).
- e.g. N_t = 2000 Hz·m: 1 MHz → 2.0 mm, 2.25 MHz → 0.89 mm, 3.5 MHz → 0.57 mm, 5 MHz → 0.40 mm, 10 MHz → 0.20 mm.
- Off-the-shelf discs/plates come in these thicknesses (Steminc, APC, PI Ceramic, CTS, Fuji…):
  pick the thickness, the frequency follows. Lateral dimension ≥ ~10× thickness for a clean
  thickness mode on discs; for array bars width/thickness ≲ 0.6.

## Acoustic impedances (Z = ρc, MRayl) — typical
PZT ~30–35 · 1-3 composite ~10–20 · water 1.48 · tissue ~1.6 · epoxy 2.5–3.5 · alumina-loaded
epoxy 4–8 · tungsten-loaded epoxy 4–25 (volume fraction dependent) · RTV silicone ~1.0–1.5 ·
PMMA ~3.2 · aluminium 17 · brass ~36 · air ~0.0004.

## Matching layers (λ/4 at f_c, `t = c_layer / (4 f_c)`)
- Single layer: `Z1 = sqrt(Zp·Zw)` (narrowband, ~7 MRayl for PZT→water) or Desilets
  `Z1 = (Zp·Zw²)^(1/3)` (broadband, ~4.2 MRayl).
- Two layers (Desilets): `Z1 = (Zp⁴·Zw³)^(1/7)` ≈ 8.9, `Z2 = (Zp·Zw⁶)^(1/7)` ≈ 2.3 MRayl.
- DIY: alumina- or tungsten-powder-loaded epoxy, cast thick then lapped to thickness; parylene
  or plain epoxy as outer layer. E.g. epoxy c≈2600 m/s → λ/4 = 130 µm at 5 MHz.

## Backing
- Air backing: max sensitivity, long ringdown (narrowband). Matched backing (Z≈Zp): short pulse,
  low sensitivity. Typical DIY compromise: tungsten- (or alumina-) loaded epoxy, 5–10 MRayl,
  thick enough / lossy enough to kill back reflections (thickness ≫ attenuation length).

## Beam geometry (water c = 1480 m/s; λ = c/f: 1 MHz 1.48 mm, 5 MHz 0.30 mm, 10 MHz 0.15 mm)
- Near-field length (circular, diameter D): `N = D² / (4λ)`. Natural focus at N.
- Focused: F-number `F# = F/D`; lateral −6 dB width ≈ `1.02 λ F#`; depth of field ≈ `7 λ F#²`.
- Lens focal length (spherical, radius R, lens speed c_L): `F = R / (1 − c_w/c_L)`.
  Concave lens if c_L > c_w (epoxy, PMMA, ~2500–2700 m/s → F ≈ 2.2 R); convex if c_L < c_w
  (RTV silicone ~1000 m/s). Alternatively press-focus the piezo/composite or use a curved plate.

## Arrays
- Pitch `p ≤ λ/2` for phased (steered) arrays, `p ≤ λ` (~0.75 λ) for linear sequential arrays
  (grating lobes at `sin θ_g = λ/p − sin θ_s`).
- Kerf as small as the saw allows (DIY: 50–200 µm); fill with soft epoxy or leave air.
- Element width/thickness ≲ 0.6 for bar mode (k33'), else lateral modes. 1-3 composites relax this.
- DIY routes: dice a PZT plate with a dicing/wire saw; flex PCB with individual electrodes
  under a monolithic plate (pseudo-array, more crosstalk); assemble individual pre-cut elements.

## Electrical
- Clamped capacitance `C0 = ε0·ε_r^S·A / t` (ε_r^S ≈ ½ ε_r^T, datasheet). Small elements at
  high f → high impedance (kΩ), large discs at low f → tens of Ω.
- Near resonance |Z| ≈ 1/(2π f C0) to first order; tune C0 with a parallel/series inductor
  `L = 1/((2π f)² C0)`, and/or a transformer to 50 Ω.
- Coax ~100 pF/m loads small elements: keep cables short, or match at the element.
- Pulser/AFE (owner's stack: HV pulser ≲ ±100 V, AD8334 LNA/VGA): unipolar/bipolar square
  burst; a T/R switch or the pulser's built-in receive state protects the AFE; check the
  element's 1/(ωC0) vs. pulser drive capability and AFE input impedance.

## Tests
Impedance analyser / NanoVNA (find f_r, f_a, k_t), pulse-echo off a steel/glass block in water
(−6 dB BW, ringdown), hydrophone or needle for beam maps.
