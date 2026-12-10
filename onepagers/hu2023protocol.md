# hu2023protocol — STAR Protocol: building the $80 mini focused-ultrasound transducer (companion of hu2022affordable)

**Source:** Hu, Yang, Ye, Chen, Gong, Chukwu, Chen, 2023, *STAR Protocols* 4:102132, doi:10.1016/j.xpro.2023.102132 · PDF `data/articles/hu2023protocol.pdf` (not in git)
**Type:** single element (focused, therapy) · **Band:** 1.5 / 3.0 / 6.0 MHz · **DIY relevance:** ★★☆

## In one sentence
Step-by-step recipe (0.5–1 h build) for the hu2022affordable device: buy a pre-focused Del Piezo PZT bowl, solder a split 50 Ω coax to it, epoxy the joints, drop it in a PLA-printed housing with a gel-filled coupling cone — open STL files at https://github.com/ChenUltrasoundLabWUSTL/stereotactic-system.git.

## What the protocol adds over hu2022affordable
- **Parts list with catalogue numbers** (Key Resources Table, p. 2): PZT DL-47 (Del Piezo), Devcon epoxy (two entries: cat. 21045-6PK and DA005), Weller solder 84032-12205, Thorlabs "BMC" cable CA2124 (BNC, *inference*), McMaster-Carr neodymium magnets 7048T32, Ultimaker 3D printer, Aquasonics gel 03-50, Keysight 33500B generator, E&I 1020L amplifier, Onda HGL-200 hydrophone.
- **Wiring is soldered, not glued:** split a 50 Ω coax into + and − leads, solder to the two electrodes (step 2–3, Fig. 1B); clean the PZT surface with 100 % alcohol first or the solder won't hold (Troubleshooting 1). hu2022 said "gluing two wires".
- **Housing material stated:** PLA (step 5). Printed housing may need dimension tweaks if the element doesn't fit (Troubleshooting 1).
- **Timings:** build + calibrate 0.5–1 h; attach to stereotax 0.5 h; BBB-opening run 1–2 h; evaluation 0.5–1 h (pp. 2–9).

## Build intel
- **Piezo:** PZT DL-47, 13 mm diameter, 10 mm radius of curvature, $80 per element; 1.5 / 3.0 / 6.0 MHz versions (step 1, step 10 note).
- **Electrodes & wiring:** split 50 Ω coax soldered to the electrodes; continuity check with a multimeter after soldering and repeatedly during assembly until the PZT is fixed (steps 3, 6 CRITICAL).
- **Backing:** none described (air-backed as in hu2022).
- **Housing & sealing:** epoxy over the solder joints (waterproofing + strain relief, step 4); PZT encased in the PLA housing and sealed with epoxy (step 6); magnets in housing and adapter for click-on mounting (step 12); 3D-printed pointer marks the geometric focus (step 18b).
- **Coupling:** coupling cone filled with degassed gel each use — degas the gel by centrifuging, inject slowly with a syringe to avoid bubbles (step 7); degas water in a side-arm flask under vacuum, faster with a magnetic stirrer (step 8).
- **Electrical:** no matching network — Re(Z) at resonance 31–59 Ω (step 6 note). Chain: function generator → power amplifier → transducer (step 19).
- **Calibration:** needle hydrophone in degassed water tank, same TX chain as the experiment; use short ~10-cycle pulses to avoid reflections and hydrophone cavitation damage (steps 9–10).
- **Cleaning:** remove gel, flush with alcohol, wipe and dry (step 25).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 1.5 / 3.0 / 6.0 MHz (nominal) | step 10 note |
| −6 dB bandwidth | not reported | — |
| skull transmission | 81.0 ± 4.2 / 65.2 ± 2.1 / 38.6 ± 2.2 % | step 10 note |
| focal FWHM (lateral) | 1.8 ± 0.1 / 1.0 ± 0.1 / 0.5 ± 0.0 mm | step 10 note |
| focal FLHM (axial) | 5.9 ± 0.1 / 3.6 ± 0.2 / 3.0 ± 0.1 mm | step 10 note |
| Re(Z) at resonance | 31–59 Ω | step 6 note |
| therapy burst | 10 ms pulse, 1 Hz PRF, 120 s | step 20 |
| safe cavitation index | CI = P/f < 0.38 | Troubleshooting 4 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT bowl DL-47 | Del Piezo Specialties LLC | focused active element | 13 mm dia., 10 mm radius of curvature, $80 | step 1, KRT |
| epoxy-adhesive | Devcon epoxy | Devcon, cat. 21045-6PK and DA005 | covers solder joints, seals PZT in housing | not reported | steps 4, 6, KRT |
| conductive | solder | Weller 84032-12205 | wire-to-electrode joints | not reported | step 3, KRT |
| cable-connector | 50 Ω coax, split into two leads | not reported | element lead | 50 Ω | step 2 |
| cable-connector | BNC cable | Thorlabs CA2124 | amplifier connection | not reported | KRT |
| housing-3dprint | PLA | Ultimaker printer | housing, coupling cone, adapter, focus pointer | STL on GitHub | steps 5, 11, 18b |
| other | neodymium magnets | McMaster-Carr 7048T32 | quick-release mount | — | step 12, KRT |
| other | ultrasound gel, degassed by centrifuge | Aquasonics 03-50 | coupling in cone | — | step 7, KRT |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Same as hu2022affordable: a 31–59 Ω load is easy for the STHV748 at ±90 V with no tuning. The 10 ms bursts at 1 Hz are far longer than a pulse-echo pulser is meant for — check STHV748 duty/thermal limits, or use the element at short bursts only. Air backing → long ring-down; for pulse-echo add a T/R switch/limiter in front of the AD8334 and expect narrow band. The soldering + alcohol-clean + epoxy-over-joint + multimeter-check sequence is directly reusable for our own disc/bowl builds.

## Gaps / not reported
Bandwidth, C0, efficiency (kPa/V), solder temperature, epoxy cure schedule, PLA print settings, how the gel cone is sealed to the element face. Contradictions vs hu2022affordable: wires soldered here vs "glued" there; sonication 10 ms / 1 Hz / 120 s here vs 6.6 ms / 5 Hz in hu2022 (§II-C). Two different Devcon catalogue numbers are listed for "epoxy" without saying which is used where.
