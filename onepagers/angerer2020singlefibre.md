# angerer2020singlefibre — Assembling 17-fibre PZT-composite arrays, with KLM-guided impedance QC

**Source:** Angerer, Zapf, Leyrer, Ruiter, 2020, *Applied Sciences* 10:4927, doi:10.3390/app10144927 · PDF `data/articles/angerer2020singlefibre.pdf` (not in git)
**Type:** array (sparse, 17 single-fibre elements) + measurement/QC · **Band:** ~1.9 MHz series resonance · **DIY relevance:** ★★☆

## In one sentence
KIT's production recipe for a 24.6 mm piezocomposite disc holding 17 PZT fibres (450 µm diameter) on a PCB with printed conductive epoxy, a TMM4 matching disc and PU–tungsten backing in PCB drill holes — plus a useful trick: the impedance phase at thickness resonance after each assembly step tells you whether the backing went on correctly.

## Build intel
- **Piezo:** disc 24.6 mm diameter × 0.75 mm, 17 PZT fibres 450 µm diameter, pseudo-random layout, spun from CeramTec Sonox P505 powder (polysulfone spinning, Fraunhofer IKTS), set in a mask and potted in EpoTek 301-2, machined and diced (§2.2). Model fibre thickness 770 µm (Table A1). Nt/d predicts fs 2.44 MHz but measured 1.84 MHz — fibre processing changes properties; fit needed sE33 +11 %, kt 0.53 → 0.58 (§2.5, Table A1).
- **Electrodes & wiring:** front (ground) side uniformly Au-sputtered; rear anchor-shaped sputtered electrodes abraded during IPA wipe → replaced by a 50 µm printed conductive epoxy layer (EpoTek EJ2189-LV) cured at **room temperature** to avoid disc twisting from thermal mismatch (§2.2, Fig. 4). PCB: 19 round pads with a milled concentric groove around each to stop squeezed adhesive shorting; conductive adhesive stencil-printed; disc pick-and-placed (Besi Datacon EVO2200); ground via two redundant holes filled with conductive adhesive (§2.3, Fig. 5).
- **Backing:** PU (Vosschemie Flexovoss K6S) + tungsten powder, **1:2.5 by weight**, dispensed into 4.5 mm deep PCB drill holes behind each fibre (§2.3). Fitted backing Z 5.8 MRayl (§3.1, Table A2). (Companion paper angerer2022single states 1:2 — *inconsistency between the two papers*.)
- **Matching layer(s):** Rogers TMM4 sheet, 425 µm nominal (430 µm measured), with 35 µm Cu cladding: disc milled out, Cu stripped by FeCl3 wet etch for a flat, parallel bond; bonded with **42 mg** EpoTek 301-2 dispensed at disc centre (~60 µm bondline) (§2.3, Fig. 6, Table A2). Model predicted a TMM4 resonance at 1.28 MHz that was not seen — one TMM4 disc spans all elements (§3.1).
- **Housing & sealing:** PCB + plug soldered, glued (Reltec Bondit B-45) into stainless tubes 30 mm Ø × 70 mm (§2.3, Fig. 7).
- **Electrical:** per element Cp 3.35 pF bare → 6.87 pF final; PCB adds ~2.07 pF; Zmin ~11–14 kΩ at fs (Table 1, §3.2). Impedance analyser HP4191A (§2.5).
- **Process tips & pitfalls:** QC by phase angle φt at thickness resonance: threshold −62.6° detects 94 % of backing faults at 5 % false positives; matching-layer bond faults detectable only ~46 % (§3.3, Fig. 13). Previous generation failed (up to 1/3 of arrays after 1 yr) from loose wire bonds under PZT shear stress → moved to glued flat interconnect (§2.1). Cp rises after backing although no conductor added — maybe tungsten changing permittivity (§4).

## Measured performance
| quantity | value | locator |
|---|---|---|
| series resonance fs (final, n = 68) | 1.94 ± 0.05 MHz (bare fibre 1.84) | Table 1 |
| Cp at 500 kHz (final) | 6.87 ± 0.89 pF | Table 1 |
| abs Z min at fs (final) | 11.74 ± 1.40 kΩ | Table 1 |
| phase at thickness resonance (final) | −69.3 ± 4.8° (bare −3.1°) | Table 1 |
| centre frequency / bandwidth in water | not reported (see angerer2022single) | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT fibres in epoxy disc | CeramTec Sonox P505 powder, fibres by Fraunhofer IKTS | 17 active elements | 450 µm Ø, ~750–770 µm thick, kt fitted 0.58 | §2.2, Table A1 |
| epoxy-adhesive | low-viscosity epoxy | Epoxy Technology EpoTek 301-2 | composite filler + matching-layer bond | Z 2.85 MRayl, c 2640 m/s, 60 µm bondline | §2.2, §2.3, Table A2 |
| conductive | silver epoxy | Epoxy Technology EpoTek EJ2189-LV | printed rear electrodes, PCB attach | 50 µm, Z 5.14 MRayl, c 1700 m/s, RT cure | §2.2, Table A2 |
| backing | PU + tungsten powder | Vosschemie Flexovoss K6S + W (grade not reported) | per-element backing plug | 1:2.5 wt, fitted Z 5.8 MRayl | §2.3, Table A2 |
| matching | ceramic-filled thermoset laminate | Rogers TMM4 | single matching layer | Z 6.40 MRayl, c 3280 m/s, 425–430 µm | §2.3, Table A2 |
| epoxy-adhesive | structural adhesive | Reltec Bondit B-45 | glue array into steel housing | not reported | §2.3 |
| housing-3dprint | stainless steel tube | not reported | housing | 30 mm Ø × 70 mm | Fig. 7 |
| other | FeCl3 etchant | not reported | strip Cu cladding from TMM4 | not reported | §2.3 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — ~2 MHz is in band and the STHV748 at ±90 V will drive these, but each element is a ~7 pF / ~12 kΩ source: driving efficiency and especially receive SNR into a ~200 Ω-class AD8334 input will be poor without a high-impedance preamp or per-element tuning (a series inductor resonating 7 pF at 2 MHz is ~0.9 mH — impractical; a JFET/op-amp buffer near the element is the realistic route). For our larger single elements, the reusable intel is the TMM4 matching (Cu-etch, 42 mg 301-2 bond), the PU-K6S/W backing ratio and the φt-at-resonance QC check.

## Gaps / not reported
Tungsten grade/particle size; backing attenuation; acoustic output, bandwidth, insertion loss (given only in the companion paper); Table A1 lists r0 = 450 µm while §2.2 gives 450 µm as *diameter* — *likely a table typo*.
