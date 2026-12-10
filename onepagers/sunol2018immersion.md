# sunol2018immersion — Low-cost air-backed 2 MHz immersion transducer (APC 850 + Weicon epoxy)

**Source:** F. Suñol, D. A. Ochoa, L. R. Suñé, J. E. García, 2018, *Instrumentation Science & Technology*, doi:10.1080/10739149.2018.1518876 (UPC post-print; page numbers below are post-print pages) · PDF `data/articles/sunol2018immersion.pdf` (not in git)
**Type:** single element (flat) · **Band:** 2 MHz · **DIY relevance:** ★★★

## In one sentence
An all-catalogue 2 MHz flat immersion transducer — off-the-shelf APC 850 disc with wrap-around electrodes, air backing in a paraboloid cavity of a PVC/PP body, and a hardware-store epoxy matching layer — characterised as a face-to-face pair in tap water; the simplest possible first build, but narrowband (air backing).

## Build intel
- **Piezo:** APC 850 soft PZT disc, Ø 10 mm × 1 mm; ρ 7600 kg/m³, d33 400 pC/N, Tc 360 °C, Qm 80, c 4350 m/s → fs = c/2h ≈ 2 MHz (§Active element, eq. 1, p. 5–6).
- **Electrodes & wiring:** silver **wrap-around** electrodes so both wires are soldered on the rear face and the front stays flat (§Active element, p. 6; Fig. 2). Solder temperature and wire type not reported.
- **Backing:** **air**, in a paraboloid cavity y = −x²/8 + 2 (units not stated, presumably mm) with focus at the disc centre; disc sits on an annular support ring of the housing (§Backing material, §Housing, p. 9–10, Fig. 2). Chosen for maximum sensitivity, not bandwidth.
- **Matching layer:** Weicon MS-1000 two-part epoxy, Z = 4.3 MRayl computed from its elastic constants (eq. 9), "between" √(ZaZm) and (ZaZm²)^(1/3) (§Matching layer, p. 8). Cast thick (≈ 3.5 mm) and thinned down; optimum found 0.45 mm (§Geometrical and resonance effects, p. 16, Fig. 8). Deposition/lapping method not detailed.
- **Housing & sealing:** axisymmetric PVC or polypropylene body; solder joints and cables sealed with Weicon Flex+Bond hybrid polymer (§Housing, p. 10–11).
- **Electrical:** bare disc abs Z minimum at ≈ 2 MHz with Δφ ≈ 170°; assembled fs = 2.02 MHz, radial modes damped by the housing (p. 14, Fig. 5). Instrument: Agilent 4294A. Drive: single rectangular pulse from a battery-fed pulser (p. 11).
- **Process tips & pitfalls:**
  - Optimum pulse width tw = (2n+1)/(2fs); measured best 260 ns vs 250 ns predicted (eq. 16, p. 14–15, Fig. 6 left).
  - Received amplitude falls smoothly with matching thickness and abruptly above 3 mm; the 0.9 mm periodicity predicted by eq. 4 was **not** observed → authors conclude thickness "not critical below 3 mm" (p. 16–17, Fig. 8).
  - Housing clamps the radial modes — useful side effect (p. 14).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre / resonance frequency | 2.02 MHz (assembled) | p. 14, Fig. 5 |
| −6 dB bandwidth | not reported | — |
| insertion loss / sensitivity | not reported (only relative p-p amplitudes, 512× averaging) | p. 11 |
| optimum drive pulse | 260 ns single rectangular pulse | p. 15, Fig. 6 |
| linearity | linear up to 10 V drive (r = 10 cm, θ = 0°, dℓ = 0.5 mm) | p. 15, Fig. 6 right |
| near-field length | ≈ 3.4 cm (D²f/4c) | eq. 17, p. 16, Fig. 7 |
| beam | collimated, large loss beyond ≈ 5° misalignment | p. 16, Fig. 7 right |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | soft PZT disc, wrap-around Ag electrodes | APC 850 (APC International) | active element | Ø 10 mm × 1 mm, ρ 7600 kg/m³, d33 400 pC/N, Qm 80, c 4350 m/s, Tc 360 °C | p. 5–6 |
| matching | two-part epoxy resin | Weicon MS-1000 | front matching layer | Z 4.3 MRayl (computed), optimum 0.45 mm at 2 MHz | p. 8, p. 16 |
| backing | air (paraboloid cavity) | — | backing | maximum mismatch, undamped | p. 9–10 |
| housing-3dprint | PVC or polypropylene (machined) | not reported | housing with annular seat | axisymmetric | p. 10 |
| silicone-encapsulant | hybrid polymer sealant | Weicon Flex+Bond | seals solder joints and cable | not reported | p. 10–11 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Easy to drive: a Ø 10 mm × 1 mm PZT-5A-class disc has C0 of roughly 1 nF and low abs Z near 2 MHz, so a single 250 ns STHV748 pulse (`pwidth`) at up to ±90 V is fine (paper only tested to 10 V, so check linearity/heating above). Receive on the AD8334 needs a T/R limiter as usual; signal levels should be large. Main drawback is the long ring-down (air backing, Qm 80): fine for through-transmission/flow sensing, poor axial resolution in pulse-echo, and the 4-channel ringing may blind the near range. Swap the air cavity for a W-epoxy backing for imaging.

## Gaps / not reported
Bandwidth, pulse-echo waveform, insertion loss, C0 / abs Z values, solder procedure, how the MS-1000 layer was cast and thinned, measured c/ρ of MS-1000 (0.45 mm optimum implies c ≈ 3600 m/s if λ/4 — *inference*, high for an unfilled epoxy), cost.
