# maclennan2010micromoulded — Micromoulded 1-3 piezocomposites: characterisation and early transducers (EngD thesis)

**Source:** Duncan MacLennan, 2010, *EngD thesis, Dept. of Bioengineering, University of Strathclyde* (supervisor S. Cochran; most devices made by AFM Ltd), no DOI · PDF `data/articles/maclennan2010micromoulded.pdf` (not in git)
**Type:** material / single element / measurement · **Band:** composites 1.9–37.6 MHz, transducers 26–43 MHz (**above our 1–10 MHz band**) · **DIY relevance:** ★☆☆

## In one sentence
Viscous-polymer-processed (VPP) PZT-5H is micromoulded into 18–25 µm pillars, backfilled with epoxy, Cr-Au electroded and characterised from impedance spectra, then packed in SMA barrels on Ag- or W-epoxy backing for 26–43 MHz probes. The micromoulding itself is out of DIY reach. What transfers to 1–10 MHz is the poling recipe, the W-epoxy backing data, the pillar aspect-ratio rule, a 5.6 MHz dice-and-fill reference composite and the SMA-barrel packaging.

## Build intel
- **Piezo:** VPP PZT = TRS600FG (PZT-5H, TRS Technologies). Powder, binder, solvent and flow modifier are twin-roll milled, calendered into green sheet, sintered at ~1200 °C in a lead-rich atmosphere, then lapped and poled (§4.1.1, p.108). Micromoulding: the green sheet is embossed into a sacrificial mould and dried; the mould is dissolved, the pillars are sintered, backfilled with polymer, lapped, gold-electroded and poled (§4.1.3, Fig. 4.7, p.113).
- **MC samples:** VF 0.08–0.46, pillars 90 → 18–25 µm, thickness 140 → 53 µm, resonance 11.8–37.6 MHz (Tables 5.10–5.18, Table 7.1). Best sample MC6: Epofix fill, VF 0.46, 25 µm circular pillars (aspect ratio 1.8), Z = 17.0 MRayl, kT = 0.51 against 0.72 nominal (Table 5.19). The thesis says six MCs were tested, but only MC1–4 and MC6 are reported (§7.3.2).
- **In-band reference composites:** SC1 is dice-and-fill PZ27 (PZT-5A, Ferroperm) in RX771, VF 0.3, 200 µm square pillars, 320 µm thick, silver-paint electrodes: ~5–5.6 MHz, Z = 11.55 MRayl, v = 3560 m/s, kT = 0.53 (Tables 5.1–5.2, 7.1). Its pillar aspect ratio of 1.5 gives a spurious lateral mode near 10 MHz and lowers kT (§5.3, p.180). VPP fibre composites use 250 µm fibres in RX771 at VF 0.3. FC1 (990 µm thick) resonates at 1.9 MHz with kT 0.35. FC2 (240 µm) resonates at 8 MHz with kT 0.57, but its aspect ratio of 0.96 couples lateral and thickness modes. FC3a (100 µm fibres, 200 µm thick) resonates at 9 MHz with kT 0.53 (Tables 5.3–5.8, 7.1).
- **Design rule:** for 1-3 composites, pillar height ≥ 3× width and VF ≥ 0.3 (§8, p.250ff). SC1 and FC2 show what happens when the rule is broken.
- **Polymer fill:** Robnor RX771 hard epoxy. The hardener is named inconsistently as HY1300 (§4.1.2), CY1301 (§4.1.3) and HY1301 (§4.2, §5.2.2). MC6 used Struers Epofix (Table 5.18).
- **Lapping:** Logitech PM5 with alumina slurry, 9 µm for bulk removal, then 3 µm and 1 µm for finish (§4.1.1, p.109–110). Conventional lapping of a dice-and-fill composite to 400 µm (~5 MHz) left more than ±15 µm surface variation (LP1, Fig. 5.3). Ultra-precision grinding (Loadpoint PicoAce) gave ±3 µm, and an MC sample was ±2 µm lapped or ±1 µm ground (§5.2.2, §7.1.2). An optimised glass plate with 3 µm Al2O3 and colloidal-silica polish reaches about ±50 nm (Bernassau 2007, cited in §7.1.2).
- **Cleaning:** ultrasonic bath in acetone, then IPA, then distilled water, before bonding the backing (§4.1.1, p.109).
- **Poling:** immerse in silicone oil on a jig with contacts on both faces and heat to 120 °C on a hot plate. Ramp the field from 0 to 2 kV/mm and hold ~15 min. Cool to 20 °C with the field still applied, then remove the field (§4.1.1, Fig. 4.4, p.110).
- **Electrodes & wiring:** MC and fibre composites have Cr-Au thin-film electrodes (Tables 5.3–5.18); SC1 has silver paint. In the transducer, the conductive backing carries the signal to the SMA centre pin. After potting, a gold ground electrode is deposited over the whole front face and onto the barrel (§4.8.2, p.158).
- **Backing:** either Ag-loaded conductive epoxy (RS 186-3616) or in-house W-loaded epoxy. It is cured 24 h, lapped to 1 mm, and the stack is then diced into 3 mm squares (§4.1.1, p.109). W-epoxy stays electrically insulating below VF_W 0.4 (§5.2.1).
- **W-epoxy at 36 MHz** (Webster 2007 data, §5.2.1, Figs. 5.1–5.3):
  - unfilled epoxy: vl 2503 m/s, vt 1160 m/s, attenuation ~15 dB/mm;
  - VF_W 0–0.4: vl 1500–2800 m/s, Zl 3–15 MRayl, Zt ~1–8 MRayl, attenuation ~30 dB/mm with no clear trend against VF;
  - the measurements fit the Devaney–Levine model;
  - the base epoxy brand is not reported.
