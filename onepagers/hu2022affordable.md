# hu2022affordable — Affordable mini focused-ultrasound device for mouse BBB opening

**Source:** Hu, Chen, Yang, Gong, Chen, 2022, *IEEE Trans. Biomed. Eng.* 69(9):2723–2732, doi:10.1109/TBME.2022.3150781 · PDF `data/articles/hu2022affordable.pdf` (not in git)
**Type:** single element (focused, therapy) · **Band:** 1.5 / 3.0 / 6.0 MHz · **DIY relevance:** ★★☆

## In one sentence
Three ~$80 pre-focused PZT bowls (13 mm aperture, 10 mm focal length) from Del Piezo, air-backed, glued into a 3D-printed housing with Devcon epoxy, driven straight from a 50 Ω amplifier with no matching network — the simplest possible "buy a curved element, add two wires" focused transducer.

## Build intel
- **Piezo:** PZT ceramic DL-47 from Del Piezo Specialties LLC (West Palm Beach, FL), ~$80 per element; aperture 13 mm, focal length 10 mm (F# ≈ 0.77, *inference*); bought at 1.5, 3.0 and 6.0 MHz (§II-A, Fig. 1c). Element is supplied already curved/focused — no lens.
- **Electrodes & wiring:** "only required gluing two wires to the positive and negative electrodes" — glue type for wires not reported (§II-A).
- **Backing:** none — back face left in contact with air (air backing) (§II-A). Expect narrow-band, long ring-down (*inference*); fine for 6.6 ms therapy bursts.
- **Matching layer(s):** none reported.
- **Lens / focusing:** geometric focus from the curved element; focal size rule of thumb quoted: lateral ≈ λ·F#, axial ≈ 7λ·F#² (§IV, ref [52]).
- **Housing & sealing:** element encapsulated in a 3D-printed housing (Ultimaker printer, material not reported) with Devcon Epoxy Adhesive; housing extends into a coupling cone filled with ultrasound gel; two magnet pairs for quick attach/detach to the stereotaxic adapter; 3D-printed pointer marks the geometric focus. STL files open-source: github.com/ChenUltrasoundLabWUSTL/stereotactic-system (§II-A, §IV, Fig. 1b,d).
- **Electrical:** real part of Z at resonance 31–59 Ω (measured with Agilent E5061A + 85070E kit) → no electrical matching used (§II-A). C0 not reported. Driven by Keysight 33500B function generator + E&I 1020L power amplifier (~$10 k together, flagged as the costly part) (§II-A, §IV limitations).
- **Process tips & pitfalls:** a central hole could be drilled for a needle PCD sensor (§IV). Calibration done in degassed water with hydrophone (ONDA HGL-200) on a Velmex 3D stage, with/without ex vivo mouse skull (§II-B).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 1.5, 3.0, 6.0 MHz (nominal element frequencies) | §II-A |
| −6 dB bandwidth | not reported | — |
| lateral FWHM (with skull, measured) | 1.8 ± 0.1 / 1.0 ± 0.1 / 0.5 ± 0.0 mm | §III-A, Fig. 3e(i) |
| lateral FWHM (simulated) | 1.4 / 0.8 / 0.4 mm | §III-A |
| axial FWHM (measured) | 5.9 ± 0.1 / 3.6 ± 0.2 / 3.0 ± 0.1 mm | §III-A, Fig. 3e(ii) |
| focal volume (measured) | 9.7 / 2.0 / 0.3 mm³ | §III-A, Fig. 3e(iii) |
| skull transmission (measured) | 81.0 / 65.2 / 38.6 % | §III-A, Fig. 3e(iv) |
| Re(Z) at resonance | 31–59 Ω | §II-A |
| pressures used | 0.20–0.57 MPa peak negative (through skull) | §II-C |
| drive voltage / efficiency (kPa/V) | not reported | — |

Note: §III-A text labels the measured 1.8/1.0/0.5 mm values "axial" though they follow the lateral simulated values and Fig. 3e(i); treated here as lateral (paper inconsistency).

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT ceramic DL-47, spherically focused bowl | Del Piezo Specialties LLC | active element | 13 mm aperture, 10 mm focal length, 1.5/3/6 MHz, ~$80 each | §II-A |
| epoxy-adhesive | Devcon Epoxy Adhesive | Devcon Corp. | encapsulates element in housing | not reported | §II-A |
| backing | air | — | backing (none) | air-backed, narrow band | §II-A |
| housing-3dprint | 3D-printed housing + coupling cone + adapter + focus pointer | Ultimaker printer (resin/filament not reported) | holder, gel-filled coupling cone | open-source STL on GitHub | §II-A, §IV |
| other | magnets (2 pairs) | not reported | quick-release transducer mount | — | §II-A |
| other | ultrasound coupling gel | not reported | coupling in cone | c set to 1484 m/s in sim | §II-B |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Re(Z) 31–59 Ω at resonance is an easy load for the STHV748; at ±90 V a short burst will drive it well. For imaging/pulse-echo, the air backing makes the response very narrow-band (long ringing), so axial resolution will be poor; use multi-cycle bursts at the nominal frequency and a T/R switch/limiter in front of the AD8334. The 6 MHz, F# ≈ 0.8 bowl is a cheap way to get a sub-mm focal spot for C-scans or a test target. Long therapy bursts (6.6 ms) exceed what the STHV748 is designed for thermally — check duty cycle limits.

## Gaps / not reported
Bandwidth, pulse-echo response, C0, kPa/V efficiency, element thickness/diameter details, wire-attachment glue, 3D-print material, how the gel cone is sealed against the element face.
