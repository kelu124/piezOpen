# randad2018renal — Rapid-prototyped BWL transducers with 3D-printed holographic lenses (MSc thesis)

**Source:** Randad, 2018, *MSc thesis, Mechanical Engineering, University of Washington* (adv. Bailey, Maxwell), doi not reported · PDF `data/articles/randad2018renal.pdf` (not in git)
**Type:** single element / sectored annulus (therapy) · **Band:** 0.3–0.4 MHz · **DIY relevance:** ★★☆

## In one sentence
Kim-et-al.-style rapid-prototyped focused transducer: flat PZ36/PZT4 plates, epoxy–Al2O3 λ/4 matching layer, foam backing, and a 3D-printed VeroClear lens (ellipsoidal or holographic via iterative angular spectrum) clamped on top — far below our band, but the lens/matching/housing workflow and power-handling data transfer directly.

## Build intel
- **Piezo:** PZ36 porous HIFU ceramic (Meggitt), c 2874 m/s, ρ 6269 kg/m³, Z 18 MRayl; test squares 25 × 25 mm, 3.62 mm thick, 400 kHz (§4.2); 25 × 25 × 4.2 mm in §7.1.1 (thickness inconsistent between chapters). Bought as 70 mm square plates, diced into 4 annular sectors (ID 40, OD 80 mm) (§7.1.1, Table 3). PZT4 (c 4390 m/s, ρ 7550) for the plane lens-test transducer (§5.3.1, Table 2).
- **Number of sectors chosen by impedance:** split the annulus so each matched element lands at 10–20 Ω for the amplifier (3/4/6 sectors → 9.0/12.4/19.3 Ω); 4 chosen to lose less area to supports (0.8 cm² per sector) (§7.1.1, Table 3).
- **Electrodes & wiring:** soldered wires; failure mode without matching layer = wire detachment and cracks starting at solder spots — concentrated solder stresses the ceramic (§4.3–4.4). Solder type/temperature not reported.
- **Backing:** low-density rigid polyurethane foam (≈ air backing) (§3.2, §7.1.3).
- **Matching layer:** Souquet formula Zm = (2·Z1·Z2²)^(1/3) → 7 MRayl between PZ36 (18) and lens (3) (§3.3c Eq. 16, §7.1.2). Pro-Set INF-114 epoxy + INF-112 hardener (Gougeon) loaded with white Al2O3 grit #600: 73 wt% (c 3043 m/s) too viscous to spread → 70 wt% gives Z 6.8 MRayl, c 2965 m/s; λ/4 at 350 kHz = 2.12 mm, built 2.2 mm (tolerance ±λ/30 keeps loss < 3 dB) (§3.2, §3.3c, §7.1.2). W powder named as alternative filler (§3.2).
- **Lens / focusing:** SLA/PolyJet 3D-printed lens, Accura 60 (3D Systems) or VeroClear (Stratasys, c 2560 m/s, Z 3 MRayl, ρ 1200) on an Objet30 Pro (§3.2, §5.3.1, Table 2). Thin lens: d = rc/(1 − nr); aberration-free ellipsoid with eccentricity = nr, axes d(1+nr) and d√(1−nr²) (§3.3a Eq. 3). Fresnel step h = 1/(N·f·(1/cmed − 1/clens)), efficiency [sin(π/N)/(π/N)]² (Eq. 4–6). Holographic lens: IASA in MATLAB, 0.2 mm grid 4× aperture, ≤200 iterations, thickness matrix → STL (McDonald script), add 3–5 mm base, NaN outside aperture, 1 mm zero-thickness rim for Meshmixer solidification (§5.3.2–5.3.3).
- **Housing & sealing:** 3D-printed housing with minimal-contact supports for each sector; matching paste spread on PZT, lens clamped on top — housing/lens geometry fixes the 2.2 mm layer, vents let excess escape; joints sealed with high-dielectric RTV silicone; 24 h cure (§7.1.3, Fig. 7.1). Central 40 mm hole for a GE M5Sc imaging probe (§7).
- **Electrical:** element + lens + matching layer: 364 Ω, −71.4° at 350 kHz (25 mm sq.) (§7.1.1). L-section step-down networks per element → 10 Ω (measured 9–11 Ω, ±12°) (§7.1.4, Fig. 7.2). Rule: A·Zin ≈ const for same backing/load (Eq. 12). Analyzer: Array Solutions AIM 4300. Test wiring inductance shifts the match — re-check without leads (Fig. 7.2).
- **Process tips & pitfalls:** a matching layer + clamped lens mechanically protects the ceramic: bare PZ36 failed > 1000 Vpp, with ML + lens no damage up to 3200 Vpp (§4.3–4.4). Heating at PRF > 20 Hz → reduce PRF; efficiency 64 % at 480 V → 47 % at 2917 V (Fig. 4.3). Note Eq. 11 text says "quarter wavelength" but formula is f = c/(2t) (half-wave) — thesis inconsistency.

