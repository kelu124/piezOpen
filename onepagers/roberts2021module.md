# roberts2021module — 16-element transducer module for open-UST

**Source:** Roberts, Martin, Brown, Cox, Treeby, 2021, *IEEE IUS 2021* (4 pp.) · PDF `data/articles/roberts2021module.pdf` (not in git)
**Type:** array (16-element linear module) · **Band:** ~1.2–3.9 MHz · **DIY relevance:** ★★★

## In one sentence
The intermediate step between FlexUCT (`roberts2019flexuct`) and open-UST (`roberts2023openust`). It is a 16-element module of off-the-shelf PZT bars with a tungsten/Araldite matching layer blade-coated into a PVA mould, conductive-epoxy terminations to an interconnect PCB, and a more absorbing 80.8 wt % W backing. This paper gives the tungsten powder grade and the conductive-epoxy part number.

## Build intel
- **Piezo:** individual 10 × 1 × 1 mm PZT bars from American Piezo Ceramics. The 1 mm thickness gives a 2 MHz half-wave in-air resonance (§II–III).
- **Element sizing:** k-Wave sims (2 MHz, 0.25 mm grid) put the 10 mm elevation height at < 8 mm beamwidth over a 140 mm ROI, with 7.5 mm predicted at the centre. The 1 mm width gives a 50° lateral opening angle; wider bars were kept because they are more sensitive and easier to handle, which helps yield (§II, Fig. 2).
- **Matching layer:** **5 µm tungsten powder (Tungsten Alloys, UK)** + Araldite Standard (Huntsman), **86.9 wt % W**, Z = 6.77 MRayl, c = 1317 m/s, λ/4 = 165 µm at 2 MHz (§II). The text's "165 mm" is a typo. Mixed **10 min with a silicone bowl and spatula** and scraped with a razor blade held at 45° over bars sitting in a 3D-printed PVA mould with **1.165 mm-deep slots** (1 mm bar + 165 µm). The mould is then dissolved in water (§III, Fig. 3A).
- **Electrodes & wiring:** rear electrodes go to PCB pads with **MG Chemicals 8331-14G conductive epoxy**. Front electrodes go to the PCB with conductive epoxy after the backing is cast. The bottom 0.5 mm of each electrode is left free for the connection (§III, §IV-C). A 34-conductor shielded round ribbon cable (3M) connects through an insulation-displacement connector on a PCB header, ending in an ITT Cannon DL5-260P plug in a copper-foil-lined PLA backshell (§III).
- **Backing:** W/Araldite **80.8 wt %**, about 24 mm thick (*inference* from the 48 mm round trip). Expected α ≈ 7.8 dB/cm at 0.6 MHz, interpolated from Grewe 1990, which gives 37 dB over the 48 mm round trip at the lowest frequency of the reverberation seen in 2019. The rear face has a 45° wedge scattering structure. Cast directly behind the bars, which are held in a second PVA alignment mould (§II–III, Fig. 3B-D).
- **Housing & sealing:** PLA housing. The module is wrapped in copper foil soldered to the cable braid, then encapsulated in Araldite Standard using a PVA mould. **The PZT faces were left uncoated**; a later version was to use water-matched PU (§III), which became Aptflex F7 in 2023.
- **Electrical:** field scans used a 3-cycle 2 MHz **50 V** tri-state pulse (Verasonics Vantage-256). Impulse response used a single 16 ns positive pulse at **80 V** (§IV-A, §IV-D). No electrical matching is described.
- **Process tips & pitfalls:** the effective elevation is shorter than 10 mm because of the unmatched 0.5 mm contact strip, so the beamwidth came out at 8.1 mm against 7.5 mm predicted (§IV-C). A local minimum appears in the spectrum between 1.65 and 1.8 MHz, so not every in-band frequency carries useful energy (§IV-D).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 2.53 ± 0.12 MHz (Gaussian fit to Tx impulse spectrum) | §IV-D |
| −6 dB band | 1.17 ± 0.15 to 3.87 ± 0.16 MHz (≈107 % FBW, *inference*) | §IV-D |
| inter-element amplitude std (normalised) | 8 % | §IV-D |
| elevation / lateral skew std | 0.41° (max 0.67°) / 2.07° (max 3.62°) | §IV-B |
| Tx-Rx elevation beamwidth at 110 mm | 8.1 ± 0.23 mm | §IV-C |

*Note:* the 2023 full array reports fc ≈ 1.22 MHz (unfiltered peak) with the matching layer tuned to 2 MHz. The different definition here (Gaussian fit, 16 ns pulse) probably explains the 2.53 MHz figure (*inference*).

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT bars 10×1×1 mm | American Piezo Ceramics (APC) | element | 2 MHz half-wave in air | §II–III |
| filler-powder | tungsten powder 5 µm | Tungsten Alloys, UK | filler for matching and backing | 5 µm particle | §III |
| epoxy-adhesive | Araldite Standard | Huntsman | composite matrix and encapsulation | high viscosity, no settling | §II–III |
| matching | W/Araldite 86.9 wt % | in-lab mix | λ/4 at 2 MHz | Z 6.77 MRayl, c 1317 m/s, 165 µm | §II |
| backing | W/Araldite 80.8 wt % | in-lab mix | ~24 mm backing with 45° wedges | α ≈ 7.8 dB/cm at 0.6 MHz (estimated) | §II |
| conductive | silver conductive epoxy | MG Chemicals 8331-14G | electrode-to-PCB joints | — | §III |
| housing-3dprint | PVA (sacrificial) and PLA | not reported | moulds, housing, backshell | water-soluble PVA | §III |
| cable-connector | 34-conductor shielded round ribbon cable | 3M | module cable | — | §III |
| cable-connector | DL5-260P connector | ITT Cannon | Verasonics plug | — | §III |
| other | copper foil | not reported | EMI shield soldered to braid | — | §III |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The module was driven at 50–80 V, which is within STHV748 range, and a 16 ns spike is easy to produce. As in open-UST, the elements are high-impedance (about 1 kΩ), so expect an inductive tune and a T/R switch in front of the AD8334. Four of our channels can drive a quarter of a module.

## Gaps / not reported
Electrical impedance; cure schedule; insertion loss and sensitivity; measured backing attenuation (only estimated); matching-layer thickness statistics for this batch.
