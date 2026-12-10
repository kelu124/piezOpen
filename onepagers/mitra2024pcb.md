# mitra2024pcb — dicing-free PCB-based 2-D PVDF-TrFE matrix arrays

**Source:** Mitra, Kumar, Khandare et al. (Kothapalli lab), 2024, *IEEE Sensors J.* 24(4):4380–4386, doi:10.1109/JSEN.2023.3344824 (PMC author manuscript) · PDF `data/articles/mitra2024pcb.pdf` (not in git)
**Type:** array (2-D matrix, mainly receive) · **Band:** ~10 MHz (8×8) and ~40 MHz (4×4) · **DIY relevance:** ★★☆

## In one sentence
Element pads and vias on an ordinary multilayer PCB define a 2-D array (8×8 at ~10 MHz, 4×4 at ~40 MHz) under a single undiced PVDF-TrFE film bonded with Z-axis tape. No dicing or kerf filling is needed. This is a cheap way to get many-element receive apertures, which suits photoacoustics or a passive receive array.

## Build intel
- **Piezo:** undiced PVDF-TrFE film from PolyK Technologies. fc = 2250 / (2·t) MHz with t in µm (c = 2250 m/s): **100 µm → 11.25 MHz** for the 8×8, **28 µm → 40 MHz** for the 4×4 (§III, Table I). The paper argues PVDF-TrFE needs no dicing because its low modulus (2–4 GPa against 60–80 GPa for PZT) means less lateral and shear coupling, and because receive-only PA with diffuse light has little crosstalk (§III).
- **PCB as array substrate:** made by PC Process (Bengaluru). Each element is a **1 × 1 mm gold pad with a 0.5 mm via**. Pitch is 1.2 mm (4×4) or 1.5 mm (8×8); a 200 µm kerf is the minimum standard PCB design rules allow. 4-layer, 2.02 mm board (4×4) and 8-layer, 1.67 mm board (8×8), with a dielectric between each ground and signal layer. Traces run internally to solder pads around the edge (§III, Table I).
- **Electrodes & wiring:** (1) fill the vias with **silver epoxy E-Solder 3022 (Von Roll Isola)**; (2) cover all pads with **one piece of 3M Z-axis tape** (0.3 Ω); (3) laminate the film. The 28 µm film comes with one side Cr/Au (50/200 nm), and the uncoated side goes to the tape; the 100 µm film is uncoated and gets **200 nm sputtered Cu** on its front face. The front electrode connects to the PCB ground pads with conductive epoxy at a corner (4×4) or through the sputtered Cu (8×8). Finish with **3 µm parylene** as insulation (§III, Fig. 2b).
- **Backing:** a "hybrid backing" formed by the PCB itself (Z ≈ 6–7 MRayl, from refs) and the silver-epoxy-filled vias (Z ≈ 5.5 MRayl) (§III). There is no separate backing block.
- **Matching layer / lens:** none (§III).
- **Process tips & pitfalls:** the larger 8×8 array was much less uniform in pulse-echo amplitude than the 4×4. The authors blame **manual filling of viscous silver epoxy into the vias** and propose a less viscous via filler (§IV, §VI, Fig. 4g-h). The resulting sensitivity gaps show up as artefacts in the volume images (§V, Fig. 6).
- **Electrical:** impedance measured on a Keysight E4990A. Resonance and antiresonance features sit at about 17 MHz (8×8) and 33 MHz (4×4) (§IV, Fig. 4a-b). Pulse-echo used an Olympus 5073PR (2 µJ, 39 dB gain) or a Verasonics 10 V pulse for the 8×8 (§IV). Values for C0 and abs Z are not given in the text.

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency, pulse-echo (8×8 / 4×4) | 9.8 MHz / 43.5 MHz | Table II |
| −6 dB (FWHM) bandwidth, pulse-echo | 60 % / 53 % | Table II |
| PA receive fc / bandwidth | 11.9 MHz, 87 % / 25 MHz, 188 % | Table II |
| PA resolution, 8×8 (axial / lateral) | 0.20–0.24 mm / 0.53–0.82 mm | §V, Fig. 6g-h |
| insertion loss / sensitivity | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PVDF-TrFE film 100 µm and 28 µm | PolyK Technologies | undiced active layer | c 2250 m/s, modulus 2–4 GPa | §III, Table I |
| conductive | silver epoxy E-Solder 3022 | Von Roll Isola | via fill, part of backing | Z ≈ 5.5 MRayl | §III |
| conductive | Z-axis conductive tape | 3M | bonds film to pads, anisotropic contact | 0.3 Ω | §III |
| backing | multilayer FR-type PCB | PC Process, Bengaluru | substrate and hybrid backing | Z ≈ 6–7 MRayl (literature) | §III |
| conductive | sputtered Cu 200 nm; Cr/Au 50/200 nm | in-lab / pre-coated film | front electrode | — | §III, Table I |
| other | parylene 3 µm | not reported | front insulation | — | §III, Table I |
| conductive | conductive epoxy (front ground) | not reported | front electrode to PCB ground | — | §III |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The 8×8 version at about 10 MHz sits at the top of our band. PVDF elements of 1 mm² are tiny capacitors (a few pF) with very high impedance and poor transmit efficiency. They are good receivers into a high-impedance preamp, but the AD8334 LNA input (~few kΩ ‖ pF, set by its feedback) is loaded by cable capacitance, so a short trace or a local buffer is needed. Transmitting from PVDF with ±90 V gives weak pressure; pair it with a separate PZT transmitter. The useful lesson for us is the method itself: a PCB pad array plus Z-axis tape is a dicing-free interconnect that could also be tried under thin PZT (not tested in this paper). AD9633 at 80 MSPS is fine for ~10 MHz.

## Gaps / not reported
C0 and impedance values; transmit pressure; crosstalk measurement; durability of the Z-tape bond in water; cost figures; cure schedules.