## Measured performance
| quantity | value | locator |
|---|---|---|
| operating frequency | 335–350 kHz | §4.2, §7 |
| −6 dB bandwidth | not reported | — |
| max surface pressure, bare PZ36 | 0.47 ± 0.08 MPa at ~800 Vpp (fails > 1000 V) | §4.3 |
| max surface pressure, with ML + lens | 1.47 ± 0.02 MPa at 2750–2900 Vpp | §4.3 |
| focal pressure (4-sector, 84 mm focus) | +7.15 / −4.9 MPa at 2630 Vpp on element (388 Vpp into network) | §7.1.5, Fig. 7.4 |
| −6 dB focal width | ~11 mm (sim 12 mm) | §7.1.5, Fig. 7.3 |
| IASA lens vs ellipsoidal lens focal width | 7.8 mm vs 7.9 mm (sim 6.8 mm), 335 kHz, d 90 mm | §5.4.1 |
| electro-acoustic efficiency | 64 % → 47 % | Fig. 4.3 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZ36 porous PZT | Meggitt (Kvistgaard) | HIFU element | c 2874 m/s, ρ 6269, Z 18 MRayl, 3.62–4.2 mm, ~350–400 kHz | §4.2, §7.1.1 |
| piezo | PZT4 | not reported | plane test transducer | c 4390 m/s, ρ 7550 | §5.3.1, Table 2 |
| matching | Pro-Set INF-114/INF-112 epoxy + 70 wt% white Al2O3 #600 | Gougeon Brothers | λ/4 matching layer | Z 6.8 MRayl, c 2965 m/s, 2.2 mm at 350 kHz | §3.2, §7.1.2 |
| filler-powder | white aluminium oxide grit #600 | not reported | matching-layer filler | 73 wt% too viscous, 70 wt% used | §7.1.2 |
| filler-powder | tungsten powder | not reported | alternative matching filler | not characterised | §3.2 |
| lens | VeroClear | Stratasys (Objet30 Pro) | 3D-printed lens/hologram | c 2560 m/s, Z 3 MRayl, ρ 1200 | §3.2, Table 2 |
| lens | Accura 60 | 3D Systems | alternative printed lens | not reported | §3.2 |
| backing | rigid low-density polyurethane foam | not reported | air-like backing | not reported | §3.2, §7.1.3 |
| silicone-encapsulant | RTV silicone, high dielectric constant | not reported | seal joints | 24 h cure | §7.1.3 |
| housing-3dprint | 3D-printed housing (SLA) | not reported | holds sectors, sets ML thickness | 10–100 µm SLA resolution | §3.2, §7.1.3 |
| other | silicone absorber + lab balance | Sartorius ENTRIS6231 | radiation-force power measurement | — | §4.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The transducer itself (350 kHz, kV drive, 10 Ω matched) is out of scope for the STHV748/AD8334. What transfers: printed VeroClear/Accura lenses (c ≈ 2560 m/s > water, so a focusing lens is concave, unlike a slow silicone lens), the clamp-to-thickness matching-layer trick, Souquet Zm formula, and the impedance-by-area sectoring rule to bring elements to ~50 Ω for our pulser. At 1–10 MHz the printed-lens attenuation (not reported here) will dominate — check before scaling.

## Gaps / not reported
Bandwidth, pulse-echo response, VeroClear attenuation, Al2O3 grain/epoxy mixing and degassing procedure, solder details, PZ36 poling/Curie data, sector dicing method.
