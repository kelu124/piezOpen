# Build guide — ~3 MHz Ø25 mm disc in a 3D-printed water-filled case with core-shell ball lens (after Leão-Neto et al. 2021)

> A summary of [leaoneto2021superresolution](../literature/leaoneto2021superresolution.md). The preprint's
> material table has inconsistencies (listed in the note), so treat its numbers as indicative. Steps marked
> *inference* fill gaps.

## What you get
| Parameter | Value | Source |
|---|---|---|
| Frequency | ~3 MHz, −6 dB Δf = 1.8 MHz | §II-B, §III |
| Focus | 0.65 λ wide, 6.3 λ deep, 16 λ beyond the lens | Fig. 6 |
| Element | PZT-5A, Ø 25 mm, (nominally) 1 mm | Table I |
| Body | ABS FDM tube, h = 50 mm, 75° conical tip, water-filled | §II-B |

## Bill of materials
| Item | Spec | Source | Off-the-shelf alternative |
|---|---|---|---|
| Piezo disc | PZT-5A Ø 25 mm | Table I | Steminc / APC Ø25 disc; for a true 3 MHz pick t ≈ 0.67 mm (N_t ≈ 2000 Hz·m) (*inference*) |
| Backing | Araldite AW106/HV853 + W powder, "75 % epoxy", 10 mm | §II-B | `scripts/tungsten_epoxy.py` for the masses |
| Matching layer | Araldite GY279/HY956 epoxy, 0.125 mm | Table I | any low-viscosity casting epoxy; recompute λ/4 |
| Case | ABS FDM, 2 mm wall | §II-B | PETG/PLA |
| Lens | carbon-steel ball/core a = 3 mm in rexolite shell b = 6.4 mm | §II-B | steel bearing ball in a machined or cast rexolite or epoxy shell (*inference*) |
| Glue | Araldite | §II-B | — |
| Coupling fluid | distilled water | §II-B | degassed water |

## Steps
1. Simulate or choose the geometry. The paper found the case height (10–50 mm) and tip angle (65–75°) change the
   depth of field by < 10 % and the beam waist hardly at all, so the geometry can be chosen for easy handling.
2. **Print the ABS case**: hollow cylinder, 2 mm wall, cone-trunk tip, open bottom.
3. **Prepare the active element** (*inference* for the order):
   - Solder the leads.
   - Cast the W-epoxy backing (10 mm) on the rear face.
   - Cast and lap the epoxy matching layer on the front face, to λ/4 at your measured fr.
4. **Glue the element** across the open bottom of the case, matching layer facing into the case, sealing it
   watertight.
5. **Assemble the lens**: steel core inside the rexolite shell, glued with Araldite at the conical tip. The lens
   centre sits 75 mm from the actuator. Alignment of lens to case axis is critical: misalignment caused the
   −10 dB asymmetric sidelobe.
6. **Fill the case with distilled water** (degas it, *inference*) and seal.

## Testing (as the paper did)
- Drive with a pulser-receiver: 100 V, 100 Hz PRF, 50 Ω damping.
- Measure the field with a needle hydrophone on a 3-axis stage. Gate out the case-borne spurious pulse (1.5 µs
  gate).
- Image a thin wire target (B-scan: 60 A-lines at 0.05 mm steps; 20 MS/s digitisation).

## Hooking it to the pulser/AFE
- The 100 V drive matches an STHV748-class pulser (*inference*).
- The 20 MS/s used here is low for 3 MHz. The AD9633 at 64 MS/s is comfortably above Nyquist (*inference*).
- The case-borne pulse arrives 3.6 µs before the main echo, so a receive gate or TGC start delay can hide it
  (*inference*).

## Pitfalls reported
- A guided wave through the ABS wall produces a −8 dB spurious pulse.
- Lens and case misalignment produces an asymmetric −10 dB sidelobe.

## Deviations / upgrades (*inference*)
- Decouple the element from the case wall with a soft gasket, or use a thicker, lossy case (filled PLA or
  W-loaded resin) to kill the wall path.
- For a conventional focused transducer at depth, skip the ball lens and use an element lens instead (concave
  epoxy or acrylic, F = R/(1 − c_w/c_L); see `.claude/skills/transducer-design`).
