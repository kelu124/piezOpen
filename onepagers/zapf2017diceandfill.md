# zapf2017diceandfill — Dice-and-fill octagon PZT elements on flex-print for 3D USCT

**Source:** Zapf, Pfistner, Liberman, van Dongen, de Jong, Leyrer, Gemmeke, Ruiter, 2017, *Int. Workshop on Medical Ultrasound Tomography* (proc. pp. 159–177), doi not reported · PDF `data/articles/zapf2017diceandfill.pdf` (not in git)
**Type:** array (sparse, 17 single elements per module) · **Band:** ~2–2.5 MHz · **DIY relevance:** ★★☆

## In one sentence
KIT build small (550 µm octagon) PZT elements by gluing PZT slabs onto a flex-print with silver epoxy, sawing them to shape in place, backing each with a PU–tungsten plug molded into holes of a PVC plate and matching with TMM4 or Al-foil/silver-glue — a good catalogue of low-cost sparse-array interconnect tricks and their yield failures.

## Build intel
- **Piezo:** PZT slabs 700 × 700 µm, 550 µm thick, pick-and-placed onto Cu pads, then diced in place to 550 µm-wide octagons (2 extra 45° cuts) (§3.1, §3.7). Simulation uses CeramTec Sonox 505 (14.2 MRayl) (Fig. 8). V1 used 1.5 mm slabs (±500 µm xy placement) but needs full cut-through with only ±10 µm z margin over a 50 µm flex foil; V2 700 µm slabs: ±100 µm xy, offcuts mostly break off, half/three-quarter-depth cuts acoustically OK per simulation (§3.5).
- **Electrodes & wiring:** flex-print (Cu/polyimide, 50 µm) glued on PVC, pin holes for alignment; PZT glued to Cu pads with low-temperature silver glue (Heraeus PC3000, stencil-printed, 600 µm opening best), cured 120 °C / 20 min (shear test) or 1 h with improved profile (§3.1, §3.7). Common ground on the front via conductive silver glue to the matching layer/foil (§3.1, §3.8.2). Multi-channel plug at the back (§3.1).
- **Backing:** PU + tungsten powder composite, up to 11 MRayl (12 MRayl in sim, Fig. 8), strongly attenuating; needs a defoamer to degas; molded into 2 mm holes of a 5 mm PVC plate behind each element, RT cure overnight (§3.1, §3.3). Ratio not reported. Fully molded backing failed planarity (20 µm spec) (§3.4.1); straight holes would not degas → conical holes widening to the rear fixed it (§3.4.2).
- **Matching layer(s):** (a) Rogers TMM4 (ceramic-filled laminate) ~6.3–6.4 MRayl, 200 µm best in KLM (double-peak broad response), machinable, low water uptake, insulating (§2.3.2, §3.8.1). (b) TU Delft option: PC3000 silver glue layer + thin metal foil (Al, or tin) as matching *and* ground, laser-cut spacer ring for parallelism, parylene waterproofing (§3.8.2).
- **Housing & sealing:** rear potted in a hard-rubber-like PU for stabilization and waterproofing (§3.1, Fig. 19).
- **Array specifics:** 17 elements per module (9 Rx, 8 Tx), irregular positions constrained to the octagon saw grid; saw fiducials every 45°; saw program split into 0/90° and 45/135° passes with manual realignment (§2.2.4, §3.6).
- **Process tips & pitfalls:** 20–30 % of elements fell off during sawing — under-cured silver glue; fixed by better cure temperature profile and centrifugal mixing (§3.7). Curing bulged the PVC substrate (§3.7). Molding bulged the flex → add 4 pin holes to tension it (§3.2). Measured opening angle smaller than FE predicted — lateral waves enlarge the effective aperture; sub-dicing each octagon into 4 proposed (§3.6). TMM4 prototype: only 7/17 elements worked (§4.1).
- **Electrical:** impedance only shown as plot, resonances "weakly pronounced" (Fig. 20); C0 / abs Z not reported.

## Measured performance
| quantity | value | locator |
|---|---|---|
| previous gen (USCT 2.0) centre frequency | 2.0 MHz (2.5 nominal), −3 dB BW 2.1 MHz, OA 23.5° | Fig. 3, §1 |
| TMM4-matched prototype −3 dB BW | 0.82 ± 0.18 MHz | Table 2 |
| TMM4 prototype opening angle / pressure | 28.5 ± 10.5° / 532 ± 618 Pa | Table 2 |
| Al + PU matched prototype −3 dB BW | 1.55 ± 0.57 MHz | Table 3 |
| Al + PU prototype opening angle / pressure | 40.3 ± 21.8° / 2970 ± 3317 Pa | Table 3 |
| silver-glue shear strength (700 µm die) | 1330 ± 366 g on Cu, 1743 ± 401 g on PI | Table 1 |
| tin-foil prototype | not measured yet | §4.2 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT ceramic | CeramTec Sonox 505 (in simulation) | active element | 14.2 MRayl, 700 µm slabs 550 µm thick | Fig. 8, §3.7 |
| conductive | silver-filled epoxy | Heraeus PC3000 | die attach to flex, front ground, matching component | stencil-printed, 120 °C 20 min cure | §3.7, §3.8.2 |
| backing | PU + tungsten powder | in-house (ratio not reported) | per-element backing plug | up to 11 MRayl, strongly attenuating, needs defoamer | §3.3 |
| matching | ceramic-filled laminate | Rogers TMM4 | single λ/4-ish matching plate | 6.3–6.4 MRayl, 200 µm, machinable, low water absorption | §3.8.1, §2.3.2 |
| matching | aluminium foil | not reported | front ground + matching with silver glue | not reported | §3.8.2, §4.3 |
| matching | tin foil | not reported | alternative ground/matching foil | impedance/sound speed "fitting", values not reported | §3.8.2 |
| silicone-encapsulant | parylene | not reported | thin front waterproofing | not reported | §3.8.2 |
| housing-3dprint | PVC plate | machined | backing substrate with conical holes | 5 mm thick, 20 µm planarity target | §3.1, §3.4.2 |
| other | Cu/polyimide flex-print | in-house layout | element interconnect | 50 µm thick | §3.2, §3.5.1 |
| epoxy-adhesive | hard-rubber-like PU | not reported | rear potting, waterproofing | not reported | §3.1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 2–2.5 MHz is well inside our band. Elements of 0.55 mm × 0.55 mm × 0.55 mm PZT have tiny C0 (order of a few pF), so electrical impedance at resonance will be kΩ-range: the ±90 V STHV748 can drive them directly but transmit pressure will be low (hundreds of Pa–kPa at distance, Tables 2–3), and on receive the AD8334's ~200 Ω-ish LNA input will load the element heavily — a local preamp or inductive tuning per element would be needed. For our purposes the transferable intel is the process (silver-glue on flex, saw-in-place, PU–W plugs, TMM4 matching), not the element size.

## Gaps / not reported
PU–W mixing ratio and powder grade; PZT supplier for the built parts (only sim material named); TMM4 thickness actually used; C0 / electrical impedance values; insertion loss; tin-foil results.
