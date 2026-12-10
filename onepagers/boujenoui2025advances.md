# boujenoui2025advances — Review: crosstalk mechanisms, measurement and reduction in ultrasonic arrays

**Source:** A. Boujenoui, N. El Atlas, A. Bybi, H. Reskal, L. Elmaimouni, 2025, *Sensors* 25:7666, doi:10.3390/s25247666 (CC BY 4.0) · PDF `data/articles/boujenoui2025advances.pdf` (not in git)
**Type:** array (review, crosstalk) · **Band:** generic (examples 5–7.5 MHz) · **DIY relevance:** ★☆☆

## In one sentence
A broad, qualitative review of acoustic, mechanical and electrical crosstalk in CMUT, PMUT and bulk-PZT arrays. It covers how to measure crosstalk (direct neighbour voltage, LDV, impedance, FEM, equivalent circuits) and how to reduce it, passively (kerfs, damping fillers, polymer walls, phononic crystals) and actively (corrective voltages, waveform shaping, LMS filtering). There is no fabrication recipe. Its use for us is as a checklist and a pointer to the primary papers.

## Build intel
- **Mechanisms:** in bulk PZT arrays, mechanical coupling through the substrate/shared structures dominates. Electrical coupling via parasitic capacitance in packaging and interconnects is secondary. Acoustic coupling matters mostly for PMUT cavities (§3.3, Table 1, Fig. 1). The electrical boundary condition of passive neighbours (open vs short circuit) changes the coupling, so terminate idle elements deliberately (§3.3, citing Bybi [62]).
- **Kerfs (bulk PZT standard):** deeper kerfs that cut into the interfacial layer improve both acoustic and dielectric isolation. Kerfs shift resonance and add stress (§5.1.2, [112–114]). Kerf-dimension tuning on a PZT/epoxy linear array gave −24.1 dB (Cheng et al. [17], §5.1.4, Table 5).
- **Fillers and damping:** lossy fillers cut parasitic modes but cost sensitivity. The isolation-vs-sensitivity trade-off in the filler is flagged as the main open problem (§2.1, §6). Tungsten-loaded damping composites are cited for impedance-matched absorption (§5.1.3, [118]). SU8-epoxy filler + layers on PZ27 show the same trade-off (Reskal et al. [4], Table 5).
- **Geometry:** for polymer walls and pillars, shape, width and depth matter more than material (§5.1.4, [15,96]). Pseudo-random or oblique pillar layouts in 1–3 composites reduce periodic spurious modes (Table 5: Démoré [150], Yang [16]).
- **Interconnect:** **ground traces between signal lines on a flex** reduce electrical crosstalk (Guo et al. [154], Table 5). Slotted microstrip lines with resistors suppress EM coupling (Wu [153], Table 5). *Inference*: route a ground trace between every pair of signal traces on DIY flex/PCB interconnects.
- **Active methods (numbers as reported):** transfer-matrix inverse excitation 9–25 dB. Programmable waveforms 20–25.5 dB (CMUT). Corrective voltages on neighbours: 15 dB simulated, **6–10 dB measured on PZT27 prototypes in CW**, up to 30 dB transient in FEM on a 17-element array. LMS adaptive filtering removes 88.9–98.5 % of crosstalk noise. Negative-capacitance and dynamic L-type matching are also covered (§5.2, Table 4).
- **Measurement:** direct neighbour voltage/decay, laser Doppler interferometry (precise but costly and environment-sensitive), electrical impedance (parasitic resonances), directivity distortion at large steering angles (§4.1–4.5, Table 2). Metrics listed: parasitic-signal decay rate, normalised inter-element impedance, directivity distortion, guided-wave propagation, neighbour amplitude ratio, parasitic resonance levels (§4.5).
- **Other numbers quoted:** aerogel coating 31.5 % crosstalk improvement at 7.5 MHz (CMUT). Phononic crystals up to 40 dB (flow meters). Sol-gel sprayed flexible transducers down to "45.8 dB" between neighbours. PMUT grooves/misalignment reduce coupling 44.5 % → 14.8 % (§5.1.4–5.1.5). Units vary between % and dB across the review and are not always comparable.

## Measured performance
| quantity | value | locator |
|---|---|---|
| (review, no own measurements) | — | — |
| PZT/epoxy linear, kerf optimised | −24.1 dB | §5.1.4, Table 5 [17] |
| corrective voltages, PZT27 experiment | 6–10 dB reduction | §5.2.3, Table 4 [100] |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZ27 ceramic | Ferroperm (Meggitt) (supplier is *inference*) | bulk arrays in cited crosstalk studies | not reported | Table 5 [24, 101] |
| epoxy-adhesive | SU8-epoxy filler | not reported | kerf filler, isolation vs sensitivity trade-off | not reported | Table 5 [4] |
| backing | tungsten-loaded damping composite | not reported | absorber to cut internal reverberation | not reported | §5.1.3 [118] |
| other | nanoporous silica aerogel + diisocyanate coating | not reported | CMUT interface-wave suppression | 31.5 % at 7.5 MHz | §5.1.4 [54] |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — With only 4 channels, electrical crosstalk in our cables and PCB and the termination of idle elements will matter as much as mechanical coupling. Use guard/ground traces between signal lines, keep the STHV748's idle outputs in a defined (clamped/grounded) state, and measure neighbour pickup by driving one element at ±90 V and reading the others through the AD8334. Corrective-voltage cancellation (6–10 dB measured) is in principle implementable on our FPGA with per-channel delayed, scaled bursts, but the STHV748 outputs fixed levels, not arbitrary amplitudes. Only timing or pulse-width shaping is available, so expect limited benefit.

## Gaps / not reported
No original data, recipes, filler Z/attenuation values or kerf-depth vs crosstalk curves. Primary sources must be fetched for numbers: Cheng [17], Bybi [100, 101], Reskal [4], Guo [154].
