# kratkiewicz2019photoacoustic — 50 commercial 5 MHz single elements in a 3D-printed hemisphere for photoacoustic CT

**Source:** Kratkiewicz, Manwar, Zafar, Ranjbaran, Mozaffarzadeh, de Jong, Ji, Avanaki, 2019, *Applied Sciences* 9:4505, doi:10.3390/app9214505 · PDF `data/articles/kratkiewicz2019photoacoustic.pdf` (not in git)
**Type:** system (sparse array of commercial single elements, receive-only) · **Band:** 5 MHz · **DIY relevance:** ★☆☆

## In one sentence
A receive-only tomography rig: 50 off-the-shelf 5 MHz, 12.7 mm flat transducers plus 24 dB low-noise amplifiers seated in a PLA 3D-printed hemispherical cap — no transducer fabrication intel, but useful for the cheap mechanical layout, the near-field compensation trick and the per-channel delay calibration.

## Build intel
- **Piezo:** none built — commercial Technisonic Research ISL-0504-GP, 5 MHz, 12.7 mm active aperture, 63 % −6 dB fractional bandwidth (§2.2, §2.1, Table 2). Simulations used 3.5 MHz for compute reasons (§2.1).
- **Housing & sealing:** PLA hemispherical cap, 12 cm diameter (6 cm radius), designed in Fusion 360, 90 holes: 50 × 16 mm transducer bores + 40 fibre holes; held on optical rods (§2.2, Table 2). Inner surface lined with 40 µm saran wrap (measured by OCT), filled with 8 % gelatin cured at RT; transducer faces coupled with ultrasound gel against the wrap (§2.2).
- **Array specifics:** 50 = maximum that fits given 12.7 mm apertures on the 6 cm-radius shell; CNR rises with element count (14/26/38/50 simulated, roughly square-root fit) (§2.1, Fig. 1e). Simulations suggest more, smaller (10 mm) elements improve CNR further (§4, Fig. 4).
- **Electrical:** each element into a Mini-Circuits ZFL-500LN, 24 dB LNA, SMA to NI PXIe-1078 with seven 8-ch 14-bit PXIe-5170R cards at 50 MS/s; 200-frame averaging (§2.2).
- **Process tips & pitfalls:** hand placement gives per-channel range errors → each channel shifted ±1.5 mm in 100 µm steps (31 candidates) and chosen sequentially by visual image quality (§3.3, Fig. 3). Target sits in the near field of 12.7 mm / 5 MHz elements → oscillating sensitivity; compensated by scanning a 500 µm lead 4.5–7.5 cm in 100 µm steps and applying a weighting profile (§2.2). Strongly focused short-focal-length elements would avoid this (§2.2).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 5 MHz (vendor) | §2.2 |
| −6 dB bandwidth | 63 % (stated) | §2.1 |
| resolvable feature separation | 0.9 mm | §3.2 |
| full-field vs overhead illumination CNR gain | 1.6× (pyramid phantom) | §3.2 |
| cost estimate | transducers ~15 k$, amplifiers ~7.5 k$, DAQ ~20 k$ | Table 3 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | commercial 5 MHz flat transducer | Technisonic Research ISL-0504-GP | receiver | 12.7 mm, 63 % BW | §2.2 |
| housing-3dprint | PLA | 3D-printed, printer not reported | hemispherical holder | 12 cm diameter, 16 mm bores | §2.2 |
| other | saran wrap | uBoxes | acoustic window liner | 40 µm thick | §2.2 |
| other | gelatin 8 % in water | not reported | coupling/phantom medium | RT cure | §2.2 |
| other | ultrasound gel | not reported | face coupling | not reported | §2.2 |
| cable-connector | SMA cables | not reported | amp to DAQ | not reported | §2.2 |
| other | low-noise amplifier | Mini-Circuits ZFL-500LN | per-channel preamp | 24 dB | §2.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Receive-only at 5 MHz: an AD8334 channel (LNA + VGA, ≥20 dB) replaces the ZFL-500LN directly, and our 4-channel AD9633 would need mechanical/multiplexed scanning to cover many positions. The PLA-holder + gel + plastic-film window concept transfers to holding home-made 1–10 MHz elements in a fixed geometry. No pulser use here.

## Gaps / not reported
Any transducer construction detail (bought in); element sensitivity; amplifier noise figure in use; PLA print settings and water/gel compatibility over time.
