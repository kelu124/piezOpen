# eames2008sonicwindow — 60×60 PZT-on-PCB 2-D array at 5 MHz ("Sonic Window")

**Source:** Eames & Hossack, 2008, *Ultrasonics* 48(5):376–383, doi:10.1016/j.ultras.2008.01.011 (NIH author manuscript) · PDF `data/articles/eames2008sonicwindow.pdf` (not in git)
**Type:** array (fully sampled 2-D) · **Band:** 5 MHz · **DIY relevance:** ★★☆

## In one sentence
A 3600-element, 300 µm pitch PZT-5H 2-D array bonded straight onto a two-layer FR-4 PCB with silver-filled vias, with a manufacturing cost target under US$200. Four stack variants (plain, soft "pedestal" layer, matching layer, both) are compared. The FR-4 backing rings and causes crosstalk, a cautionary result for any PZT-on-PCB build.

## Build intel
- **Piezo:** PZT-5H, CTS 3203HD, **322 µm thick → 5 MHz**. The previous version used 530 µm for 3.3 MHz (Methods, Design). Elements are 250 × 322 µm at 300 µm pitch and **sub-diced to half depth** to reach W/H = 0.34, which separates the width modes from the thickness mode (Design).
- **PCB substrate:** custom 2-layer board from Coastal Circuits with 60×60 **150 µm silver-filled through-holes** and gold-plated Cu pads at 300 µm pitch, so no fan-out traces are needed (Fabrication). FR-4 properties: ρ = 1960 kg/m³ and cL = 3230 m/s (measured), cS = 1610 m/s (estimated) (Table 1). That gives Z ≈ 6.3 MRayl (*inference*).
- **Bonding:** **Cho-Bond 584 silver epoxy (Chomerics)** is spread thin with a straight razor, the PZT is pressed on, clamped at **~210 kPa** and cured **3 h at 50 °C** (Fabrication). The silver epoxy forms a meniscus at the edges that can short edge elements, so a **perimeter of inactive elements** surrounds the active 60×60. These dummy elements also protect the live ones and make their boundary conditions match the interior (Fabrication).
- **Dicing:** sub-dice with a 24 µm blade (Asahi H155RM2570, 698 µm exposure), then full dice with a 40 µm blade (Disco NBC-ZH2040-27HDGH, 1.2 mm exposure) cutting **100–150 µm into the PCB**. Cutting the sub-dices to full depth weakened the PCB bond and cost elements. The wider blade was needed because narrow kerfs let the silver epoxy smear across and short neighbours (Fabrication, Fig. 3). Disco DAD-2H/6T saw.
- **Kerf fill:** low-viscosity Hysol RE2039/HD3561 potting epoxy, wicked in by capillarity, cured **3 h at 60 °C** (Fabrication).
- **Front electrode:** 16 µm gold-plated polyester film bonded with Cho-Bond (Fabrication).
- **Pedestal / matching layer:** both are cast in place to height with plastic shim stock; the pedestal is **200 µm**, limited by blade exposure. Fig. 2 marks the layers of variable thickness as "conductive silver-epoxy layers", so both appear to be Cho-Bond (*inference*). The matching-layer thickness is not reported (Fabrication, Fig. 2).
- **Encapsulation:** 0.5 mm Sylgard 184 PDMS. It causes a small multipath echo at 2.5–3.5 µs whose delay varies with coating thickness (Fabrication; Pitch-catch).
- **Electrical / drive:** a 5-level pulse (±100 V, ±50 V, 0 V) centred at 5 MHz, PRF 200 Hz, chosen to suppress the 3rd harmonic compared with unipolar or bipolar drive (Measurements, Fig. 6). For testing, 3575 of the 3600 back terminals were shorted to produce a plane-wave transmit with single-element receive (Measurements). Per-element abs Z is in Fig. 7 (graph only).
- **Process tips & pitfalls:** the glass weave in FR-4 makes thickness and modulus vary across the board, so ring-down tails differ between elements. The backing is not absorptive, which gives long ringing and narrow bandwidth (Pitch-catch, Fig. 8). The measured single-element angular response is much narrower than theory, *almost certainly* from acoustic crosstalk through the PCB (Beamprofile, Fig. 10). The authors' planned fix is a lossier in-house PCB material (low-Tg epoxy blends, ref. 20) (Conclusions).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency (plain / pedestal / matching / combined) | 5.32 / 4.48 / 4.97 / 2.95 MHz | Table 2 |
| −6 dB FBW (same order) | 14.1 / 26.0 / 21.7 / 12.8 % | Table 2 |
| sensitivity vs plain | pedestal +1.7 dB; matching −0.5 dB; combined +2.2 dB | Abstract, Pitch-catch, Conclusions |
| element yield (plain / pedestal / matching / combined) | 97 % (98 % excl. edge) / 90.1 / 88.4 / 99.2 % | Impedance |
| main-pulse envelope amplitude | combined 3.6 MPa, pedestal 3.4, matching 2.5 | Pitch-catch |
| array cost target | < US$200 manufacturing | Introduction |

*Note:* the paper names the pedestal array "most promising", yet in pitch-catch the combined array was the most sensitive. Its fc collapses to 2.95 MHz and its FBW drops to 12.8 %, which is why it is discarded.

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H | CTS Ceramics 3203HD | 322 µm plate, 5 MHz | — | Fabrication |
| conductive | silver epoxy | Chomerics Cho-Bond 584 | PZT-to-PCB bond, pedestal/matching (*inference*) | cure 3 h at 50 °C, 210 kPa | Fabrication, Fig. 2 |
| backing | FR-4 two-layer PCB with silver-filled vias | Coastal Circuits | substrate and backing | ρ 1960 kg/m³, cL 3230 m/s, cS 1610 m/s | Table 1 |
| epoxy-adhesive | low-viscosity potting epoxy | Hysol RE2039/HD3561 (Dexter) | kerf fill | cure 3 h at 60 °C | Fabrication |
| conductive | gold-plated polyester film 16 µm | not reported | front common electrode | — | Fabrication |
| silicone-encapsulant | PDMS | Dow Corning Sylgard 184 | 0.5 mm encapsulation | — | Fabrication |
| other | plastic shim stock | not reported | sets pedestal/matching height | 200 µm | Fabrication |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — A ±100/±50 V 5-level waveform is close to what the STHV748 (multi-level, ±90 V) can generate. The 225–250 µm elements have tiny capacitance (a few pF) and kΩ impedance, so each needs a short trace or a local preamp before an AD8334, and 3600 channels are far beyond our 4 + mux. The lesson for us is negative: FR-4 alone is a poor backing (narrow band, crosstalk). If we bond PZT to a PCB, put a lossy pedestal (soft or W-loaded epoxy) between them.

## Gaps / not reported
Matching-layer material and thickness; per-element C0 and abs Z values (graph only); pedestal acoustic properties; crosstalk in dB; insertion loss.
