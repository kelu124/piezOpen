# rathod2020matching — Review of acoustic impedance matching for piezo sensors and transducers

**Source:** V.T. Rathod, 2020, *Sensors* 20(14):4051, doi:10.3390/s20144051 · PDF `data/articles/rathod2020matching.pdf` (not in git, 64 p)
**Type:** material / measurement (review) · **Band:** kHz to GHz examples; many 3–15 MHz · **DIY relevance:** ★★☆

## In one sentence
Companion to rathod2019impedance on the acoustic side: matching-layer formulas (geometric mean, Desilets,
2-layer), KLM/Mason/mass-spring/transmission-line design methods, backing absorbers, and a handy property
table (ρ, c, Z, attenuation) of piezo, matching, backing and lens materials incl. Epo-tek 301 mixes.

## Build intel
- **Matching layer(s) — formulas:** narrowband ZM = √(ZA·ZB) (Eq. 28); n layers Z(j) = [ZA^(n−j+1)·ZB^j]^(1/(n+1))
  (Eq. 29); broadband single λ/4 (Desilets) ZM = Z0^(1/3)·ZB^(2/3) (Eq. 30); double λ/4 ZM1 = Z0^(4/7)·ZB^(3/7),
  ZM2 = Z0^(1/7)·ZB^(6/7) (Eq. 31–32); energy transmission TE = 1 − ((ZB−ZM)/(ZB+ZM))² (Eq. 33) (§2.1–2.2.1, p. 16–19).
- **Matching layer(s) — design method:** KLM is preferred over Mason because its single transformer coupling
  lets matching/backing be cascaded as acoustic transmission lines; layer-by-layer input-impedance recursion
  (transmission-line relation) handles any stack (§2.2, §2.4, Fig. 6). Mass-spring (Toda & Thompson) model is
  valid only for thin layers t < λ/4 (§2.3–2.4).
- **Matching layer — recipes:** 2 µm Al2O3 / Epo-tek 301: 2300 kg/m3, 2800 m/s, 6.4 MRayl, 1.68 dB/mm at
  3.2 MHz (Table 4). Epo-tek 301 + ~5 µm alumina used as matching on a 6.5 MHz, 64-element PMN-PT/epoxy 1-3 array
  (12 MRayl), −6 dB BW 102 %, two-way IL −32.3 dB (§4.4). CeO2 nanoparticle/polymer: 4–7 MRayl linear with
  density, matrix 2100 m/s, 34–75 wt % (9–37 vol %) (§3.1, Fig. 10). Particle composites at 10–100 MHz scatter
  (>20 dB/mm) and >40 vol % loading is hard (§3.1).
- **Worked 2-layer example (Fang et al.):** PZT-5A 2.0 × 2.0 mm, 170 µm; layer 1 AAO–epoxy 1-3 (9.1 MRayl target,
  9.5 measured), layer 2 Epo-tek 301 (2.4 MRayl target); backing W powder + microbubbles + Epo-tek 301 cast in a
  metal housing with SMA/BNC; layers bonded under ~20 000 Pa by pressing a metal piece; PiezoCAD predicted
  11.2 MHz/70 %, measured −6 dB BW 68 %, two-way IL −22.7 dB (§3.1, Fig. 9, Table 5).
- **Backing:** E-Solder 3022 (conductive): 1850 kg/m3, 3200 m/s, 5.92 MRayl, 11.8 dB/mm at 3.2 MHz (Table 4),
  quoted elsewhere as 120 dB/mm at 30 MHz (§2.5). W-loaded epoxy 8–20 MRayl tunable with W content (W 101 MRayl,
  epoxy 3–4 MRayl) (§2.5, §3.1). 5 µm W + microbubbles + Epo-tek 301 "heavy": 8925 kg/m3, 1800 m/s, 16 MRayl,
  16 dB/mm at 3.2 MHz (Table 4). Larger filler particles or lower vol. fraction raise attenuation (W/vinyl, §2.5).
  Backing target: ~−50 dB across its thickness at fc (§3.1). Cheap alternative: 10 layers of copper tape behind
  a 715 µm PZT, 222 dB/cm at 3 MHz (Toda, §2.5).
