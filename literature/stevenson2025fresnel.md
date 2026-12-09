# A miniature FUS transducer based on an acoustic Fresnel lens for integration with a surgical robot (Stevenson, Lucas, 2025)

Key: stevenson2025fresnel · Source: Ultrasonics 149:107587, doi:10.1016/j.ultras.2025.107587 (CC BY) ·
PDF: `data/articles/stevenson2025fresnel.pdf` · Companion PhD thesis: `stevenson2024miniaturised` (U. Glasgow,
2024, 207 pp; more fabrication detail, not yet read)

## One-line summary
A 1.5 MHz, f/1 focused transducer made from one flat Ø 25 mm piezo disc glued behind a **Fresnel lens printed on a
consumer mSLA resin printer** (Elegoo Mars 2 Pro, Liqcreate StrongX resin), with a microballoon-epoxy "air"
backing. Four piezoceramics are compared, three units each. The application is tissue ablation (therapy), but the
lens-printing method is general.

## Transducer type
Single element, focused by a stepped (Fresnel) lens. f/1 with a 25 mm lens and 20 phase steps. Narrowband
(continuous-wave operation at 1.5 MHz). Focal zone FWHM: 1.6 mm (short axis) × ~10.7 mm (long axis) (Table 4).

## Materials
- **Lens and housing**: Liqcreate StrongX photopolymer, printed by mSLA. The housing is two half-cylinders with
  guide pins, joined with epoxy.
- **Measured resin properties** (Table 1), with polystyrene as reference:

  | Material | c (m/s) | ρ (kg/m³) | Z (MRayl) | α (dB/MHz/cm) |
  |---|---|---|---|---|
  | Clear polystyrene (lit.) | 2400 | 1050 | 2.52 | 0.2 |
  | Elegoo ABS-like | 2336 | 1194 | 2.79 | 12.0 |
  | 3Dream Lodour | 2251 | 1180 | 2.65 | 8.8 |
  | **Liqcreate StrongX** | **2483** | **1201** | **2.98** | **3.4** |

  (Row/column order reconstructed from the extracted text; the values agree with ρ·c = Z.)
- **Piezo**: CTS Ferroperm discs, Ø 25 mm: PZ29 (soft), PZ54 (HIFU), PZ37 (porous, low Z), PZ12 (lead-free).
  As-received resonance < 1 MHz, so the discs were **lapped** to 1.5 MHz while tracking resonance with an
  impedance analyser.
- **Electrodes**: spin-coated 3-part silver ink (Creative Materials 118-09), 5 µm, cured 5 h at 75 °C. Wires
  attached with MG Chemicals 8330S silver epoxy.
- **Disc-to-lens bond**: cyanoacrylate (thin, stiff bondline).
- **Backing**: epoxy + **50 vol% 3M K-series glass microballoons**, used as an approximation of an air backing.
  Housing sealed with Ablestik epoxy.
- **Electrical matching**: a transformer to 50 Ω at 1.5 MHz, turns ratio N1/N2 = √(Z1/Z2). The wire length is
  tuned to trim the resonance.

## Process
1. Design the lens from eq. 1–2.
2. Print the lens/substrate and the housing halves in StrongX.
3. Lap the disc to the target fr.
4. Apply the silver-ink electrodes and attach the wires with silver epoxy.
5. Glue the disc to the back of the lens with CA.
6. Assemble the housing, fill the back with microballoon-epoxy and seal.
7. Measure impedance at every step (Fig. 5), then transformer-match.

## Performance reported
- Series-resonance |Z| of 2–12 Ω before matching (large Ø 25 mm discs).
- Focal zone 1.6 mm wide, matching FEA to within 6–8 %, with no visible side lobes in XY.
- Acoustic power (radiation force balance): PZ37 and PZ12 reach > 3 W (3.8 W and 3.4 W max). Soft PZ29 and PZ54
  overheat; the PZ29 device's StrongX lens (Tg = 130 °C) **melted** under prolonged drive. Lens attenuation
  limits ISPTA to < 200 W/cm², against 7.5 kW/cm² for a conventional bowl.

## Relevance to piezOpen
- **A printed Fresnel or plain lens on a resin printer is the most accessible route to a focused transducer from
  a flat off-the-shelf disc.** Table 1 gives the resin properties needed to design one.
- For imaging (low duty cycle), the lens heating and attenuation problems matter much less. A StrongX lens at
  3–5 MHz loses 3.4 dB/MHz/cm, so a 2 mm substrate costs about 2–3.4 dB at 3–5 MHz. That is acceptable but not
  negligible (*inference*).
- Lapping the discs is avoidable: buy discs at the right thickness, as N_t·t sets fr.
- Large discs are low impedance (a few Ω), so they need a matching transformer or LC network to suit a 50 Ω
  pulser. Small imaging elements are the opposite case.

## Limitations / open questions
- Narrowband therapy design, air-backed, no pulse-echo data.
- The Fresnel lens is designed for a single frequency. Its focus moves with frequency (thesis: a 64 % focus shift
  for a 1 MHz change), which smears the focus for broadband pulses (*inference*).
- The exact form of eq. 2 (step height) is garbled in the text extraction. See the guide for the standard form.
