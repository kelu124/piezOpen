# leaoneto2021superresolution — 3 MHz PZT-5A probe in a 3D-printed ABS waveguide with a core-shell ball lens

**Source:** J. P. Leão-Neto, J. H. Uliana, A. L. C. Pavan, G. T. Silva, J. H. Lopes, 2021, *engrXiv preprint*, doi:10.31224/osf.io/vt8cp · PDF `data/articles/leaoneto2021superresolution.pdf` (not in git)
**Type:** single element, focused (external lens) · **Band:** ≈ 3 MHz · **DIY relevance:** ★★☆

## In one sentence
A home-made Ø 25 mm PZT-5A disc with W-epoxy backing and epoxy front layer is glued across the bottom of a water-filled FDM-printed ABS tube whose conical tip holds a steel-core/rexolite-shell ball lens, focusing to 0.65 λ at ≈ 8 mm — a cheap recipe source (Huntsman epoxies, printed housing) with a clear warning about wave leakage through printed walls.

## Build intel
- **Piezo:** PZT-5A disc, Ø 25 mm, 1 mm thick; Table I: ρ 7750 kg/m³, c 4350 m/s, Z 33.7 "MPa" (MRayl); "first measured resonance … nearly 3 MHz" (§II-B, Table I). Supplier not reported.
- **Backing:** "75 % epoxy (Huntsman Araldite AW106/HV853) and tungsten powder", 10 mm thick; Table I: ρ 1210 kg/m³, c 2600 m/s (§II-B, Table I). wt % vs vol %, W particle size and cure not reported.
- **Matching layer:** Huntsman GY279/HY956 epoxy, 0.125 mm, called "λ/4"; Table I: ρ 1100 kg/m³, c 2550 m/s (§II-B, Table I). Deposition method not reported.
- **Lens / focusing:** core-shell ball lens, carbon-steel core a = 3 mm, rexolite shell b = 6.4 mm, glued with Araldite at the case tip, 75 mm from the actuator; system focus 16 λ beyond the lens (§II-B, Fig. 1).
- **Housing & sealing:** FDM ABS hollow cylinder, 2 mm wall, h = 50 mm, cone-trunk tip θ = 75° (chosen from COMSOL sweep h = 10/23/50 mm, θ = 65/75°), filled with distilled water; the disc seals the open bottom (§II-B, §III-A, Figs. 3–4).
- **Electrical:** driven by Olympus 5900PR, 100 V, 100 Hz PRF, 50 Ω damping (§II-C). C0, abs Z not reported.
- **Process tips & pitfalls:**
  - **Spurious path through the ABS wall** (c ≈ 2040 m/s): arrives 3.6 µs before the main pulse at −8 dB at focus; gated out with a 1.5 µs moving gate (§III-B, Fig. 5). *Inference:* decouple element from printed walls (soft gasket/RTV) in any 3D-printed housing.
  - Asymmetric −10 dB sidelobe attributed to lens/case misalignment; suggest micrometer-assisted assembly (§III-B, Fig. 6).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | ≈ 3 MHz | §II-B, Table I |
| −6 dB bandwidth | 1.8 MHz (≈ 60 % FBW, *inference*) | §III-C, Fig. 7 |
| lateral resolution (PSF) | 0.33 mm = 0.65 λ | §III-B, Fig. 6 |
| axial resolution | 0.75 mm = 3 λ/2 | §III-C, Fig. 7 |
| depth of field | 3.15 mm = 6.3 λ | §III-B, Fig. 6 |
| sidelobe | −10 dB (asymmetric) | §III-B |
| insertion loss | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5A disc | not reported | active element | Ø 25 mm × 1 mm, ρ 7750 kg/m³, c 4350 m/s, Z 33.7 MRayl | Table I |
| backing | tungsten powder in epoxy (75 % epoxy, basis not stated) | Huntsman Araldite AW106/HV853 + W powder | backing, 10 mm | Table I: ρ 1210 kg/m³, c 2600 m/s, Z listed 31.5 (inconsistent) | §II-B, Table I |
| epoxy-adhesive | Araldite AW106/HV853 | Huntsman | backing matrix | not reported | §II-B |
| matching | epoxy | Huntsman GY279/HY956 | front layer 0.125 mm | ρ 1100 kg/m³, c 2550 m/s | §II-B, Table I |
| lens | carbon steel core + rexolite shell ball | not reported | core-shell focusing lens | a 3 mm, b 6.4 mm | §II-B |
| epoxy-adhesive | Araldite | Huntsman | glues lens to case tip | not reported | §II-B |
| housing-3dprint | ABS (FDM) | not reported | water-filled waveguide case | 2 mm wall, c ≈ 2040 m/s | §II-B, §III-B |
| other | distilled water | — | coupling fluid inside case | — | §II-B |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — A Ø 25 mm × 1 mm PZT-5A disc has C0 of several nF and a low abs Z near resonance; the paper drove it at 100 V with 50 Ω damping, close to the STHV748's ±90 V, so drive amplitude is comparable, but the pulser's source impedance into a multi-nF load will slow edges — use a single ≈ 170 ns half-period pulse and check the HV rail current. Receive through a T/R limiter into the AD8334 directly; a series inductor could tune out C0. AD9633 at 64 MS/s oversamples a 3 MHz echo comfortably (they used 20 MS/s).

## Gaps / not reported
Table I is internally inconsistent: backing ρc = 3.1 MRayl not 31.5, matching ρc = 2.8 MRayl not 9 (units given as "MPa"); a 1 mm disc at 4350 m/s resonates at ≈ 2.2 MHz, not 3 MHz; λ/4 in GY279 at 3 MHz ≈ 0.21 mm, not 0.125 mm (*inference*). Also missing: W fraction basis and grain size, cure schedules, electrode/wiring, C0, insertion loss, hydrophone sensitivity.
