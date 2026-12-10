# kang2022interposer — 16×16 2D arrays (4.5 & 10 MHz) on one HDI-PCB via a 3D-printed pitch-shifting interposer

**Source:** Kang, Sun, Wodnicki, He, Zeng, Lu, Yeom, Yang, Zhou, 2022, *IEEE TUFFC* 69(12):3382–3391, doi:10.1109/TUFFC.2022.3216602 (PMC author manuscript; page numbers below = AAM pages) · PDF `data/articles/kang2022interposer.pdf` (not in git)
**Type:** array (2D matrix) · **Band:** 4.5 / 10 MHz · **DIY relevance:** ★★☆

## In one sentence
A 3D-printed (SLA/DLP) interposer whose straight channels fan from a fixed 635 µm PCB pad grid to the array pitch (770 µm or 300 µm), filled with centrifuged silver epoxy so it is at once the per-element wiring and the backing — one PCB serves any 2D array geometry.

## Build intel
- **Piezo:** stimulation array = bulk hard PZT DL-48 (Del Piezo), no matching layer; imaging array = 1–3 composite of soft PZT DL-53 (Del Piezo) with EPO-TEK 301 kerf filler, two matching layers; kt 0.6 both (§II-B, Tables I–II). Piezo thicknesses not reported.
- **Interposer design:** 16×16 channels; three zones — straight zone at PCB pitch (635 µm, wall 235 µm), isometric pitch-shift zone, straight zone at array pitch (770 µm with 150 µm walls / 300 µm with 60 µm walls). Thin walls on transducer side = more absorbing fill; thick walls on PCB side = fewer shorts. Straight zones left long = margin for lapping and thicker backing (§II-B, Fig. 1).
- **Printing:** stimulation interposer on 3D Systems HD 3500 Plus (32 µm min. resolution, wax support); imaging interposer on a Kudo DLP printer (15 µm). Post-process: alcohol ultrasonic bath 15–20 min to clear resin from channels, then post-cure 46 °C × 1 h in oven; re-check every channel (§II-C).
- **Fill (= electrodes + backing):** dam matched snugly to interposer outline, glued to a glass plate; fill with E-Solder 3022 silver epoxy (Von Roll Isola), centrifuge 1000 rpm × 5 min (compacts particles → higher attenuation, removes bubbles); push interposer slowly with even high pressure down to the glass; cut dam; cure 24 h in a dry box. Leave excess paste (it shrinks); fill is one-shot — re-filling a channel leaves an isolating air gap. Lap both faces to co-planarity goal ±10 µm; dice the PCB-side face into isolated pins + dice fiducial marks (§II-C, Fig. 2).
- **Matching layer(s):** imaging array only — ML1 = Insulcast 501 + 2–3 µm silver powder, cast in a dam on the composite, centrifuged, lapped to 47 µm (Z 7.84 MRayl, c 1961 m/s); ML2 = ABS, 44 µm (Z 2.2 MRayl, c 1850 m/s), laminated after sputtering (§II-D, Table II).
- **Array specifics:** piezo bonded to interposer with a thin E-Solder layer, pressed; squeezed-out paste intentionally reaches the surrounding ground channels. Cure overnight, dice both directions aligned on the fiducials, fill kerfs with EPO-TEK 301; pour extra filler at the edge to build a "bridge" from element tops to the ground paste; sputter Cr/Au 50/100 nm as common top electrode. Pitch/kerf 770/150 µm (4.5 MHz) and 300/60 µm (10 MHz); 256 elements each (§II-D, Fig. 3, Tables I–II).
- **Interconnect:** HDI-PCB 2+N+2, 75 µm trace/space, 16×16 pad matrix at 635 µm (MKT Electronic, China); stack attached by "stamping" the PCB face of the interposer in thin E-Solder, then aligning onto the pad matrix (§II-A, §II-D).
- **Electrical / drive:** Verasonics Vantage 256; hydrophone scan at 17 V (text also says output limited to 10 Vpeak); neural stimulation run with HIFU config up to 90 Vpeak (§II-E, §III-A). C0 / impedance not reported.
- **Process tips & pitfalls:** dead elements on the 4.5 MHz array came from wax support residue blocking channels (resin printers easier to clean) (§III-A); dicing along the piezo edge shorts edge elements to ground (§II-D); ML1 delaminated during dicing → low-bandwidth patch (Fig. 4e, 6d); small apertures are hard to wax flat on the holder (§III-B). 70×150 µm channels were filled in earlier work, 70×70 µm thought possible (§IV).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 4.5 MHz (stim.) / 10 MHz (imaging) | Tables I–II |
| −6 dB bandwidth (mean) | 11 % (stim.) / 41 % (imaging; 62 % simulated) | Tables I–II, §III-B |
| element yield | 94 % / 88 % | §III-A,B |
| focal pressure, 20 mm, 17 V drive | 1.4 MPa (target > 1.7 MPa) | §III-A, Fig. 6b |
| crosstalk, adjacent / diagonal | −20 dB / −40 dB | §III-B |
| axial × lateral resolution (wires, 10 MHz) | 430×640 µm to 525×825 µm | §III-B |
| insertion loss | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | hard PZT, bulk plate | DL-48, Del Piezo Specialties | 4.5 MHz stimulation array | kt 0.6 | §II-B1, Table I |
| piezo | soft PZT 1–3 composite | DL-53, Del Piezo Specialties | 10 MHz imaging array | kt 0.6 | §II-B2, Table II |
| epoxy-adhesive | EPO-TEK 301 | Epoxy Technology | composite and kerf filler, edge bridge | not reported | §II-B2, §II-D |
| conductive | E-Solder 3022 silver epoxy | Von Roll Isola | channel fill, piezo bond, PCB stamping | centrifuged 1000 rpm 5 min, 24 h cure | §II-C, §II-D |
| backing | E-Solder-filled interposer channels | (as above) | backing + per-element conductor | attenuation not reported | §II-C, Tables I–II |
| matching | Insulcast 501 + 2–3 µm silver powder | Insulcast | ML1 (imaging array) | Z 7.84 MRayl, c 1961 m/s, 47 µm | §II-D, Table II |
| matching | ABS | not reported | ML2 (imaging array) | Z 2.2 MRayl, c 1850 m/s, 44 µm | Table II |
| conductive | Cr/Au 50/100 nm sputtered | not reported | common top (ground) electrode | — | §II-D |
| housing-3dprint | SLA print with wax support | 3D Systems HD 3500 Plus | 4.5 MHz interposer | 32 µm min. resolution | §II-C |
| housing-3dprint | DLP resin print | Kudo DLP printer | 10 MHz interposer | 15 µm min. resolution; 46 °C 1 h post-cure | §II-C |
| other | HDI-PCB 2+N+2 | MKT Electronic Co. | 16×16 pad matrix, 635 µm pitch | 75 µm trace/space | §II-A |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 256 elements vs our 4 TX / 4 RX channels: only usable with a multiplexer or by wiring a 2×2 sub-aperture. The 4.5 MHz bulk-PZT array was driven up to 90 Vpeak, matching STHV748 swing; per element (~0.6×0.6 mm, ~0.45 mm thick) C0 should be only a few pF (*inference*, not reported), i.e. kΩ-level impedance — cable capacitance will kill receive sensitivity, so a preamp/LNA close to the elements and T/R protection before the AD8334 are needed. The reusable idea for us is smaller: a printed, silver-epoxy-filled channel block as combined backing + fan-out for a small 2D/1D array, with the centrifuge/one-shot-fill/lap rules above.

## Gaps / not reported
Piezo thicknesses, C0 and electrical impedance, backing attenuation/Z of filled interposer, interposer heights, printer resins, ABS layer process, insertion loss, cost. Contradictions: hydrophone drive "limited to 10 Vpeak" (§II-E2) vs "17 V driving voltage" (§III-A); text cites "Fig 6 e–h" for the rotated-target images that are in Fig. 7 e–h; "Altera CAD tool" for PCB design (likely Altium, *inference*); 770 µm pitch at 4.5 MHz is ≈2.3 λ in water, not 2 λ (*inference*).
