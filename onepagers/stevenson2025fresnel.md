# stevenson2025fresnel — Miniature FUS transducer: flat Ferroperm disc + mSLA-printed Fresnel lens

**Source:** Stevenson & Lucas, 2025, *Ultrasonics* 149:107587, doi:10.1016/j.ultras.2025.107587 (CC BY) · PDF `data/articles/stevenson2025fresnel.pdf` (not in git)
**Type:** single element (focused via printed Fresnel lens, therapy) · **Band:** 1.5 MHz (steerable 1–2 MHz) · **DIY relevance:** ★★★

## In one sentence
A flat Ø 25 mm Ferroperm disc is CA-glued behind a Fresnel lens printed on a hobby mSLA printer (Elegoo Mars 2 Pro) in Liqcreate StrongX resin, backed with microballoon-epoxy, transformer-matched to 50 Ω — a fully consumer-grade route to an f/1 focused transducer, with measured attenuation for three printer resins.

## Build intel
- **Piezo:** CTS Ferroperm discs Ø 25 mm, four materials built ×3 each: PZ29 (soft), PZ54 (HIFU), PZ37 (porous, low Z), PZ12 (lead-free) (§2.4, Table 3). As-received resonance < 1 MHz → **lapped** to 1.5 MHz, tracking thickness resonance on an impedance analyser with temporary silver paint electrodes (§2.4).
- **Electrodes & wiring:** permanent electrodes of 3-part silver ink (Creative Materials 118-09) spin-coated to 5 µm, cured 75 °C for 5 h; wires attached with MG Chemicals 8330S two-part silver epoxy (§2.4).
- **Backing:** "air" backing approximated by epoxy + 50 vol% 3M K-Series glass microballoons filling the rear cavity (§2.4, Fig. 4).
- **Matching layer(s):** none; disc bonded directly to lens substrate.
- **Lens / focusing:** Fresnel lens rk = [(z0 + kλ/N)² − z0²]^0.5, step height hk = 1/(N·f·(1/v1 − 1/v2)) (Eq. 1–2); Ø 25 mm, f/1, N = 20 phase steps, 1.5 MHz (§2.1, §2.3). Lens substrate 0.5 mm chosen by FEA: thinner = less loss, but standing-wave dip at 1.3 mm; 0.5 mm keeps rigidity (§2.1, Fig. 2). Resin choice: StrongX has ~3–4× lower attenuation than ABS-like/Lodour resins thanks to high cross-linking (§2.2, Table 1).
- **Disc-to-lens bond:** low-viscosity fast cyanoacrylate (RS Components) → thin stiff bondline (§2.4).
- **Housing & sealing:** StrongX mSLA housing printed as two half-cylinders with guide pins, joined with epoxy; sealed with Ablestik epoxy (Hitek); threaded rear for a daVinci EndoWrist (§2.4, Fig. 4).
- **Resin characterisation method:** 6 printed discs per resin at 5/7.5/10/12.5 mm, pulse-echo with JSR DPR300 and Olympus 0.5/1/2.25/5 MHz probes, attenuation relative to 5 mm baseline (§2.2).
- **Electrical:** series-resonance abs Z 2–12 Ω before matching; E&I amplifier (50 Ω). Transformer matching N1/N2 = √(Z1/Z2) (Eq. 5); total transformer wire length tuned (turns ratio kept) to set resonance to 1.5 MHz (§2.4, Fig. 6). PZ12 devices: −50° phase at resonance, insensitive to transformer inductance → abs Z at 1.5 MHz tuned to 50 Ω instead; an L-C network suggested for lead-free (§2.4).
- **Process tips & pitfalls:** impedance measured after every fabrication step (Fig. 5). Soft PZ29/PZ54 overheat (dielectric loss, piezo softening); PZ29 (Tc 235 °C, tanδ 0.016) **melted** its StrongX lens (Tg 130 °C); metal housing parts and cooling channels did not help (§3.2). DPZ37 output halves within 5 × 5 s at high drive; stable at 40–160 Vpp (§3.2, Fig. 12). Lens misalignment shows up as field asymmetry (Fig. 13).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 1.5 MHz design (electrical resonance 1.6 MHz for scanned device) | §2.1, §3.3 |
| −6 dB bandwidth | not reported (CW therapy design) | — |
| focal zone FWHM short / long axis | 1.6–1.7 mm / 10.5–10.8 mm (FEA 1.6 / 11.5 mm) | Table 4 |
| max acoustic power (RFB) | DPZ12 3.80 W, DPZ37 3.40 W, DPZ54 1.00 W, DPZ29 0.25 W | Table 5 |
| mean radiation conductance | 24.8 / 94.1 / 25.3 / 12.4 µS (PZ12/37/54/29) | Table 5 |
| ISPTA | 189 ± 57 / 133 ± 40 / 40 ± 12 / 10 ± 3 W/cm² | Table 5 |
| drive range | 20–420 Vpp, 50 % duty | §3.2 |
| frequency steering | focus moves up to 7.5 mm away as f goes 1 → 2 MHz | §3.3, Fig. 13–14 |
| comparison | printed-lens device < 200 W/cm² vs 7.5 kW/cm² for a 44 mm PZT bowl at 311 Vpp — lens attenuation limits | §3.2 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| lens | StrongX photopolymer resin (mSLA) | Liqcreate; Elegoo Mars 2 Pro printer | Fresnel lens + 0.5 mm substrate, housing | c 2483 m/s, ρ 1201, Z 2.98 MRayl, 3.4 dB/MHz/cm, Tg 130 °C | Table 1, §3.2 |
| lens | ABS-like resin | Elegoo | rejected lens resin | c 2336 m/s, ρ 1194, Z 2.79 MRayl, 12.0 dB/MHz/cm | Table 1 |
| lens | Lodour (low odour) resin | 3Dream Labs | rejected lens resin | c 2251 m/s, ρ 1180, Z 2.65 MRayl, 8.8 dB/MHz/cm | Table 1 |
| lens | clear polystyrene (literature, not printable) | — | reference | c 2400 m/s, ρ 1050, Z 2.52 MRayl, 0.2 dB/MHz/cm | Table 1 |
| piezo | PZ29 / PZ54 / PZ37 / PZ12 discs | CTS Ferroperm | active element | Ø 25 mm, lapped to 1.5 MHz; PZ29 d33 573 pC/N, PZ54 479 pC/N | §2.4, Table 2 |
| conductive | 3-part silver ink 118-09 | Creative Materials | electrodes | 5 µm spin-coated, 75 °C 5 h | §2.4 |
| conductive | silver epoxy 8330S | MG Chemicals | wire attach | two-part | §2.4 |
| epoxy-adhesive | cyanoacrylate | RS Components | disc-to-lens bond | thin, stiff bondline | §2.4 |
| backing | epoxy + 50 vol% K-Series glass microballoons | 3M | air-like backing | not reported | §2.4 |
| epoxy-adhesive | Ablestik epoxy | Hitek | housing seal / half-shell bond | not reported | §2.4 |
| housing-3dprint | StrongX mSLA housing (2 half-cylinders, guide pins) | Liqcreate / Elegoo | housing | Tg 130 °C | §2.4 |
| other | matching transformer | custom wound | 50 Ω match | N1/N2 = √(Z1/Z2) | §2.4 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — For imaging, scale it down: a ≤10 mm disc at 3–5 MHz behind a 0.5 mm StrongX Fresnel/plain lens costs ~0.5–0.9 dB one-way in the substrate (3.4 dB/MHz/cm × 0.05 cm × f) plus step thickness. The Ø 25 mm 2–12 Ω element needs the transformer (≈ 1:2–1:5) before an STHV748 can drive it at ±90 V without current limiting; the same transformer gives the AD8334 a ~50 Ω source. Air/microballoon backing + Fresnel lens is narrowband and frequency-dispersive (focus moves with f), so use multi-cycle bursts near the design frequency.

## Gaps / not reported
Bandwidth/pulse-echo, mSLA exposure/wash/post-cure settings, lens step-height numbers, disc final thickness, epoxy type in the microballoon mix, transformer core/turns. Companion PhD thesis `stevenson2024miniaturised` has more fabrication detail.
