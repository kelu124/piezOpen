# yddal2014opensource — Open-source 3D-printed 6-transducer 1 MHz sonication chamber

**Source:** T. Yddal, S. Cochran, O. H. Gilja, M. Postema, S. Kotopoulis, 2015 (online 2014), *Biomedical Engineering / Biomedizinische Technik* 60(1):77–87, doi:10.1515/bmt-2014-0046 (HAL hal-03192888) · PDF `data/articles/yddal2014opensource.pdf` (not in git; page numbers = journal pages 77–87, PDF p. 2–12)
**Type:** single element ×6 (therapy, unfocused) + electrical matching · **Band:** ≈ 1 MHz · **DIY relevance:** ★★☆

## In one sentence
Six home-assembled 1 MHz PZ26 disc transducers (glass-bubble/epoxy backing, aluminium case, front face grounded via silver paint) in a 3D-printed frame for 24-well plates / OptiCell, with a detailed, reusable **transmission-line-transformer 2.25:1 matching** recipe that tripled pressure output; narrowband by design, but the assembly and matching tricks transfer.

## Build intel
- **Piezo:** Ø 15 mm × 2 mm PZ26 (Navy Type I, hard PZT) discs, screen-printed silver electrodes, Meggitt (Ferroperm) (p. 80 "Ultrasound transducers"). Manufacturer variance ≈ 8 % (p. 83).
- **Electrodes & wiring:** rear electrode to inner conductor of **RG178/U** coax; case to shield with silver-loaded conductive epoxy (Oxford Instruments); front electrode connected to the case with **conductive (silver) paint**, so the wet face is grounded and electrode-free (p. 80, Fig. 2). All six share a common earth, brought out on a DB-25 connector (p. 80).
- **Backing:** 3M **K1 glass bubbles + Struers EpoFix epoxy, "w/w ratio of 8–9:1, respectively"** → density 0.6 g/cm³ (the 0.6 g/cm³ only works out if it is epoxy:bubbles ≈ 8–9:1 by weight, ≈ 50 vol % bubbles — *inference*, the wording reads the other way round); still pourable at this ratio, higher ratio becomes a paste that dislodges cables/cracks elements. Vacuum-cycled 20× between 0.5 mbar and atmosphere every 20 s to remove air (p. 80). Light, minimally damping backing by intent (Fig. 2 caption). Z, attenuation not reported.
- **Matching layer:** none (bare grounded electrode face) (Fig. 2).
- **Housing & sealing:** aluminium cylinders 17 mm ID × 25 mm OD × 25 mm long (p. 80, Fig. 2); bonded into the frame with EpoFix, sealed with tape (p. 81). Frames printed on a ProJet 1500: holes printed 0.3 mm undersize, extrusions 0.2 mm oversize, +0.5 mm clearance added; STL export ≤ 0.01 mm deviation / ≤ 5°; orient parts so supports avoid mating faces; 5–8 h per print, sanded (mouse sander then P180 wet) (p. 80).
- **Electrical:** measured Z = 109(±13) + j50(±11) Ω at 1.01 MHz (device A) and 76(±24) + j50(±21) Ω at 0.96 MHz (device B), TrewMac TE1000 (p. 81–82). Matched to 50 Ω with **trifilar transmission-line transformers, 2.25:1, seven turns**, W2FMI-2.25:1-HU50 / -HU112.5 designs, on Amidon ferrite toroids 12.5 mm OD × 8.0 mm ID × 6.5 mm, 28 AWG 7-strand wire (p. 81–82, Fig. 3). Reflection coefficient 0.45 → 0.19 per element (0.09 all six in parallel, shift to 1.08 MHz) (p. 82, Fig. 4). Drive: Tektronix AWG → E&I 2100L 100 W amp (p. 81).
- **Process tips & pitfalls:** small toroids **saturate after 5 min at 100 W** without cooling and then reflect up to 95 % — cool them or use larger cores/thicker wire (p. 84 Discussion). Glass-bubble backing reduced modal interference and inter-device impedance spread (p. 83). Cost ≈ €220 consumables, 8 h per 6-element device (Table 2).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 1.08 MHz (24-well) / 1.17 MHz (OptiCell) | Table 1 |
| −3 dB bandwidth | 0.17 MHz (15.8 % / 14.6 %) — −6 dB not reported | Table 1 |
| peak-peak pressure | mean max 1.5 MPa per element; CoV 6 % within, 3 % between devices | p. 83, Fig. 8A |
| matching gain | pressure output ×3.15 with transformer | p. 83, Fig. 8B |
| reflected power at 100 W RMS | 2 % (A), 5 % (B) | p. 84 |
| focal area (−3 dB) | 148 ± 21 mm² (A), 106 ± 11 mm² (B) | p. 83, Fig. 7 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZ26 hard PZT disc, screen-printed Ag | Meggitt (Ferroperm) | active element | Ø 15 mm × 2 mm, ≈ 1 MHz | p. 80 |
| filler-powder | hollow glass microspheres | 3M K1 glass bubbles | backing filler | backing density 0.6 g/cm³ at 8–9:1 w/w | p. 80 |
| epoxy-adhesive | embedding epoxy | Struers EpoFix | backing matrix, frame bonding | pourable at 8–9:1 | p. 80–81 |
| backing | glass bubble / EpoFix mix | 3M K1 + Struers EpoFix | low-density backing/encasing | 0.6 g/cm³, low damping | p. 80 |
| conductive | silver-loaded epoxy | Oxford Instruments | case-to-shield bond | not reported | p. 80 |
| conductive | silver conductive paint | not reported | front electrode to grounded case | not reported | p. 80, Fig. 2 |
| housing-3dprint | aluminium tube | not reported | transducer case | 17 ID × 25 OD × 25 mm | p. 80 |
| housing-3dprint | ProJet 1500 photopolymer | 3D Systems | device frame | holes −0.3 mm, extrusions +0.2 mm | p. 80 |
| cable-connector | RG178/U coax | not reported | element lead | not reported | p. 80 |
| cable-connector | DB-25 connector | not reported | 6-channel interface, common earth | — | p. 80 |
| other | ferrite toroid + 28 AWG 7-strand wire | Amidon Associates | 2.25:1 TLT matching | 12.5 × 8.0 × 6.5 mm | p. 81–82 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Elements of this size are easy loads (≈ 100 Ω at resonance), but a hard-PZT, light-backed, unmatched element with 15 % BW rings for many cycles, so pulse-echo axial resolution would be poor; it suits through-transmission tests at 1 MHz. The TLT trick does transfer: a 2.25:1 transformer between an ≈ 100 Ω element and a 50 Ω path also raises receive signal into the AD8334, but it must sit after any T/R switch, and for short ±90 V pulses (not 100 W CW) core saturation is not an issue. For imaging, swap PZ26 → PZ27/soft PZT and the glass-bubble backing → W-epoxy, as the authors themselves suggest (p. 84).

## Gaps / not reported
Backing Z/attenuation, cure schedule, silver-epoxy/paint products, solder method, hydrophone details beyond calibration standard, pulse-echo waveform, −6 dB BW, C0.
