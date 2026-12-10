# angerer2022single — Single-PZT-fibre USCT arrays (TAS III): acoustic characterisation and FE model fit

**Source:** Angerer, Zapf, Gebhardt, Ruiter, 2022, *IEEE International Ultrasonics Symposium (IUS) 2022*, doi:10.1109/ius54386.2022.9958428 · PDF `data/articles/angerer2022single.pdf` (not in git)
**Type:** array (sparse, 18 single-fibre elements) · **Band:** fc 2.6 MHz, usable 0.5–6 MHz · **DIY relevance:** ★★☆

## In one sentence
Measured water performance of KIT's 18-fibre piezocomposite disc arrays (TAS III, >280 built, >95 % functional): fc 2.6 MHz, 134 % −10 dB fractional bandwidth, 43° opening angle, 18.6 Pa/V — showing how far a small PZT-fibre + TMM4 + PU–W stack gets, and that FE models need fitted constants and measured damping to agree.

## Build intel
- **Piezo:** composite disc with 18 PZT fibres, 600 µm thick × 460 µm diameter (low thickness/diameter ratio chosen for frequency and opening angle), pseudo-random "arrange-and-fill", filler EpoTek 301-2; piezo constants from CeramTec Sonox P505 datasheet (§I-A, ref. [14]).
- **Matching layer(s):** single Rogers TMM4 layer on the front; thickness not reported here (§I-A, Fig. 1).
- **Backing:** PU–tungsten composite, **ratio 1:2** (cites [9]), in a 4.3 mm thick PCB (§I-A). *Note: angerer2020singlefibre gives 1:2.5 by weight for the previous build.*
- **Housing & sealing:** plastic housing (Fig. 1); details not reported.
- **Array specifics:** 128 TAS per system = 2304 transducers; batches of 16 TAS with automated printing and pick-and-place; >280 arrays, >95 % fully functional (§I-A).
- **Electrical:** not reported here; receive electronics 4.6 MHz bandwidth at 54 dB gain, HV transceiver ASICs (ref. [12]) (§I-B).
- **Process tips & pitfalls:** second peak fp ≈ 4.5 MHz is the fibre's planar (radial) resonance and extends the bandwidth (§I-B, Fig. 4). FE model (COMSOL 5.6, 2D axisymmetric) with datasheet values was off by >10 % on every metric (fc −23 %); fixed by reducing kp, k15, d33 by 5 %, raising d15 6 %, lowering piezo density, +20 % composite Young's modulus, fitting sE33/sE11, and adding measured frequency-dependent loss factors of the passive materials (§I-D, Table II).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency fc | 2.6 ± 0.2 MHz (goal 2.5) | Table I |
| −10 dB fractional bandwidth | 134.3 ± 17.7 % (goal 180) | Table I |
| −10 dB opening angle | 42.8 ± 0.8° (goal 60) | Table I |
| planar resonance fp | 4.5 MHz | Table II |
| peak transmit sensitivity Sc | 18.6 Pa/V at 10 cm | Table II |
| sample size / setup | 54 transducers, Onda HNC-0400 hydrophone, 10 cm | §I-B |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT fibres | CeramTec Sonox P505 (fibres via Fraunhofer IKTS) | 18 active elements | 600 µm thick, 460 µm Ø | §I-A |
| epoxy-adhesive | epoxy filler | Epoxy Technology EpoTek 301-2 | composite matrix | not reported | §I-A |
| matching | ceramic-filled laminate | Rogers TMM4 | single front matching layer | thickness not reported | §I-A |
| backing | PU + tungsten powder | not reported | backing in PCB cavities | ratio 1:2 | §I-A |
| housing-3dprint | plastic housing | not reported | array housing | not reported | Fig. 1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Band (0.5–6 MHz) fits our AD9633/AD8334 chain well. 18.6 Pa/V means ±90 V gives only ~1.7 kPa at 10 cm per element; with element capacitance of a few pF (see angerer2020singlefibre, ~7 pF) the receive side needs a high-impedance preamp before the AD8334 — KIT use dedicated HV transceiver ASICs. Useful as a benchmark for what a tiny unfocused element delivers, not as a design to copy.

## Gaps / not reported
Matching-layer and backing thicknesses; tungsten grade; electrical impedance; pulse-echo/insertion loss; drive waveform used for the Pa/V figure.
