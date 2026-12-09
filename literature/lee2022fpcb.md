# FPCB as an Acoustic Matching Layer for 1D Linear Ultrasound Transducer Arrays (Lee, Jung, Lee, Park, Park, Paik, Lee, 2022)

Key: lee2022fpcb · Source: Sensors 22:5557, doi:10.3390/s22155557 (CC BY 4.0) · PDF: `data/articles/lee2022fpcb.pdf`

## One-line summary
A 32-element, ~1.4 MHz linear array made from a PZT-5H plate diced on UV tape and ACF-bonded to a **multilayer
flex PCB that serves at once as the interconnect, the common ground (folded over) and the λ/4 matching layer**.
The flex layer beats a conventional alumina-epoxy layer.

## Transducer type
1D linear array, 32 elements, pitch 1100 µm, 35 µm kerf (λ/2 in water at ~0.67 MHz; at 1.4 MHz the pitch is
≈ 1.04 λ, *inference*). Elevation 7 mm. Flat. fr = 1.4 MHz and fa = 1.88 MHz without a matching layer (§3.3).

## Materials
- **Piezo**: CTS 3203HD PZT-5H, 1 mm thick, 7 mm long. Diced on UV release film into 32 elements.
- **Flex PCB matching layer**: laminated stack of copper-clad laminate sheets, **6 alternating polyimide/copper
  layers, 85 vol% PI / 15 vol% Cu**. That ratio was the highest PI fraction the fab could make, and it brings Z
  closest to 7 MRayl. Measured ρ = 2630 kg/m³, c = 2250–2460 m/s, **Z = 5.7–6.4 MRayl** over 1–5 MHz. Measured
  thickness 478.4 µm (λ/4 at 1 MHz design). Standard flex-PCB process: dry-film imaging, etching, lamination.
- **Reference matching layer**: alumina (2 µm, 87 wt%) in Sanyu Rec EF-288K42 epoxy with acetone, ball-milled,
  imidazole cure, pressed in a steel mould. ρ = 3585 kg/m³, Z = 8.5–9.3 MRayl, 537 µm.
- **Bonding**: anisotropic conductive film H&S Hightech CM-1. Pre-bond 3 s at 120 °C and 2.1 MPa; final bond
  15 s at 150 °C and 3.8 MPa. A second ACF bonds the folded-over common-ground pad.
- **Connector**: male pin header on the flex, mating with a custom PCB.
- **Backing**: none mentioned, so presumably air (*inference*).

## Process (§2.4, Fig. S3)
1. Mount the PZT plate on UV tape and dice it into 32 elements.
2. Laminate ACF on the flex's element pads, pre-bond the elements (aligning them), then do the final bond.
3. Release the UV tape.
4. Put ACF on the ground pad at the far end of the flex. Fold the flex over the array so the ground pad bonds to
   the top electrodes, and the PI/Cu stack lands on the front face as the matching layer.

## Performance reported
- Transmission coefficient for an ideal λ/4 layer: FPCB 0.967–0.993 vs alumina-epoxy 0.925–0.965 (1–5 MHz).
- All 32 elements driven together, 5-cycle burst: received Vpp 0.183 V with no matching layer, 0.314 V with the
  FPCB layer, 0.249 V with alumina-epoxy. 0.39 MPa maximum without a matching layer. The FPCB gives a wider −3 dB
  bandwidth, with two peaks from the multilayer.
- The FPCB layer's thickness is more uniform than the pressed alumina-epoxy layer (Fig. 4).

## Relevance to piezOpen
- **Strong fit.** A standard flex-PCB order supplies the interconnect, the ground return and the matching layer
  in one part, removing the hardest wiring step of DIY arrays.
- *Inference*: a stock 2-layer flex (PI core 25–50 µm, Cu 18–35 µm, coverlay) is 100–200 µm thick. With
  c ≈ 2300 m/s, λ/4 = 575 µm/f[MHz], so **λ/4 lands at about 3–5 MHz for a stock flex**, right in the piezOpen
  band. A 1 MHz layer needs a thick custom multilayer.
- The ACF needs a heat-press (150 °C, 3.8 MPa, which is 38 kg on 1 cm²). DIY alternatives: a hot-bar or modified
  iron with a weight, or **thin non-conductive epoxy bonding** (contact through electrode roughness under
  pressure), or conductive epoxy (*inference*).

## Limitations / open questions
- The array was tested with all elements in parallel. Per-element crosstalk, beam steering and imaging were not
  shown.
- No backing, so the response is narrowband.
- Dicing used a dicing saw. The thickness for λ/4 vs the 478 µm measured is not fully explained by the c values
  given (Table 1 not fully extracted).
