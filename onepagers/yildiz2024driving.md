# yildiz2024driving — Low-cost 0.1–1 MHz unipolar HV drivers, 16-ch dome array and programmable L-matching (PhD thesis)

**Source:** B. Ilbilgi Yildiz, 2024, *PhD thesis, Imperial College London (Dept. Bioengineering)*, CC BY-NC-ND · PDF `data/articles/yildiz2024driving.pdf` (not in git; thesis page = PDF page; several pages have broken text extraction — read as images)
**Type:** electronics (drive + matching) + array system · **Band:** 0.1–1 MHz · **DIY relevance:** ★★☆

## In one sentence
A $32/channel unipolar 0–150 V square-pulse driver (OPA455 + TTC008 BJT + BSP88 MOSFET, PWM-set amplitude), a series-120 µH-inductor "filter/match", MD0101 T/R protection, scaled to 8- and 16-channel dome arrays of PZT/PVDF stacks in a 3D-printed frame, plus a Teensy-controlled MP4835A-switched L-network bank — mostly electronics intel; the transducers themselves are thin on fabrication detail.

## Build intel
- **Piezo / array elements:** PZT/PVDF stacked transducers from earlier group work: Meggitt Pz27 (PZT-5 / Navy Type II) disc for 500 kHz + 28 µm PVDF receiver (Precision Acoustics), both Ø 16 mm, two 3D-printed matching layers and one 3D-printed backing layer (§3.4.1, p. 88–89). Layer materials/thicknesses not given here (ref. [4]).
- **Array specifics:** 8 then 16 elements on a dome frame printed in Vero Clear (Objet 30 Pro, Stratasys); radius ≈ 15 cm (16-el. inner Ø 15.4 cm = natural focus at 0.5 MHz), 1 ring (8) or 2 concentric rings (16), hand-assembled so element positions were re-measured for delays (§3.4.1, §3.4.3, p. 88–91, 95). Element impedance spread 382–403 Ω (p. 91).
- **Electrical — driver:** PWM (10 kHz, 5–99 % DC) → 2nd-order RC LPF (16.2 kΩ/33 nF ×2, fc ≈ 300 Hz) → OPA455 non-inverting gain 46 → TTC008 BJT follower on a 158 V rail → output node pulled low by BSP88 MOSFET driven by the 3.3 V frequency/phase signal (inverter action), 1 µF DC-block, 1 kΩ to ground (§2.3.1, Fig. 2.2, p. 63–64). Output 0–150 V unipolar, 7.5 V steps, min delay 15 ns (Table 3.1). Limit ≈ 1 MHz: TTC008 storage time 3.3 µs and MOSFET edge overshoot (p. 70, §3.6.1 p. 104).
- **Electrical — matching:** single series 120 µH inductor per channel acts as LPF + match at 0.5 MHz, halving harmonics (p. 65, Fig. 2.9). Programmable network: 5× MP4835A 32-ch ±100 V switches, binary banks 1 nH–199.999 µH and 1 pF–99.999 nF, four L-topologies, 25 × 15 cm PCB, Teensy 4.1 via MATLAB (§4.3.2, Figs. 4.3–4.5).
- **T/R protection:** Microchip MD0101 (±100 V, ≈ 15 Ω on, clamps RX to ±0.6 V, no supply needed, switches to TX when TX–RX > 2 V); 4 per 16-ch matching PCB (p. 65, p. 91).
- **Process tips & pitfalls:** 8-ch built from wired single boards lost amplitude with frequency (connection losses) — fixed on a single 16-ch PCB (p. 104); low-V impedance-analyser values may not hold at high drive (p. 130); one inductor value used despite element spread (p. 89).

## Measured performance
| quantity | value | locator |
|---|---|---|
| driver output | 0–150 V unipolar, linear in PWM DC, 0.1–1 MHz | Fig. 2.7, Table 3.1 |
| 1 MHz Olympus transducer, single driver | linear up to ≈ 800 kPa, then saturating | p. 72 |
| 16-element array focus | ≈ 600 kPa free field at 0.5 MHz, 5 cycles | §3.5.3, p. 101–102 |
| steering | ± 10 mm axial demonstrated | Fig. 3.18 |
| Olympus 1 MHz transducer abs Z | 153 Ω, +10° at 1 MHz; 20.6 Ω at 3 MHz | Table 4.1 |
| Olympus 0.5 MHz transducer abs Z | 105 Ω, −28.6° at 0.5 MHz | Table 4.1 |
| dynamic matching gain | PNP +66.6 % to +422.5 % (e.g. +89.8 % type-b at 0.5 MHz) | Abstract, §4.4.1 |
| cost | $32/channel; 128 ch ≈ $1600 excl. PSU/controller | p. 104 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5 (Navy II) disc | Meggitt Pz27 | 500 kHz transmit element | Ø 16 mm | p. 88 |
| piezo | PVDF film | Precision Acoustics | stacked broadband receiver | 28 µm, Ø 16 mm | p. 88–89 |
| matching | 3D-printed matching layers (×2) | not reported | element front layers | not reported | p. 89 |
| backing | 3D-printed backing layer | not reported | element backing | not reported | p. 89 |
| housing-3dprint | Vero Clear photopolymer (PolyJet) | Stratasys Objet 30 Pro | dome array frame | R ≈ 15 cm | p. 88, p. 91 |
| other | series inductor | not reported | LPF + matching at 0.5 MHz | 120 µH | p. 65, p. 89 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The driver is a slower, sub-1 MHz cousin of our STHV748 (which already gives ±90 V bipolar with fast edges up to many MHz), so no need to copy the topology; useful points are: (1) the MD0101 as a passive ±100 V T/R limiter in front of the AD8334 — matched to STHV748 voltages; (2) a series inductor sized to resonate C0 at fc both filters square-wave harmonics on TX and boosts RX; (3) the binary L/C bank idea for finding the best match per element before freezing values. The 382–403 Ω elements here would need a step-down match for a 50 Ω path.

## Gaps / not reported
Element fabrication details (matching/backing materials, thicknesses), bandwidth of elements, receive (cavitation) chain noise figures, RX-side matching (explicitly not tested, p. 130).
