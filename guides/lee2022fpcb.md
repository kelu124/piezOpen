# Build guide — linear array on a flex PCB that is also the matching layer (after Lee et al. 2022)

> A summary of [lee2022fpcb](../literature/lee2022fpcb.md). Paper values unless marked *inference*. The DIY
> substitutions for ACF bonding and the dicing saw are *inference*.

## What you get (paper's device)
| Parameter | Value | Source |
|---|---|---|
| Elements | 32, pitch 1100 µm, kerf 35 µm, elevation 7 mm | §2.4 |
| Piezo | PZT-5H (CTS 3203HD), 1 mm | §2.4 |
| fr / fa | 1.4 / 1.88 MHz (unmatched) | §3.3 |
| Matching | flex PCB, 85 % PI / 15 % Cu, Z ≈ 6 MRayl, 478 µm | §3.1 |
| Interconnect | flex pads + folded ground + pin header | §2.4 |

## Bill of materials
| Item | Spec | Source | Off-the-shelf alternative |
|---|---|---|---|
| PZT plate | CTS 3203HD PZT-5H, 1 × 7 × ~36 mm | §2.4 | Steminc / APC plates; thickness = N_t / f |
| Flex PCB | 6-layer PI/Cu stack, 85/15 vol%, λ/4 thick, element pads at pitch, ground pad, header footprint | §2.1 | **standard 2-layer flex from JLCPCB/PCBWay** for 3–5 MHz (see design numbers) |
| ACF | H&S Hightech CM-1 | §2.4 | thin epoxy bond under pressure; conductive epoxy (MG 8331) |
| UV dicing tape | — | §2.4 | blue tape / wax on a glass slide |
| Pin header | male, on flex | §2.4 | FFC/ZIF connector on the flex tail |

## Tools
Dicing saw (paper); DIY: diamond wire saw or precision diamond blade. Alternative: buy pre-cut bars as open-UST
did (*inference*). Heat-press for ACF; DIY: hot plate + weight jig.

## Steps
1. **Design the flex** (*inference* for the layout details):
   - One pad per element at the array pitch, traces to a connector tail, and a common-ground pad at the far end
     of a fold-over flap.
   - Exposed copper (no coverlay) on the pads and on the ground pad.
   - The total stack thickness over the active area sets the λ/4 frequency.
2. **Dice the PZT** on UV tape: 32 elements, 1100 µm pitch, 35 µm kerf (paper). Alternatively, place pre-cut
   bars in a printed alignment jig.
3. **Bond the elements to the pads**:
   - Paper: ACF, pre-bond 3 s at 120 °C and 2.1 MPa, final 15 s at 150 °C and 3.8 MPa.
   - DIY: low-viscosity epoxy, squeezed to a sub-µm bondline under several MPa while curing, or conductive epoxy
     dots (*inference*).
   - Keep below about half of Tc: CTS 3203HD has Tc ≈ 225 °C, so 150 °C is fine (*inference*).
4. **Release** the UV tape.
5. **Fold and bond the ground**: bond (ACF or epoxy) the far-end ground pad over all the top electrodes. The fold
   puts the flex stack on the front face as the matching layer.
6. Plug the header into the driver board. Optionally cast a backing on the rear (*inference*; the paper has
   none).

## Design numbers
- Flex stack: ρ = 2630 kg/m³, c ≈ 2250–2460 m/s, Z ≈ 5.7–6.4 MRayl (paper), close to √(Z_PZT·Z_w) = 7.04 MRayl.
- λ/4 thickness ≈ c/(4f) ≈ 575 µm / f[MHz] (*inference*, using c = 2300 m/s):

| f | λ/4 | stock flex fits? (*inference*) |
|---|---|---|
| 1 MHz | 575 µm | no, custom multilayer (paper) |
| 2 MHz | 290 µm | 4-layer flex |
| 3 MHz | 190 µm | thick 2-layer flex (50 µm PI + 2 × 35 µm Cu + coverlay + adhesive) |
| 5 MHz | 115 µm | thin 2-layer flex |

  A stock flex has a different PI/Cu/adhesive ratio from the paper's 85/15, so measure c and Z of a sample
  (Lee eq. 3–4: time-of-flight through the sample in a tank).
- Pitch: λ/2 in water for steering = 740 µm / f[MHz]. At 3 MHz that is 250 µm, which requires dicing.

## Testing (as the paper did)
- Impedance analyser through the header PCB: fr and fa.
- Needle hydrophone in an oil bath with a 5-cycle burst at fr, plus a 1-cycle, 100 ns pulse for bandwidth.
- Thickness uniformity of the matching layer at 12 points with a height gauge.

## Hooking it to the pulser/AFE
- Element C0 for 1.1 × 7 mm × 1 mm PZT-5H (εr^T ≈ 3400) ≈ 230 pF free, so about 500 Ω at 1.4 MHz (*inference*).
  A few cm of flex adds a few pF, which is fine; long coax runs need tuning.
- 32 channels need a mux or 32 TX/RX channels. The quad_fpga stack has 4 AFE channels, so use groups of 4 or a
  HV mux (*inference*).

## Pitfalls reported
- The multilayer PI/Cu stack creates two resonant peaks. That is wider bandwidth, but a less clean single-peak
  response.
- The maximum PI fraction is limited by the fab process (85 %).

## Deviations / upgrades (*inference*)
- Add a W-epoxy backing for imaging bandwidth.
- At 3–5 MHz the PZT bars become thin (0.4–0.7 mm), so a ≤ λ/2 pitch needs a saw. Use a **pseudo-array**
  instead (monolithic plate, element electrodes defined only by the flex pads, as in joyce2014crossed) at the
  cost of more crosstalk.
