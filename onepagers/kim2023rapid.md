# kim2023rapid — Rapid-prototyped sub-MHz transducer with matching layer moulded in a 3D-printed housing

**Source:** Kim, Menichella, Lee, Dayton, Pinton, 2023, *Sensors* 23(1):313, doi:10.3390/s23010313 (CC BY) · PDF `data/articles/kim2023rapid.pdf` (not in git)
**Type:** single element (flat, square) · **Band:** 590 kHz · **DIY relevance:** ★★★

## In one sentence
A 21 × 21 × 3.5 mm PZT-5A plate is wired with copper-shim electrodes, glued into an FDM-printed PLA housing whose front cavity *is the mould* for a pressed λ/4 alumina-epoxy matching layer (and the rear cavity for an optional W-epoxy backing) — a full transducer in < 26 h with no lapping or bonding of separate layers.

## Build intel
- **Piezo:** PZT-5A plate SM411 (STEMiNC), 3.5 ± 0.05 mm, 590 kHz thickness mode, diced to 21 × 21 mm on a CH75 diamond saw (Top Tech) (§2.2, Table 1). Aspect ratio < 10 → lateral-mode coupling suspected for bandwidth and beam deviations (§3.3–3.4).
- **Electrodes & wiring:** 25.4 µm copper shim (ASTM B152, McMaster) bonded on both faces with J-B Weld ClearWeld fast epoxy (~1 h); 20 cm of 50 Ω micro-coax (30 AWG, Temp-Flex 50CX-41) soldered to the shims, not the ceramic; wired PZT bonded into the housing with ClearWeld (§2.2, Fig. 2). 100 µm PTFE tape used as electrical insulation; capacitance check 2.6–2.9 nF with a multimeter confirms wiring/insulation (§3.2).
- **Matching layer:** Epo-tek 301 + 25 vol% alumina (0.3 µm, Pace Technologies); centrifuge 2000 rpm × 3 min to de-gas; ~0.6 mL into the front cavity; press with a flat silicone-coated (hydrophobic, non-sticking) block under a 500 g weight; excess escapes through edge overflow channels; cure ~16 h RT; trim overflow on the saw (§2.2). c 2750 m/s, Z 4.8 MRayl, α 5.3 dB/cm/MHz; λ/4 = 1.16 mm at 590 kHz; cavity depth = PZT thickness + λ/4 = 4.66 mm (Table 1, §2.2).
- **Backing (type B):** FGCI Superclear high-viscosity epoxy + 11 vol% tungsten 10–20 µm (Inframat 74MR-0006), moulded the same way in the rear cavity, 32 mm thick; Z 5.7 MRayl, c 1900 m/s, α 25 dB/cm/MHz (Table 1, §2.2). Type A: air backing.
- **Housing & sealing:** PLA on Ender 3 Pro, 100 µm layers, 0.8 mm walls, 0.4 mm top/bottom, 25 % infill, 50 mm/s, 200 °C nozzle / 50 °C bed, 8–12 g, 90–120 min per housing; rear cap; gaps sealed with DOWSIL 732 RTV (§2.2).
- **Electrical:** C0 2.6–2.9 nF; ε/ε0 850, kt 0.45 (Table 1, §3.2). No tuning network reported. Linear up to 250 Vpp; sensitivity drops slightly above (§3.4, Fig. 8). Ceiling: PZT-5A depoling ~700 Vpp/mm AC (≈ 2.4 kVpp for 3.5 mm), PTFE 59 kV/mm (§3.4).
- **Process tips & pitfalls:** epoxy is hydrophilic — the press block must be hydrophobic or it bonds (§2.2). No visible bubbles/dents after centrifuging (§3.2). Three type-A units: PE amplitude 226 ± 5 mV, FBW 25.3 ± 1.3 % → good repeatability (§3.3). Measured FBW below KLM prediction (31 %) — lateral-mode coupling and 3rd harmonic not in KLM (§3.3).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 590 kHz (design) | §2.1, Table 1 |
| −6 dB bandwidth | type A 25.3 ± 1.3 % (KLM 31 %), type B 43.3 % (KLM 44 %) | §3.3, Fig. 5 |
| pulse-echo amplitude | A 226 ± 5 mV, B 122 mV (A = 1.85×) | §3.3 |
| transmit sensitivity at 72 mm (29λ) | A 3.3 kPa/Vpp, B 2.1 kPa/Vpp (to 250 Vpp) | §3.4, Fig. 8 |
| PNP at 134.1 Vpp | A 455 kPa, B 299 kPa | §3.4, Fig. 7 |
| ring-down | −12 dB < 4.4 µs (< 2.6 cycles); 95 % of peak by 3 cycles | §3.4 |
| −3 dB focal zone / lateral width | 8λ–38λ axial (sim 12.9λ–42.7λ), 10.2 mm (4λ) lateral | §3.4, Fig. 6 |
| > 1 MPa | 11.1λ–27.7λ at 335 Vpp | §3.4 |
| build time | < 26 h | Abstract |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5A plate SM411 | STEMiNC | active element | 21 × 21 × 3.5 mm, Z 31.2 MRayl, c 4000 m/s, kt 0.45, ε 850 | Table 1, §2.2 |
| conductive | copper shim 25.4 µm (ASTM B152) | McMaster-Carr | electrodes / solder tabs | — | §2.2 |
| epoxy-adhesive | ClearWeld fast epoxy | J-B Weld | shim-to-PZT and PZT-to-housing bond | ~1 h cure | §2.2 |
| matching | Epo-tek 301 + 25 vol% alumina 0.3 µm | Epoxy Technology + Pace Technologies | λ/4 matching layer, moulded in place | Z 4.8 MRayl, c 2750 m/s, 5.3 dB/cm/MHz, 1.16 mm | Table 1, §2.2 |
| filler-powder | alumina 0.3 µm | Pace Technologies | matching filler | 25 vol% | §2.2 |
| backing | FGCI Superclear epoxy + 11 vol% W | FGCI + Inframat | heavy backing (type B) | Z 5.7 MRayl, c 1900 m/s, 25 dB/cm/MHz, 32 mm | Table 1, §2.2 |
| filler-powder | tungsten 10–20 µm, 74MR-0006 | Inframat Advanced Materials | backing filler | 11 vol% | §2.2 |
| housing-3dprint | PLA housing + rear cap (mould) | Ender 3 Pro FDM | housing and matching-layer mould | 100 µm layers, 25 % infill | §2.2 |
| silicone-encapsulant | DOWSIL 732 RTV | Dow | seal gaps | — | §2.2 |
| other | PTFE tape 100 µm | not reported | electrical insulation | 59 kV/mm breakdown | §3.2, §3.4 |
| cable-connector | 50 Ω micro-coax 30 AWG, 50CX-41 | Temp-Flex (Molex) | signal lead, 20 cm | — | §2.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — At 590 kHz and 2.6–2.9 nF the element is ~100 Ω reactive, an easy load; ±90 V (180 Vpp) stays in the linear range, giving ~0.6 MPa (type A). For our 1–10 MHz band the method carries over but λ/4 shrinks (e.g. 0.23 mm at 3 MHz), so FDM 100 µm layers are too coarse: set cavity depth with shim spacers or an SLA print, and dice a thinner plate. Type B (43 % FBW) is the better receive element for the AD8334; type A for transmit-only.

## Gaps / not reported
Electrical impedance spectrum, insertion loss, receive sensitivity in absolute terms, matching-layer thickness actually achieved, exactly where the PTFE tape sits (see Fig. 2), focusing (flat only).
