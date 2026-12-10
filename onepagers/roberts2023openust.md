# roberts2023openust — open-UST: 256-element open-source ring array

**Source:** Roberts, Martin, Brown, Cox, Treeby, 2023, *IEEE TUFFC* (preprint arXiv:2302.10114), doi:10.1109/TUFFC.2023.3280635 · PDF `data/articles/roberts2023openust.pdf` (not in git)
**Type:** array · **Band:** ~1.2 MHz (response to ~3 MHz) · **DIY relevance:** ★★★

## In one sentence
A 256-element, 220 mm ring array (16 linear modules × 16 elements) built from off-the-shelf 1×1×10 mm PZT bars with a 3D printer (PLA + water-soluble PVA moulds), a vacuum chamber and hand tools. No dicing saw is used, the materials cost £2k, and the elements match each other to within about 10 %.

## Build intel
- **Piezo:** individual PZT 850 bars, 1 × 1 × 10 mm, APC International Item 689. Zp = 31.5 MRayl, N_T = 2040 m/s, N_L = 1500 m/s (§2.2). They used separate bars because "users are unlikely to have access to a dicing saw". The 1 mm thickness was chosen only because it was available. With w/t ≈ 1 the lateral and thickness modes couple, and the in-air spectrum shows several resonances from 1.22 to 2.86 MHz instead of the predicted 2 MHz thickness and 1.5 MHz lateral (§2.2, Fig. 3).
- **Element sizing:** 1 mm width gives a minimum opening angle of 54° at 2 MHz (k-Wave sim, Fig. 2A). The 10 mm elevation height (off-the-shelf) gives weak elevation focusing and is optimal for 1.34–1.58 MHz, so no lens is needed (§2.2, Fig. 2B). The 2.54 mm pitch was chosen to match PCB connector pitch (§2.1, Table 1).
- **Electrodes & wiring:** conductive-epoxy fillets from each electrode to a PCB pad. The paper credits this for zero defective channels out of 128 (§3.1, Fig. 4). Product names are in the project docs: MG Chemicals 8331 silver epoxy thinned 0.1 g acetone per 1 g, 2-layer FR4 PCB, 3M 3659 ribbon cable (literature/roberts2023openust.md; not in the paper).
- **Backing:** tungsten powder + Araldite Standard, **80.8 wt % W**, cast as one 24 mm-thick block behind all elements, with a scattering (wedge) structure on the rear face. This ratio came from prototyping: impedance high enough to damp, absorption high enough to push reverberation below the noise floor (§2.3, Fig. 4H-I).
- **Matching layer:** W + Araldite Standard, **86.7 wt % W** → c = 1317 m/s, Z = 6.67 MRayl (target √(31.5·1.5) = 6.87). Tuned deliberately to **2 MHz**, above the 1.22 MHz resonance, to lift the high frequencies. λ/4 = 165 µm, achieved **174 ± 13.6 µm (N = 128)**. Deposited by blade coating, then compressed between glass plates (§2.3, Fig. 4B-D). Araldite was chosen because its viscosity is high enough to stop tungsten settling (§2.3).
- **Front coating:** 400 µm Aptflex F7 polyurethane (Precision Acoustics, Z = 1.5 MRayl) for electrical insulation and waterproofing (§2.3).
- **Housing:** 3D-printed PLA body. PVA sacrificial moulds are used for the matching layer, element alignment and backing, then dissolved in water (§2.3, Fig. 4).
- **Electrical:** in water, abs Z = 1114 ± 121 Ω and phase −8.6 ± 5.0° at 1.23 MHz (Table 2). The small phase means weak damping because the kerfs are water- or PU-filled and give no lateral damping (§3.1). Drive: 1-cycle, 1.4045 MHz, **80 V tri-state** pulse; an 80 ns pulse was used for impulse-response measurements (§3.2–3.3).
- **Process tips & pitfalls:** measure abs Z after the backing is cast so bad modules can be thrown out early (§3.1). Matching layers took about 2 of the 4 person-months; leaving them out only reduces SNR above 1.4 MHz (§3.2). KLM was not used because material data were not available (§2.3). Receive crosstalk comes from capacitive coupling in the bundled ribbon cable; microcoax or shielded pairs would fix it at higher cost (§3.8).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 1.22 MHz (Tx impulse); 1.21 MHz (Tx-Rx) | Table 2 |
| −6 dB bandwidth | 53 % Tx (967 kHz–1.67 MHz); 29 % Tx-Rx | Table 2 |
| −12 dB bandwidth | 175 % Tx; 54 % Tx-Rx | Table 2 |
| without matching layer | −6 dB 39 %, −12 dB 70 %; 4.7 % less amplitude at 1.22 MHz | §3.2, Table 2 |
| SNR (on-axis, ring) | 61.2 ± 1.2 dB | Table 2 |
| receive crosstalk | −37.1 ± 6.0 dB | Table 2, §3.8 |
| elevation beamwidth / lateral opening angle | 16.3 mm / 55.4° | Table 2 |
| beam skew (elev / lat) | 0.46° / 1.17° | Table 2 |
| arrival-time std (position error) | 0.07 µs (≈104 µm) | §3.6 |
| cost / time | £2k (PZT £906, filament £140, other £954) / 4 person-months | §2.3 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT 850 bars 1×1×10 mm | APC International, Item 689 | array element | Zp 31.5 MRayl, N_T 2040 m/s, N_L 1500 m/s | §2.2 |
| filler-powder | tungsten powder | not reported | filler for backing and matching | — | §2.3 |
| epoxy-adhesive | Araldite Standard epoxy | Huntsman Advanced Materials | matrix for W composites | high viscosity prevents settling | §2.3 |
| matching | W/Araldite 86.7 wt % | in-lab mix | λ/4 matching at 2 MHz | c 1317 m/s, Z 6.67 MRayl, 174 ± 13.6 µm | §2.3 |
| backing | W/Araldite 80.8 wt % | in-lab mix | common backing, 24 mm, scattering rear face | Z not reported | §2.3 |
| silicone-encapsulant | Aptflex F7 polyurethane | Precision Acoustics | 400 µm front coating, insulation | Z 1.5 MRayl | §2.3 |
| conductive | silver conductive epoxy | MG Chemicals 8331 (project docs) | electrode-to-PCB fillet | thinned 0.1 g acetone/g | §3.1; docs |
| housing-3dprint | PLA and water-soluble PVA | FDM filament | body and sacrificial moulds | PVA dissolves in water | §1.1, §2.3 |
| cable-connector | screened ribbon cable | 3M 3659 (project docs) | module interconnect | source of −37 dB crosstalk | §3.8; docs |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — An 80 V tri-state pulse is exactly what an STHV748 delivers, so drive is direct. Elements are about 1.1 kΩ at resonance, high compared with a 50–200 Ω AFE input. A shunt or series inductor per channel, as the open-UST plug PCB provides (docs), plus a T/R limiter before the AD8334 LNA, would recover sensitivity. Our 4 channels can address 4 elements at a time, or a module through a mux. The method is proven only at about 1.2 MHz. At 3–5 MHz the bars must be 0.4–0.6 mm thick and narrower, and the λ/4 layer becomes 50–100 µm, which pushes blade coating to its limit.

## Gaps / not reported
Backing Z and attenuation; element C0; curing schedules; tungsten grade and particle size (these are in the docs site, not in the paper); insertion loss and absolute sensitivity; no KLM model.
