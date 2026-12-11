# speicher2025wearable — Wearable 256-element 5.8 MHz linear array with in-probe LV MUX/LNA ASICs on a 32-ch system

**Source:** Speicher, Grün, Weber, Hewener, Klesy, Rumanus, Strohm, Stamm, Perotti, Tretbar, Fournelle, 2025, *Applied Sciences* 15:3600, doi:10.3390/app15073600 (CC BY 4.0) · PDF `data/articles/speicher2025wearable.pdf` (not in git)
**Type:** array + system (linear, MUX-based, wearable) · **Band:** 5.8 MHz peak (5 MHz class) · **DIY relevance:** ★☆☆

## In one sentence
Fraunhofer IBMT drove a 256-element PZT linear array (128 TX-only + 128 RX-only elements) from 32-channel portable electronics by grouping transmit elements 4-to-1 and putting custom 8:32 low-voltage MUX + LNA ASICs in the probe's receive path — image resolution and side lobes matched a fully populated 256-ch system, contrast dropped 5–10 dB; the reusable idea is the channel-count trick, not the transducer recipe.

## Build intel
- **Piezo:** bulk PZT, diced into 256 elements, pitch 200 µm, elevation 10 mm (§2.4). PZT grade, thickness, kerf not reported.
- **Electrodes & wiring:** common ground by gold sputtering; elements contacted by a flex PCB carrying the 4 MUX ICs, folded to keep housing flat (§2.4, Fig. 3A). Multi-micro-coax cable with custom connector PCBs both ends (§2.4).
- **Backing:** polyurethane backing (recipe, Z not reported) (§2.4).
- **Matching layer(s):** two matching layers "to optimize bandwidth", applied after the ground electrode; materials/thickness not reported (§2.4).
- **Lens / focusing:** protective silicone layer moulded as elevational lens; geometry from simulation, cast in a dedicated mould (§2.4, Fig. 3B). Focal depth not reported.
- **Housing & sealing:** custom 3D-printed housing, 11 mm tall, side cable exit to lower centre of mass; body-worn with custom holder (DITABIS GmbH) and gel (§2.4, Fig. 4, §3.2).
- **Array specifics:** 128 TX elements wired in groups of 4 to 32 TX channels (same delay per group); 128 RX elements reached through four 8×(4:1) MUX ASICs (32 out of 128), 4 TX/RX events per full frame (§2.1, §2.4, Fig. 2). Pre-test on a commercial 128-el 5 MHz array: even-TX / odd-RX gave little image loss vs full aperture (Fig. 1).
- **MUX ASIC:** PREMA 800 nm BiCMOS, 2.8 V CMOS transmission gates, bipolar LNA per channel (lowers output impedance for long cable, compensates switch loss), input limited to < ±0.7 V AC-coupled, 3-wire serial control, 17 mW (§2.2, §3.1.1).
- **Electrical / system:** 32-ch board with 4 commercial octal transceivers, tri-state bursts up to ±100 V, up to 44 dB RX gain, 12-bit 50 MSPS, Zynq-7 FPGA, USB (1.8 Gbit/s) + Wi-Fi (~15 Mbit/s), 11 W from battery (§2.3, §3.1.3). Element C0/impedance not reported.
- **Process tips & pitfalls:** 8 of 128 RX elements dead (acoustic block or ASIC, unclear) (§3.1.2, Fig. 5B). Shallow-lesion contrast loss attributed to grouped-TX near-field wavefront (§4).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre (peak) frequency | 5.8 MHz, homogeneous over aperture | §3.1.2, Fig. 5C |
| −6 dB bandwidth | distribution only in Fig. 5E, appears small due to a spectral dip; numeric value not reported | §3.1.2 |
| MUX off-isolation | > 60 dB below 4 MHz, 50–60 dB at 4–10 MHz | §3.1.1, Fig. 5F |
| MUX+LNA on gain | 0 to 4 dB, 0.2–9 MHz | §3.1.1 |
| lateral resolution (FWHM) | ~600 → ~1000 µm over depth | §3.1.4, Fig. 6E |
| side lobe level | −30 to −45 dB (10 dB better with ≥10 PW angles) | §3.1.4, §4 |
| penetration / lesion depth | 11–12 cm wires; lesions to 7 cm (CNR 4 dB to 45 mm) | §3.1.4, §4 |
| frame rate | 40 data sets/s Wi-Fi → 10 full frames/s | §3.1.3 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | bulk PZT, diced | not reported | 256-el. active layer | pitch 200 µm, elevation 10 mm, 5.8 MHz | §2.4 |
| backing | polyurethane | not reported | backing | not reported | §2.4 |
| conductive | sputtered gold | in-house | common ground electrode | not reported | §2.4 |
| matching | two matching layers | not reported | broadband matching | not reported | §2.4 |
| lens | silicone, moulded | not reported | protective layer + elevational lens | geometry from simulation | §2.4 |
| housing-3dprint | 3D-printed housing | custom | flat wearable housing | 11 mm height | §2.4 |
| cable-connector | flex PCB with 4 MUX ASICs | custom | element fan-out + MUX | foldable | §2.4, Fig. 3A |
| cable-connector | multi-micro-coax cable | not reported | probe to electronics | custom connector PCBs | §2.4 |
| other | sonography gel | clinical | skin coupling | — | §3.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 5.8 MHz is in band and the ±100 V tri-state transceivers are the same class as the STHV748, so elements of this kind are directly drivable. The architecture is the relevant lesson for a 4-channel stack: separate TX and RX elements, gang several TX elements per pulser channel, and put a low-voltage MUX (< ±0.7 V, so no T/R switch needed on RX-only elements) plus a buffer/LNA next to the array before the AD8334. Building the acoustic block itself needs a dicing saw, sputtering and lens moulding — well beyond kitchen-table.

## Gaps / not reported
PZT grade/thickness, kerf, backing and matching recipes, lens radius, element impedance/C0, numeric bandwidth, insertion loss, transmit pressure, cost.