- **Backing vs matching trade-off:** PZT-4/8 (≈35 MRayl) unbacked, unmatched: 6 % BW, 93 % efficiency; one
  ~7.3 MRayl λ/4 layer, no backing: 64 % BW but 10 % efficiency (§5.1.2). Piezocomposite of 8–12 MRayl couples to
  water with wide BW (§5.1.2).
- **Array specifics:** Lau et al., 16-element PMN-PT (72 % PMN) phased array, 3.2 MHz, pitch 0.28 mm; double λ/8
  matching (7.5 and 2.3 MRayl) with hard backing reported to reach >100 % BW vs ~100 % for λ/4 (§4.4) — numbers
  partly garbled in the PDF text, check Fig./ref [159].
- **Process tips & pitfalls:** sub-λ/4 thickness control, surface roughness and particle size ≈ λ make λ/4 layers
  impractical at high frequency (§2.1). Debonded backing → ringing, lost BW (§2.6). Teflon matching layers and
  some adhesives degrade under radiation (§2.6).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 11.2 MHz design (Fang); 6.5 MHz (64-el array) | §3.1, §4.4 |
| −6 dB bandwidth | 68 % (Fang); 102 % (64-el array) | §3.1, §4.4 |
| two-way insertion loss | −22.7 dB (Fang); −32.3 dB (array) | §3.1, §4.4 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5A | generic | active element | 7750 kg/m3, 4350 m/s, 33.7 MRayl | Table 4 |
| epoxy-adhesive | Epo-tek 301 | Epoxy Technology | 2nd matching layer, lens, insulation | 1048 kg/m3, 2640 m/s, 2.8 MRayl, 1.04 dB/mm at 3.2 MHz (a second row gives 2650 kg/m3, 1150 m/s, 3.05 MRayl — table contradicts itself) | Table 4 |
| matching | 2 µm alumina in Epo-tek 301 | Epoxy Technology + generic Al2O3 | λ/4 matching | 2300 kg/m3, 2800 m/s, 6.4 MRayl, 1.68 dB/mm at 3.2 MHz | Table 4 |
| matching | AAO–epoxy 1-3 composite | lab-made | 1st matching layer | 2745 kg/m3, 3460 m/s, 9.5 MRayl | Table 4, §3.1 |
| matching | CeO2 nanoparticle / polymer | lab-made | λ/4 matching | 4–7 MRayl vs density | §3.1 |
| matching | parylene | vapour deposited | thin matching / protection | 2350 kg/m3, 1100 m/s, 2.58 MRayl | Table 4 |
| backing | silver-loaded conductive epoxy | E-Solder 3022 | conductive backing | 1850 kg/m3, 3200 m/s, 5.92 MRayl, 11.8 dB/mm at 3.2 MHz | Table 4 |
| backing | W powder + microbubbles + Epo-tek 301 | lab mix | backing | 3570 kg/m3, 1820 m/s, 6.5 MRayl | Table 4 |
| backing | 5 µm W powder + microbubbles + Epo-tek 301 | lab mix | heavy backing | 8925 kg/m3, 1800 m/s, 16 MRayl, 16 dB/mm at 3.2 MHz | Table 4 |
| backing | copper tape, 10 layers (polymer–metal) | generic | absorber | 222 dB/cm at 3 MHz | §2.5 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Not an electronics paper, but the take-away for our drive chain is that every matching/backing
choice changes the electrical impedance the STHV748 sees: a heavily backed, λ/4-matched element has lower Q
and a broader, flatter impedance, so a single shunt inductor at fc works over a wider band. Use the Desilets
formula with Epo-tek 301 + alumina (≈6–7 MRayl) for PZT into water at 1–10 MHz, then re-measure abs Z with the
VNA before choosing the tuning inductor.

## Gaps / not reported
Mixing ratios (wt %) for most epoxy/powder recipes, cure schedules, lapping procedure, measured electrical
impedance of the example transducers.
