# Build guide — 2 MHz air-backed immersion transducer from a Ø10 mm disc (after Suñol et al. 2018)

> A summary of [sunol2018immersion](../literature/sunol2018immersion.md). Values come from the paper unless marked
> *inference*. The paper describes the design, not every assembly step: steps marked *inference* fill the gaps
> with standard practice.

## What you get
| Parameter | Value | Source |
|---|---|---|
| Centre / resonance frequency | 2.02 MHz (assembled) | Fig. 5 |
| Aperture | Ø 10 mm, flat | Active element |
| Beam | collimated; near field ends at 3.4 cm; < 5° misalignment tolerance | Fig. 7, eq. 17 |
| Backing | air (high sensitivity, long ring-down) | Backing material |
| Drive | single pulse, tw ≈ 260 ns; linear up to 10 V tested | Fig. 6 |

## Bill of materials
| Item | Spec | Source in paper | Off-the-shelf alternative |
|---|---|---|---|
| Piezo disc | APC 850, Ø 10 × 1 mm, wrap-around silver electrodes | Active element | Steminc SMD10T1 / PI PIC255 Ø10×1 (*inference*); wrap-around makes it much easier |
| Matching layer | Weicon MS-1000 2-part epoxy, Z ≈ 4.3 MRayl | Matching layer | any epoxy with Z ≈ 3–5 MRayl; alumina-loaded epoxy |
| Housing | PVC or polypropylene rod, axisymmetric | Housing | 3D-printed PLA/PETG housing, sealed (*inference*) |
| Sealant | Weicon Flex+Bond hybrid polymer | Housing | MS-polymer sealant, RTV silicone |
| Cable | coax (not specified) | — | RG174 50 Ω + BNC/SMA (*inference*) |

## Tools
Lathe (or 3D printer), soldering iron with low-temperature solder (*inference*: keep the PZT far below
Tc = 360 °C, and keep it brief to avoid depoling or lifting the silver), fine abrasive paper and calipers or a
micrometer for thinning the matching layer, impedance analyser or NanoVNA.

## Steps
1. **Housing**: turn or print a cylindrical body with:
   - a seat (annular ledge) at the front for the disc;
   - behind the seat, a **paraboloid air cavity** y = −x²/8 + 2 (focus at the disc centre; for x in mm, a 4 mm
     deep, Ø 8 mm cavity — *inference* on units);
   - a cable channel to the rear.
2. **Wire the disc**: solder the coax core and shield to the two pads on the rear (wrap-around) face. Keep the
   joints small so the disc still seats flat (*inference*).
3. **Check the bare disc**: impedance sweep. Expect an |Z| minimum near 2 MHz with Δφ ≈ 170°, plus small radial
   satellite peaks (Fig. 5 left).
4. **Mount**: rest the disc's rim on the annular seat, rear face over the air cavity, and seal the rim to the
   housing so no epoxy can run into the cavity (*inference*).
5. **Matching layer**: mix MS-1000 per its datasheet and cast a thick layer on the front face, flush with the
   housing. After curing, sand it down evenly. Target **0.45 mm** (their optimum); the paper reports the
   amplitude is forgiving up to about 3 mm.
6. **Seal** the solder joints, cable entry and rear with Weicon Flex+Bond.
7. **Re-check impedance**: the resonance should stay at about 2.02 MHz, with the radial modes now damped
   (Fig. 5 right).

## Design numbers
- fs = c/(2h) = 4350 / (2 × 1 mm) ≈ 2.2 MHz nominal, 2.0 MHz measured (eq. 1).
- Matching target √(Za·Zw) ≈ 7 MRayl (narrowband) or (Za·Zw²)^(1/3) ≈ 4.3 MRayl (broadband). MS-1000 at
  4.3 MRayl sits at the broadband value (eq. 7).
- Optimum drive pulse width: tw = (2n+1)/(2fs), so 250 ns for n = 0 at 2 MHz (eq. 16).
- Near-field length: D²f/(4c) = (0.01)²·2e6/(4·1480) = 3.4 cm (eq. 17).

## Testing (as the paper did)
- Impedance analyser sweep before and after assembly.
- Two identical transducers face to face in tap water, on a distance (r) and angle (θ) stage. Sweep the pulse
  width (best 260 ns), sweep the amplitude (linearity), and sweep r and θ. Average 512 acquisitions.

## Hooking it to the pulser/AFE
- Set the pulser to a **single half-cycle of ~250 ns**: one pulse of width 1/(2fs).
- *Inference*: |Z| at resonance is likely in the tens of ohms. C0 is ≈ 0.6–1.2 nF (εr ≈ 900 clamped to 1750 free, A = 78.5 mm²,
  t = 1 mm), which gives 1/(ωC0) ≈ 65–125 Ω at 2 MHz. That is easy to drive from a HV pulser through short coax;
  measure it before adding a tuning inductor.
- The paper only tested up to 10 V. Expect linear behaviour at higher drive, but heat matters with the air
  backing; ramp the voltage up gradually (*inference*).
- Expect a long ring-down. Add an AFE time-gain profile (TGC), or move to a damped backing for pulse-echo work.

## Pitfalls reported
- Radial modes couple into the thickness mode on the bare disc; the housing clamp damps them.
- Matching layers thicker than ~3 mm cut the signal sharply.

## Deviations / upgrades (*inference*)
- For **pulse-echo imaging**: replace the air cavity with W-epoxy backing (60–80 wt%, see
  `scripts/tungsten_epoxy.py`). Expect a 2–3× broader bandwidth and lower sensitivity.
- For **focusing**: add a 3D-printed or cast lens (see the stevenson2025fresnel and jang2016double guides, to be
  written).
- For **other frequencies**: change the disc thickness (N_t ≈ 2000 Hz·m, so 0.4 mm → 5 MHz) and scale the
  matching layer to c/(4f).
