# kim2018ring — Miniature 32-element 183 kHz CMUT ring array for neuromodulation of freely-moving mice

**Source:** H. Kim, S. Kim, N. S. Sim, C. Pasquinelli, A. Thielscher, J. H. Lee, H. J. Lee, 2018, *Brain Stimulation* 12(2):251–255, doi:10.1016/j.brs.2018.11.007 · PDF `data/articles/kim2018ring.pdf` (author postprint, not in git)
**Type:** array (system) · **Band:** 183 kHz — **below our 1–10 MHz band** · **DIY relevance:** ★☆☆

## In one sentence
A 32-element ring array (OD 8.1 mm, ID 5.2 mm, natural focus 2.3 mm, 0.035 g) wire-bonded onto a small
PCB and glued to a mouse head for transcranial stimulation; note it is a **CMUT** (silicon, wafer-bonded),
not a piezo device, and works at ≈183 kHz, so only the ring geometry, packaging and test methods
transfer to our builds.

## Build intel
- **Active element:** CMUT, not piezoelectric; 32 elements, each 12 circular silicon plates ("cells") in parallel, made by local oxidation + direct wafer bonding (ref. [25]); details only in Supplementary Methods, which are not in this PDF (§2 p.3, Fig. 1A).
- **Ring geometry:** OD 8.1 mm, ID 5.2 mm → on-axis natural focus at ≈2.3 mm with all elements in phase; reasons given: natural focus at the centre, larger aperture with less local skull heating, free central hole for other devices (§2 p.3, Fig. S2).
- **Electrodes & wiring:** signal and ground pad per element on the die; die wire-bonded to a custom PCB, wire bonds covered with epoxy; board-mounted connector (Fig. 1A–C). Mass 0.035 g die, 0.73 g packaged (§2).
- **Electrical:** CMUT needs DC bias 100 V plus AC drive; 39.6 V AC for the beam scan, 80 V p-p at 183 kHz in vivo, up to 90 V p-p for the max intensity (§3 p.4–5, Fig. 1D). All elements driven together (no beamforming used) (§4).
- **Freely-moving packaging:** head fixture + collimator + electric rotary joint for the cable; coupling gel re-applied after 7 days; device removable and reusable (§3 p.6, Fig. S8).
- **MR compatibility trick:** bare die did not disturb 3 T MRI; the PCB **connector** distorted B0 — removing it and soldering copper wires directly fixed it; RF noise came from the amplifier/DC supply outside the cabin (§3 p.4–5, Fig. 1G–I).
- **Test methods worth copying:** volumetric hydrophone scan 5 × 10 mm at 0.25 mm step (§3, Fig. S3); heating check with agarose phantom + thermocouple: ≈0.1 °C after ≈240 s continuous (§3 p.4, Fig. S6); COMSOL beam simulation matched measurement (Fig. 1E–F).
- **Inconsistencies in the paper:** drive frequency 183 kHz in text vs f0 = 168 kHz in Fig. 2A (756 cycles over 4.5 ms = 168 kHz); PII 0.28 mJ/cm² and ISPTA 55.4 mW/cm² in text vs 0.238 mJ/cm² and 47.4 mW/cm² in Fig. 2A; 52 kPa quoted at 90 V p-p (text) and at 80 V (Fig. 2A).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency (immersion) | 183 kHz (FFT of transient) | §3 p.4, Fig. S4–S5 |
| resonance in air | ≈780 kHz (impedance) | §3 p.4 |
| −3 dB bandwidth | 179 kHz (≈98 % fractional) | §3 p.4 |
| focal length | 2.3 mm | §2, Fig. 1F |
| focal spot FWHM area | 10.13 mm² horizontal, 6.12 mm² vertical | §3 p.4 |
| lateral resolution | 2.75 mm | Abstract |
| focal intensity | 50 mW/cm² (27 kPa) at 100 V DC + 39.6 V AC; 174 mW/cm² (≈52 kPa) max | §3 p.4, Fig. 1D |
| −6 dB bandwidth | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| other | silicon CMUT die | in-house (wafer bonding) | active ring array | 32 el. × 12 cells, 0.035 g | §2, Fig. 1B |
| cable-connector | custom PCB + wire bonds + connector | not reported | interconnect and mount | 0.73 g packaged; connector not MR-safe | §2, Fig. 1C |
| epoxy-adhesive | epoxy | not reported | covers wire bonds | not reported | Fig. 1C |
| other | ultrasound coupling gel | not reported | skull coupling | re-applied at day 7 | §3 p.6 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Out of band on both counts: 183 kHz is far below 1–10 MHz, and a CMUT needs a ~100 V DC
bias plus long AC tone bursts (756 cycles), which the STHV748 (short HV pulses, no DC bias tee) and our
AFE are not set up for. What transfers to a piezo build: the annular ring aperture for a passive
on-axis focus without a lens or delays (a PZT ring/annulus would work the same way at MHz), epoxy over
wire bonds, avoiding magnetic connectors if MRI is a target, and the agarose + thermocouple heating test.

## Gaps / not reported
Supplementary fabrication details (cell radius, gap, plate thickness), C0 and impedance spectra, element
uniformity, receive performance, the exact amplifier used.
