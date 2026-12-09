# Development and characterization of a superresolution ultrasonic transducer (Leão-Neto, Uliana, Pavan, Silva, Lopes, 2021)

Key: leaoneto2021superresolution · Source: engrXiv preprint, doi:10.31224/osf.io/vt8cp (CC BY-NC) ·
PDF: `data/articles/leaoneto2021superresolution.pdf`

## One-line summary
A home-made, roughly 3 MHz, Ø 25 mm PZT-5A transducer with tungsten-epoxy backing and an epoxy λ/4 matching layer
is glued to the bottom of a water-filled, 3D-printed ABS tube. A steel-core/rexolite-shell ball lens at the tube's
conical tip focuses the beam to 0.65 λ.

## Transducer type
Single element, focused by a separate **core-shell ball lens** (not a lens on the element). Focus sits 16 λ
(≈ 8 mm) beyond the lens. −6 dB bandwidth Δf = 1.8 MHz around ~3 MHz (≈ 60 % FBW, *inference*).

## Materials (§II-B, Table I)
- **Piezo**: PZT-5A disc, Ø 25 mm, 1 mm thick. Table: ρ = 7750 kg/m³, c = 4350 m/s, Z = 33.7 MRayl. Described as a
  "homemade narrow band piezoelectric actuator".
- **Backing**: 75 % epoxy (Huntsman Araldite AW106/HV853) + tungsten powder (whether the 75 % is by weight or
  volume is not reported), 10 mm thick.
- **Matching layer**: Huntsman GY279/HY956 epoxy, 0.125 mm, labelled "λ/4".
- **Case**: FDM-printed ABS hollow cylinder, 2 mm wall, h = 50 mm, cone-trunk tip at 75°, filled with distilled
  water. The disc is glued across the open bottom.
- **Lens**: carbon-steel core (a = 3 mm) inside a rexolite shell (b = 6.4 mm), glued with Araldite at the tip,
  75 mm from the actuator.

## Process
FEM (COMSOL) parametric study of the case height and tip angle, then: print the ABS case, glue in the disc (with
its backing and matching layer), glue the lens at the tip, fill with water. Assembly details beyond this are not
reported.

## Performance reported
- Driven by an Olympus 5900PR at 100 V, 100 Hz PRF, 50 Ω damping.
- Measured PSF: lateral 0.65 λ, depth of field 6.3 λ, sidelobe −10 dB (asymmetric, attributed to lens
  misalignment).
- A spurious pulse travels through the ABS wall (2040 m/s) at −8 dB relative to the main pulse, arriving 3.6 µs
  earlier. It was gated out for the PSF measurement.
- C- and B-scans resolve a 0.3 λ copper-wire Y junction.

## Relevance to piezOpen
- Useful as a **recipe source** for the W-epoxy backing (Araldite AW106/HV853) and for an FDM-printed housing at
  3 MHz.
- The ball-lens superfocusing trick gives a very short working distance (shallow imaging only). It is a niche
  approach, not the main route to a focused transducer.
- The ABS-wall spurious path is a **general warning for 3D-printed housings**: decouple the element from the
  housing wall (soft gasket, RTV) so the wall doesn't carry a guided wave (*inference*).

## Limitations / inconsistencies (check before reusing numbers)
- Table I is internally inconsistent: backing ρ·c = 1210 × 2600 = 3.1 MRayl, not the listed 31.5. Matching layer
  ρ·c = 1100 × 2550 = 2.8 MRayl, not the listed 9. Units are given as "MPa".
- A 1 mm PZT-5A disc with c = 4350 m/s resonates at c/(2t) ≈ 2.2 MHz, not the 3 MHz claimed. Either the disc is
  thinner or the 3 MHz is a lens or system figure.
- λ/4 in GY279 at 3 MHz = 2550/(4·3e6) = 0.21 mm, against 0.125 mm used.
- Tungsten fraction basis, particle size and cure schedule are not reported.