- **Matching layer(s):** none was used. The conclusions note good sensitivity despite having no acoustic or electrical matching (§7.1.1, §8.1).
- **Lens / focusing:** no lens. TH09, TH13 and TH16 were press-focused by Lockwood's method: the element is bonded to a malleable backing, then heated and pressed into a spherical well with a ball bearing (§3.2.3, §6.1). Resulting f-numbers are 1.9–3.8 (Tables 6.8–6.13).
- **Housing & sealing:** SMA jack(F)–jack(F) adapter barrel, gold-plated stainless steel, with a PTFE-insulated centre pin. The element on its backing is bonded to the pin, and the barrel is filled with insulating microballoon-filled epoxy potting compound (§4.8.1–4.8.2, Fig. 4.24). TH13 and TH16 used "commercial grade packaging" with W-epoxy backing (§6.1).
- **Passive-material measurement method:** immersion through-transmission in a jig (§4.3–4.4, Fig. 4.13):
  - compare the arrival time with and without the sample; a sample rotated on a goniometer stage gives vt;
  - Δt comes from the Hilbert envelope plus xcorr cross-correlation;
  - attenuation is corrected for the interface transmission T = 4ZwZl/(Zw+Zl)²;
  - sample thickness must exceed ½·tp·vl (e.g. >300 µm for epoxy with a 0.2 µs pulse).
