# Design and characterization of immersion ultrasonic transducers for pulsed regime applications (Suñol, Ochoa, Suñé, García, 2018)

Key: sunol2018immersion · Source: Instrumentation Science & Technology, doi:10.1080/10739149.2018.1518876 (UPC
post-print, CC BY-NC-ND) · PDF: `data/articles/sunol2018immersion.pdf`

## One-line summary
A general-purpose, low-cost **2 MHz flat immersion transducer** made from an off-the-shelf APC 850 disc, an **air
backing** in a paraboloid cavity inside a PVC/PP body, and a hardware-store **Weicon MS-1000 epoxy** matching
layer. Tested as a face-to-face pair in water.

## Transducer type
Single element, flat (collimated beam, < 5° aperture). fs = 2.02 MHz once assembled. Bandwidth not reported.

## Materials
- **Piezo**: APC 850 soft PZT disc, Ø 10 mm × 1 mm, **wrap-around silver electrodes**, so both wires solder on the
  rear face and the front stays flat. ρ = 7600 kg/m³, d33 = 400 pC/N, Tc = 360 °C, Qm = 80, c = 4350 m/s
  (Active element section).
- **Matching layer**: Weicon MS-1000 two-part epoxy, Z = 4.3 MRayl (computed from its elastic constants with
  eq. 9). Optimum thickness found: 0.45 mm.
- **Backing**: air, in a paraboloid cavity y = −x²/8 + 2 (units not stated, presumably mm) with its focus at the
  disc centre. The disc sits on an annular support.
- **Housing**: PVC or polypropylene, axisymmetric. Wires and solder joints sealed with Weicon Flex+Bond hybrid
  polymer.

## Process
The paper gives the design rather than a step-by-step: machine the housing with its paraboloid cavity and annular
seat, solder both leads to the rear of the wrap-around disc, seat the disc on the annulus, cast the epoxy matching
layer on the front and thin it down, then seal with Flex+Bond.

## Performance reported
- |Z| minimum at 2 MHz with Δφ ≈ 170° for the bare disc. Resonance unchanged after assembly (2.02 MHz); the radial
  modes are damped by the housing (Fig. 5).
- Best drive: a single rectangular pulse with tw = 1/(2fs) ≈ 250 ns (measured optimum 260 ns). Further maxima
  follow tw = (2n+1)/(2fs) (eq. 16).
- Linear response up to the 10 V drive tested. Near-field length 3.4 cm, matching D²f/(4c). Collimated beam:
  amplitude drops sharply beyond 5° misalignment.
- **Matching-layer thickness**: the authors started at about 3.5 mm and thinned it to 0.45 mm. Received
  amplitude falls smoothly as the layer thickens, with a sharp drop above 3 mm. The periodic behaviour predicted
  by eq. 4 (period ≈ 0.9 mm) was **not** observed, so their conclusion is that "thickness is not critical below
  3 mm".
- Received signal waveform fits a double underdamped-oscillator model (eq. 10–14, App. A).

## Cost / tools
Cost not reported; all parts are off the shelf. Instruments: Agilent 4294A impedance analyser, a pulser fed from
a battery, and an oscilloscope with 512× averaging.

## Relevance to piezOpen
- **The simplest possible first build.** Every part is catalogue (APC disc, Weicon epoxy, PVC rod) and no powders
  are involved. Good for testing the pulser/AFE chain at 2 MHz.
- An air-backed element rings long (Qm = 80, no damping), which suits through-transmission and flow sensing but
  not imaging. For pulse-echo imaging, switch to a lossy W-epoxy backing (see `guides/roberts2023openust.md`,
  `scripts/tungsten_epoxy.py`).
- The tw = 1/(2fs) rule maps directly onto the pulser pulse-width setting (`pwidth` on the quateware CLI)
  (*inference*).

## Limitations / open questions
- No bandwidth, insertion loss or pulse-echo data, and only tested up to 10 V.
- The "thickness not critical" finding contradicts λ/4 theory. A likely explanation is a lossy layer, or that the
  long ring-down of an air-backed element hides the interference (*inference*). Don't generalise it to damped,
  broadband designs.
- The 0.45 mm optimum at 2 MHz implies c ≈ 4·0.45 mm·2 MHz = 3600 m/s for MS-1000, consistent with the 0.9 mm
  period the authors quote (*inference*). That is high for an epoxy, which suggests a mineral- or metal-filled
  product. Measure it before reusing the number.
