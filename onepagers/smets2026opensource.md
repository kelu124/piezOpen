# smets2026opensource — Open-source 10 mm, 1.5 g, 450 kHz Thorlabs-parts transducer for rodent TUS

**Source:** C. Smets, R. Pieters, J.-J. Sun, M. Mc Laughlin, 2026, *Brain Stimulation* 19:103087 (letter, CC BY), doi:10.1016/j.brs.2026.103087 · PDF `data/articles/smets2026opensource.pdf` (not in git)
**Type:** single element (focused by a concave end cup) · **Band:** 400–450 kHz · **DIY relevance:** ★☆☆

## In one sentence
A tiny head-mountable neuromodulation transducer assembled entirely from catalogue parts — Thorlabs PA25FEW piezo, Thorlabs PKFCUP concave end cup as front face, Thorlabs TS10 vacuum epoxy as backing, in an Elegoo resin-printed housing — giving 2.43 MPa at 2 Vpp drive (through an RF amp); out of our 1–10 MHz band, but a neat all-off-the-shelf assembly pattern.

## Build intel
- **Piezo:** Thorlabs PA25FEW piezoelectric element (dimensions/material not given in the letter; details in the supplement) (p. 1, Fig. 1B).
- **Lens / focusing:** concave end cup (Thorlabs PKFCUP) at the front, coupled to the piezo with a **thin layer of vacuum epoxy** (TS10) (p. 1, Fig. 1B caption). Focus 0.29 mm from the transducer surface at 500 mVpp (p. 1) — i.e. essentially a near-surface focal spot.
- **Backing:** Thorlabs TS10 vacuum epoxy applied to the rear of the element (p. 1, Fig. 1B). Thickness, Z, attenuation not reported.
- **Housing & sealing:** custom SLA/resin 3D-printed housing (Elegoo ABS-Like 3.0 photopolymer resin) with external thread for a headplate and a top lid for handling; 10 mm OD, 8 mm height without lid, 1.5 g (p. 1, Fig. 1A). Design files and step-by-step build are in the supplementary material (Suppl. Method 1), not in this PDF.
- **Electrical:** driven by an RS-Components RSDG-2082X waveform generator + ENI 240L RF power amplifier (p. 1); input voltages quoted are generator-side Vpp. Impedance, C0, tuning not reported.
- **Process tips & pitfalls:** optimum drive found at 400 kHz from a frequency sweep; 450 kHz used for a tighter focus "within the effective bandwidth" (p. 1, Fig. 1C). Hydrophone preamp saturated above 2.43 MPa (Fig. 1D caption). Cost 95–125 € per unit (p. 1).

## Measured performance
| quantity | value | locator |
|---|---|---|
| optimal drive frequency | 400 kHz (450 kHz used) | p. 1, Fig. 1C |
| −6 dB bandwidth | not reported | — |
| peak pressure | 2.43 MPa at 2 Vpp generator input (450 kHz); 1.09 MPa at 500 mVpp | p. 1, Fig. 1D |
| focal FWHM (x, y, z) | 3.29, 3.24, 4.45 mm (k-Wave disc model: 3.20, 3.20, 4.30 mm) | p. 1, Fig. 1E–F |
| skull transmission loss | 71.6 % peak-pressure reduction (65.6 % distance-corrected) | p. 1 |
| mass / size / cost | 1.5 g, 10 mm OD × 8 mm, 95–125 € | p. 1, Fig. 1A |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | piezoelectric element | Thorlabs PA25FEW | active element | resonance ≈ 400 kHz in assembly (Fig. 1C) | p. 1, Fig. 1B |
| lens | concave end cup | Thorlabs PKFCUP | front face / focusing | not reported | p. 1, Fig. 1B |
| epoxy-adhesive | vacuum epoxy | Thorlabs TS10 | bonds end cup to piezo (thin layer) | not reported | Fig. 1B caption |
| backing | vacuum epoxy | Thorlabs TS10 | rear backing layer | not reported | p. 1, Fig. 1B |
| housing-3dprint | ABS-like photopolymer resin | Elegoo ABS-Like 3.0 | threaded housing + lid | not reported | p. 1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Not a good match: this is a 400–450 kHz continuous-burst therapy device (400-cycle, 0.8 ms bursts driven by a linear RF amplifier), whereas the STHV748 is a short-pulse imaging pulser and our AFE/ADC chain targets 1–10 MHz. Useful only as an assembly pattern (catalogue piezo + catalogue metal cup + vacuum epoxy in a resin-printed threaded shell); scaling it to MHz would need a thinner/higher-frequency Thorlabs element and a lossy (W-loaded) backing instead of plain epoxy.

## Gaps / not reported
Piezo dimensions and material, end-cup radius/material, epoxy thicknesses, backing properties, electrical impedance, bandwidth, pulse-echo behaviour — all deferred to the online supplement (not in this PDF).