- **Active-material method:** Agilent 4294A impedance sweep to ≥2–3 fa, plus capacitance at 1 kHz and at 2fa; a spreadsheet then gives the full 1-D property set (Appendix A), checked against a 1-D model (§4.5). The 1-D model is only valid for pillar aspect ratio ≥ 3 (§8).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | TH10 26, TH09 36, TH16 43, TH13 32 MHz (all MC); SC1 bare composite ~5.6 MHz | Tables 6.5–6.13, 7.1 |
| −6 dB bandwidth (pulse-echo) | TH10 10 MHz (Q 3.1); TH09 23 MHz (Q 1.5); TH16 8 MHz (Q 4.9, half of simulation); TH13 12 MHz (Q 2.7) | §6.3–6.4, Tables 6.7–6.14 |
| axial / lateral resolution (−6 dB) | TH16 70 / 100 µm; TH13 89 / 120 µm | §6.4 |
| kT of composites | MC 0.45–0.51, SC1 0.53, FC 0.35–0.57 | Abstract, Tables 5.2–5.19 |
| drive / receive | JSR DPR500 remote pulser, 100 Ω damping, "low" energy, PRF 1.9 kHz, receiver 5–300 MHz, gain 10–20 dB | §4.9.1, §4.10 |
| insertion loss, C0, abs Z | not reported in the sections read (impedance plots only) | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | VPP PZT-5H | TRS600FG, TRS Technologies | ceramic for micromoulded and fibre composites | sintered ~1200 °C, lead-rich atmosphere | §4.1.1 |
| piezo | PZT-5A | PZ27, Ferroperm | dice-and-fill reference composite SC1 | VF 0.3 composite: Z 11.55 MRayl, kT 0.53, ~5.6 MHz | Table 5.2 |
| piezo | PZT-5A | Morgan Electroceramics | dice-and-fill composite for lapping test LP1 | 400 µm, ~5 MHz | §5.2.2 |
| epoxy-adhesive | RX771 epoxy (HY1300/CY1301/HY1301 hardener) | Robnor Resins | composite fill polymer | hard matrix | §4.1.2–4.1.3, §4.2 |
| epoxy-adhesive | Epofix | Struers | fill polymer for best MC (MC6) | not reported | Table 5.18 |
| conductive | Ag-loaded conductive epoxy | RS Components 186-3616 | backing + signal contact to SMA pin | conductive | §4.1.1, §4.8.1 |
| backing | W-loaded epoxy | in-house (Univ. Birmingham) | backing for TH13/TH16 | VF_W 0–0.4: Zl 3–15 MRayl, ~30 dB/mm at 36 MHz; insulating below VF 0.4 | §5.2.1 |
| filler-powder | tungsten powder | not reported | backing filler | conductive above VF 0.4 | §5.2.1 |
| epoxy-adhesive | microballoon-filled epoxy potting compound | not reported | insulating fill of SMA barrel | not reported | §4.8.1 |
| conductive | Cr-Au thin film | not reported | composite electrodes | not reported | Tables 5.3–5.18 |
| conductive | gold ground electrode (deposition method not stated) | not reported | front-face ground to barrel | not reported | §4.8.2 |
| conductive | silver paint | not reported | SC1 electrodes | not reported | Table 5.1 |
| cable-connector | SMA jack-jack adapter barrel | not reported | housing + connector | Au-plated stainless, PTFE insert | §4.8.1 |
| other | silicone oil | not reported | poling bath | 120 °C, 2 kV/mm, 15 min | §4.1.1 |
| other | alumina lapping slurry | not reported | lapping | 9, 3, 1 µm grades | §4.1.1 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The thesis devices (26–43 MHz) are out of band. Most of their spectrum lies above the 32 MHz Nyquist limit of the AD9633 at its 64 MHz clock, so none of them should be copied as built. They were also driven only by a low-energy DPR500 into 100 Ω. For a 1–10 MHz build, the reusable parts are:
- an SC1-like PZ27/RX771 dice-and-fill composite at VF 0.3 with pillar aspect ratio ≥ 3. That means ~300 µm thick with ≤100 µm pillars at 5 MHz, which needs a dicing saw;
- W-epoxy backing at VF_W < 0.4, so it stays insulating, which is what an array needs;
- the SMA-barrel packaging and the oil-bath poling recipe.

A composite element of a few mm² at ~5 MHz with εRS ~250 will likely have abs Z far from 50 Ω. Plan an impedance sweep and an L-match before connecting it to the STHV748/AD8334, plus the usual T/R protection.

## Gaps / not reported
- Electrical impedance at resonance, C0, insertion loss and absolute sensitivity of the TH transducers.
- Base epoxy and W particle size of the W-epoxy.
- Micromould material and dissolution chemistry (deferred to Cochran 2004).
- Cure schedules for RX771/Epofix.
- Press-focus temperature and pressure.
- The MC5 data, which is missing.
