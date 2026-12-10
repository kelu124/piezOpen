# barakat2023matching — Metal/parylene "mass–spring" matching layers on 2/4/6 MHz PZT contact transducers

**Source:** Barakat, 2023, *J. Mater. Sci.: Mater. Electron.* 34:1031, doi:10.1007/s10854-023-10458-y · PDF `data/articles/barakat2023matching.pdf` (not in git)
**Type:** material (matching layers) + single element (contact NDT) · **Band:** 2 / 4 / 6 MHz · **DIY relevance:** ★☆☆

## In one sentence
8 mm PZT contact transducers with epoxy/tungsten backing were fitted with a parylene single layer or a metal (silver, alumina/"aluminum", copper) + parylene "mass–spring" pair; copper/parylene gave the best numbers (BW 4.6 MHz at 6 MHz, sensitivity ×3–4.8 vs no layer), but the paper gives almost no fabrication detail and is internally inconsistent.

## Build intel
- **Piezo:** PZT discs, 2, 4 and 6 MHz, 8 mm diameter (Fig. 1 caption); supplier and thickness not reported. Table 1 PZT: c 4390 m/s, ρ 7900 kg/m³, Z 33.7 MRayl.
- **Backing:** "epoxy resin/tungsten" (§2.2, ref. [14]); ratio, Z, thickness not reported.
- **Matching layer(s):** four variants (§2.2, Table 2): parylene alone; silver/parylene; alumina/parylene; copper/parylene. Parylene is the low-Z "spring" and also the glue that holds the metal "mass" to the PZT front (§2.2). Mass–spring design equations (4)–(6): f = (1/2π)·sqrt[(ρs·Cs²/ts)/(ρm·tm + 0.4·ρs·ts)], Zeq = ρs·Cs²·(ρm·tm + 0.4·ρs·ts)/(ts·ZL). Target "specific" impedance Zs ≈ 2.9 MRayl (§2.3).
- **Thicknesses (total layer, odd λ/4 rule, Table 2):** 2 MHz 0.3–0.6 mm, 4 MHz 0.15–0.3 mm, 6 MHz 0.1–0.2 mm. Check: parylene λ/4 at 2 MHz = 2350/(4×2 MHz) = 0.29 mm ✓ (*inference*). Split between metal and parylene thickness not reported.
- **How layers were made:** not reported (no deposition method, metal form — foil/plate/powder — or bonding/cure).
- **Test method:** contact pulse-echo per ASTM E114-15 on steel reference blocks (VI, VII, FBH block); GE USN60 flaw detector, HP 89441A vector signal analyser, LeCroy WaveJet 354A; calibration per BS EN 12668-2 with Krautkramer USIP 20 + Tektronix TDS3052B (§2.1, §3.2).

## Measured performance
| quantity | value | locator |
|---|---|---|
| Zeq: parylene / Ag-par / alumina-par / Cu-par | 1.64 / 2.22 / 2.36 / 2.42 MRayl | Table 2 |
| calc. transmission T at 2/4/6 MHz, parylene | 42 / 64 / 66 % | Table 2 |
| calc. transmission T at 2/4/6 MHz, Cu/parylene | 75 / 85 / 89 % | Table 2 |
| −6 dB BW at 6 MHz: none / parylene / Cu-par | 2.9 / 3.9 / 4.6 MHz | Table 4 |
| −6 dB BW at 2 MHz: none / Cu-par | 1.7 / 2.7 MHz | Table 4 |
| Q at 2/4/6 MHz: none vs Cu-par | 1.2/1.6/2.2 vs 0.8/1.1/1.3 | Table 3 |
| sensitivity gain vs no layer | parylene ×1.5–2; Ag ×2–3; alumina ×3–4; Cu ×3–4.8 | §3.1.3, Fig. 3a |
| FBH echo height | 45–52 % (none) → 63–66 % (parylene) → 89 % (Cu/par) | §3.1.6, Fig. 4b |
| insertion loss, pulse shape | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT disc | not reported | active element | c 4390 m/s, ρ 7900 kg/m³, Z 33.7 MRayl, 8 mm dia. | Table 1, Fig. 1 |
| matching | parylene | not reported | single ML, spring layer, glue | c 2350 m/s, ρ 1100 kg/m³, Z 2.58 MRayl | Table 1 |
| matching | silver | not reported | mass layer | c 3600 m/s, ρ 10600 kg/m³, Z 38 MRayl | Table 1 |
| matching | alumina (called aluminum in Tables 3–4) | not reported | mass layer | c 10520 m/s, ρ 3860 kg/m³, Z 40.6 MRayl | Table 1 |
| matching | copper | not reported | mass layer (best result) | c 4671 m/s, ρ 8930 kg/m³, Z 41.61 MRayl | Table 1 |
| backing | epoxy resin / tungsten | not reported | backing | not reported | §2.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — An 8 mm, 2–6 MHz PZT disc is a low-impedance, nF-range load that the STHV748 drives directly, and the AD8334 can receive it behind a T/R limiter. But these are contact transducers matched to steel blocks, not immersion probes, and their Zeq ≈ 1.6–2.4 MRayl is far below the single-λ/4 optimum for PZT → water (sqrt(33.7×1.5) ≈ 7 MRayl); 2–3 MRayl is rather the value of an outer second layer. The one reusable idea: a dense thin metal "mass" layer bonded by a thin polymer "spring" can act as a matching layer whose Zeq is set by thicknesses (Eq. 5) — worth a KLM check before trying with copper foil + thin epoxy instead of parylene.

## Gaps / not reported
Fabrication method of every layer (parylene coating vs adhesive; 0.1–0.3 mm parylene is unusually thick for CVD, *inference*), metal/parylene thickness split, piezo supplier/thickness, backing recipe, electrical impedance, pulse waveforms. Contradictions: mass metals listed as silver/alumina/copper (abstract, Table 1) vs "silver, nickel silver, and copper" (§2.2) vs "aluminum" (Fig. 1, Tables 3–4); diameter 8 mm (Fig. 1) vs Deff = 12 mm (§3.1.1); Eq. (1) gives sqrt(33.7×45.6) ≈ 39 MRayl for PZT→steel, not the 2.9 MRayl Zs used (*inference*); max BW "about 4.8 MHz" (§3.1.5) vs 4.6 MHz (Table 4); Table 4 no-ML 2 MHz has f_l 2.2 MHz above peak 2.1 MHz, and Eq. (15) f0 = sqrt(fu·fl) does not reproduce the listed peaks; abstract and §3.1.4 call a lower S/N an improvement.
