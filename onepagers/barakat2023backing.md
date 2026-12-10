# barakat2023backing — Solvent-cast PVAc / Ag–Sn–Cu–Pt alloy powder composite as backing for PVDF transducers

**Source:** Barakat, El-Wakil, 2023, *J. Mater. Res.* 38(3):894–905, doi:10.1557/s43578-022-00881-y · PDF `data/articles/barakat2023backing.pdf` (not in git)
**Type:** material (backing) + single element (PVDF, contact) · **Band:** 10.1–15.2 MHz · **DIY relevance:** ★☆☆

## In one sentence
Polyvinyl acetate films (~1–1.2 mm) loaded with 0–2 wt % of a dental-alloy nano powder (Ag–Sn–Cu–Pt) plus 4 wt % stearic acid were cast from methanol and used as an adhesive backing for a 0.1 mm PVDF element; more alloy → denser, faster, stiffer, broader-band (BW 2.1 → 3.6 MHz), but the reported acoustic impedances are physically implausible, so treat the numbers with caution.

## Build intel
- **Piezo:** PVDF film, 0.1 mm thick, c 2250 m/s → theoretical f0 = 11.25 MHz (Eq. 1, §Thickness); PVDF supplier and electrodes not reported. PVDF is adhesive enough that no extra glue layer is used between it and the backing (§Introduction).
- **Backing recipe (§Methodology, Table 3):** dissolve PVAc (Eagle Company, Egypt) in 100 ml methanol, mechanical stirring 6 h; add 4 wt % stearic acid (plasticiser, El-Nasr), stir 30 min, sonicate 20 min; add alloy powder (LOJIC, Southern Dental Industries, E4107; 60 % Ag, 28 % Sn, 12 % Cu, 0.05 % Pt) under stirring; ultrasonic bath 60 min; pour into silicone-rubber mould; evaporate 2 weeks at room temperature; dry overnight at 40 °C in an air oven. Five specimens per code.
- **Formulations (wt %, PVAc / stearic acid / alloy):** B1 100/0/0; B2 96/4/0; B3 95.5/4/0.5; B4 95/4/1; B5 94.5/4/1.5; B6 94/4/2 (Table 3).
- **Backing thickness:** 0.986–1.209 mm measured (Karl Deutsch echometer, ±0.04 mm); "theoretical" thickness from dth = 2n·C/f0, B3 closest (1.088 vs 1.076 mm) (Table 1, Eq. 2).
- **Trends (Fig. 2–4, values mostly only in plots):** density, CL, CS, Z, moduli, hardness rise with alloy; attenuation coefficient falls with alloy (highest for neat PVAc) (§Attenuation, Fig. 2c). B3 density 1.15 g/cm³ (≈ epoxy/tungsten for PVDF quoted as 1.14) (§Density).
- **Chosen backing:** B3 (0.5 wt % alloy) for thickness match, impedance match "Z = 34.86 MRayl vs PVDF 36 MRayl" and attenuation; B6 gives the broadest band and highest sensitivity (§Acoustic impedance, Fig. 5, Conclusions).
- **Test method:** through-transmission velocity with Karl Deutsch S24HB2 / S24HB4 normal and S12Y2 shear probes; GE USN 60 flaw detector; transducer calibration per ASTM E317-11 with Krautkramer USIP 20 + HP 89441A + Tektronix TDS3052B (§Ultrasonic technique, Table 4).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency, B1 → B6 backing | 10.1, 10.3, 14.1, 14.4, 15.0, 15.2 MHz | Table 2 |
| −6 dB bandwidth, B1 → B6 | 2.1, 2.2, 3.1, 3.2, 3.4, 3.6 MHz | Table 2 |
| Q, B1 → B6 | 4.8, 4.7, 4.55, 4.5, 4.4, 4.2 | Table 2 |
| sensitivity S, B1 → B6 | 1.02, 2.06, 2.91, 4.15, 5.76, 7.31 dB | Table 2 |
| backing Z (B3) | 34.86 MRayl (as printed; see Gaps) | §Acoustic impedance |
| backing attenuation | only in Fig. 2c (dB/cm), values not tabulated | Fig. 2c |
| insertion loss, pulse shape | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PVDF film | not reported | active element | 0.1 mm, c 2250 m/s, f0 11.25 MHz calc. | §Thickness |
| backing | polyvinyl acetate (PVAc) | Eagle Company, Egypt | backing matrix, solvent-cast | Tg 35 °C, brittle below, sticky above | §Density, §Methodology |
| filler-powder | Ag–Sn–Cu–Pt nano alloy (60/28/12/0.05) | LOJIC, Southern Dental Industries, E4107 | backing filler, 0.5–2 wt % | raises ρ, c, Z; lowers attenuation | Table 3, §Methodology |
| other | stearic acid | El-Nasr Pharmaceutical Chemical Co. | plasticiser, 4 wt % | — | Table 3, §Methodology |
| other | methanol | not reported | solvent, 100 ml | 2 weeks RT evaporation | §Methodology |
| silicone-encapsulant | silicone-rubber mould | not reported | casting mould | — | §Methodology |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Not a match: PVDF at 10–15 MHz is above our 1–10 MHz band and the AD9633 sampling headroom, and a thin PVDF element has a tiny capacitance (high impedance) needing a preamp near the element. As a material for our PZT builds, a 0.5–2 wt % filler loading cannot give a useful backing Z (we need ~3–8 MRayl for a damped PZT element, achieved with tens of vol % tungsten), and attenuation drops with filler. The only takeaway is the clean solvent-cast/slow-dry procedure if a thin, adhesive polymer backing for a PVDF receiver is ever needed.

## Gaps / not reported
Numeric attenuation, density and velocity for each code (plots only), PVDF source/electrodes, housing, drive voltage, pulse-echo waveforms. Contradictions: Z = 34.86 MRayl with ρ = 1.15 g/cm³ implies c ≈ 30 km/s (impossible; *inference*: likely a ×10 unit error), and PVDF is ~4 MRayl, not 36 MRayl; text says alloy content up to "4 %" (§Density, §Acoustic impedance) but Table 3 tops out at 2 wt %; a good backing is said to need high attenuation, yet alloy lowers it and B3 is still called the best; S defined as −20 log(Vx/V0) (Eq. 17), so a larger S means a weaker echo, yet larger S is called "higher sensitivity"; Eq. 14 printed as f0 = fu·fl/2 (should be sqrt); "Table 4" cited for sensitivity that is in Table 2; the same 0.1 mm PVDF shifts from 10.1 to 15.2 MHz with backing, unexplained.
