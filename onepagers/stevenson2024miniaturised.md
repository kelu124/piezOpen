# stevenson2024miniaturised — Miniaturised 1.5 MHz FUS transducer: lapped Ferroperm disc + mSLA-printed Fresnel lens (PhD thesis)

**Source:** J. E. Stevenson, 2024, *PhD thesis, University of Glasgow*, https://theses.gla.ac.uk/84770/ · PDF `data/articles/stevenson2024miniaturised.pdf` (not in git; locators are thesis page numbers = PDF page − 22)
**Type:** single element, focused (3D-printed Fresnel lens) · **Band:** 1.5–2 MHz · **DIY relevance:** ★★★

## In one sentence
Fifteen 25 mm focused transducers built from lapped Ferroperm discs (PZ29, PZ54, porous PZ37, lead-free PZ12), a spin-coated silver-ink electrode, an Elegoo-mSLA-printed StrongX Fresnel lens (F = 25 mm) cyanoacrylated to the disc, a glass-microsphere/epoxy pseudo-air backing and hand-wound transformer matching; the thesis is a goldmine of measured resin acoustics and in-lab lapping/electroding recipes.

## Build intel
- **Piezo:** Ferroperm (CTS) discs Ø 25 × 2.5 mm, lapped to target t = Nt / 2 MHz (PZ29 1020.6 µm, PZ54 969.2, PZ37 758.9, PZ12 1222.1 µm; all within ≈ 5 µm of target except PZ37) (§3.2, §4.1.3, Tables 4.3–4.4). Target set at 2 MHz because housing/wires pulled a 1.5 MHz disc to 1.1 MHz in a pre-prototype (§4.1.3, p. 93). Porous PZ37 gave the best focal pressure/efficiency thanks to lower acoustic impedance (§6.1.3, §6.2.1).
- **Lapping:** Logitech lapping machine, Al₂O₃/water slurry on an iron plate; 20 µm grit for bulk (≈ 1.1 mm removed), switch to 3 µm ≈ 200 µm before target (damage depth ≈ 3× grit); clean all 20 µm grit and re-flatten plate (< 2 µm) before finishing; machining/CNC rejected because local heating exceeds Tc ≈ 225 °C (§4.1, §4.1.3, p. 89–95). Discs wax-mounted on 80 mm glass: 100 °C melt 60 min, water-cooled plate 20 min at 10 °C (Table 4.2). Check thickness at 5 points on a granite flat + impedance with temporary Agar G3691 silver paint (p. 94).
- **Electrodes & wiring:** permanent electrode = Creative Materials two-part silver ink 118-09A/B119-44 (thinner CMI 113-21), spin-coated 3000 rpm 20 s → < 5 µm, cured 80 °C 4 h (well below Tc) in mSLA-printed spin jigs; wires bonded with MG Chemicals 8330S conductive epoxy, 24 h RT (§4.2, p. 96–97). Wire resistance (400 mΩ) is significant against a < 5 Ω device (p. 106).
- **Backing:** 3M K1 glass microspheres (0.125 g/cc) in Ablestik 45 clear epoxy (1.1 g/cc), spheres mixed into each epoxy part separately before combining; saturation 0.73 g per 7 g; final 47 vol % — "approximates an air backing" (§4.4.3, p. 104–105).
- **Lens / focusing:** Fresnel lens, phase number 20, 1.6 mm substrate, Ø 25 mm, F = 25 mm design (focus measured 22 mm from housing face) (§2.1.1, Fig. 2.1; §6.1.3, p. 140). Printed in Liqcreate StrongX on Elegoo Mars 2 Pro (47 µm XY), exposure 17 s at 10 µm layers, 29.5 °C; post-cure 60 °C 120 min UV (Formlabs) (§4.3). Radii within 26.5 ± 10 µm; Z steps up to −200 µm off and the top unsupported step often destroyed in wash/cure (§4.3.4).
- **Housing & sealing:** printed semi-cylinder halves; lens bonded to disc with **cyanoacrylate** (thin, stiff; alignment jig with PTFE coating); lens assembly set into housing with **Loctite Ablestik 45 clear epoxy at 1:1 (stiffest)**, 24 h RT (§4.4.1–4.4.2). Variants: Thorlabs SM1L10E lens-tube metal housing with RG58 shield soldered to it; printed housing with 1.4 mm coolant channels (200 µm wall) (§4.6). Water-filled latex membrane for tissue coupling (§4.5).
- **Electrical:** unmatched devices 2–10 Ω at resonance (PZ12 ≈ 17–22 Ω, phase −20 to −29°) (§4.4.4, §5.2). LC matching rejected (huge L pulled resonance down); **transformers** on EPCOS E42/N87 ferrite E-cores, 0.7 mm enamelled wire, low-Z winding first (8–15 turns), ratios 1.5–4.7 → ≈ 40–58 Ω; minimise total turns (inductance lowers fr) but not so few the core saturates; coupling check k = √(1 − Lshort/Lopen) > 99 % ferrite vs 59 % air (§5.2, Table 5.3, Eq. 5.15). Reflected power 66 % unmatched → ≈ 0 matched at low drive (§5.3).
- **Process tips & pitfalls:** track impedance after each step (disc → lapped → wired → lens → housing → backing) (§4.4.4, Fig. 4.15); fr drifts 1.75 → 1.6 MHz and abs Z 45 → 55 Ω with heating at high drive, detuning the static match (§6.2.2); PZ54 hardest to lap (Nt overestimated) (p. 95–96).

## Measured performance
| quantity | value | locator |
|---|---|---|
| assembled thickness resonance | 1.74 ± 0.2 MHz (batch mean) | §4.4.4, Fig. 4.16 |
| −6 dB bandwidth | not reported (Qeff of discs 89–1168, Table 3.5) | Table 3.5 |
| focal zone (−6 dB) | radial 1.6–2.0 mm, axial 9.8–15.2 mm | Table 6.1 |
| PNP at 50 mVpp + 50 dB, unmatched | 0.14 (PZ54) – 0.38 MPa (PZ37) | Table 6.1 |
| max acoustic power (RFB, 50 % DC) | PZ29 0.22 W at 167 V (then failed); PZ37 3.4 W at 272 V; PZ12 3.9 W at 378 V | §6.2.1, Fig. 6.13 |
| ISPTA | 190 (PZ29) – 3363 W/cm² (PZ12) | Table 6.2 |
| frequency steering | 64 % focal shift for 1 MHz drive change | Abstract, §6.1.4 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | soft PZT | CTS Ferroperm PZ29 | active disc | fr 784 kHz at 2.5 mm, keff 0.456, Qeff 145, d33 589 pC/N | Table 3.5 |
| piezo | HIFU PZT | CTS Ferroperm PZ54 | active disc | keff 0.401, Qeff 1168, d33 440 pC/N | Table 3.5 |
| piezo | porous PZT | CTS Ferroperm PZ37HD | active disc (best output) | Nt 1450 Hz·m, keff 0.483, d33 372 pC/N | Tables 3.5, 4.3 |
| piezo | lead-free NBT-BT | CTS Ferroperm PZ12 | active disc | keff 0.377, d33 111 pC/N | Table 3.5 |
| lens | photopolymer resin (engineering) | Liqcreate StrongX | Fresnel lens | c 2483 m/s, ρ 1201, Z 2.98 MRayl, 3.4 dB/MHz/cm, shear c 1078 m/s | Tables 3.2–3.3 |
| housing-3dprint | photopolymer resin ABS-like grey | Elegoo | tested lens/housing resin | c 2336 m/s, ρ 1194, Z 2.79 MRayl, 12 dB/MHz/cm, εr 4.40 | Tables 3.2–3.4 |
| housing-3dprint | photopolymer resin standard grey / clear red | Elegoo | tested resins | c 2302 / 2371 m/s, Z 2.76 / 2.88 MRayl | Table 3.2 |
| housing-3dprint | photopolymer resin grey / clear green | AnyCubic | tested resins | Z 2.83 / 2.80 MRayl | Table 3.2 |
| housing-3dprint | photopolymer resin clear blue | Nova3D | tested resin | c 2345 m/s, Z 2.82 MRayl | Table 3.2 |
| housing-3dprint | photopolymer resin Low Odour | 3Dream Labs | tested resin | Z 2.65 MRayl, 8.8 dB/MHz/cm | Tables 3.2–3.3 |
| conductive | two-part silver ink + thinner | Creative Materials 118-09A/B119-44, CMI 113-21 | permanent spin-coated electrode | < 5 µm, cure 80 °C 4 h | §4.2 |
| conductive | silver paint | Agar Scientific G3691 | temporary electrodes for impedance checks | poor adhesion | §4.1.3, §4.2 |
| conductive | two-part conductive epoxy | MG Chemicals 8330S | wire bonding | cure 24 h RT | §4.2 |
| epoxy-adhesive | cyanoacrylate | RS Components | lens-to-disc bond (thin, stiff) | 10 s cure | §4.4.1 |
| epoxy-adhesive | clear epoxy, adjustable compliance | Loctite Ablestik 45 | housing bond (1:1 stiffest), backing matrix | 1.1 g/cc, 24 h RT | §4.4.2–4.4.3 |
| filler-powder | hollow glass microspheres | 3M K1 | backing filler | 0.125 g/cc, 47 vol % | §4.4.3 |
| backing | K1 microspheres in Ablestik 45 | 3M + Loctite | pseudo-air backing | 47 vol % spheres | §4.4.3 |
| housing-3dprint | aluminium lens tube | Thorlabs SM1L10E | metal housing variant | — | §4.6 |
| cable-connector | RG58 coax | not reported | shielded lead, shield soldered to housing | — | §4.6 |
| other | ferrite E-core N87, 0.7 mm enamelled Cu | E42 / N87 | matching transformer | 3950 nH/turn ungapped, 201 nH/turn with 1.5 mm gap | §5.2 |
| other | latex membrane + water | not reported | tissue coupling standoff | — | §4.5 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — These are therapy elements (Ø 25 mm, abs Z 2–10 Ω, glass-bubble backing ≈ air), so in pulse-echo they would ring long and heavily load the STHV748 (multi-nF C0, few-Ω resonance → high peak current at ±90 V). If reused for imaging, swap the K1 backing for W-epoxy and add a step-down/step-up transformer or series-L tuning toward 50 Ω so the AD8334 sees a usable source. Most transferable to our builds: the resin acoustic table (StrongX lowest loss), the lapping/spin-coat-electrode procedure for retuning stock discs, CA lens bonding, and the per-step impedance tracking.

## Gaps / not reported
Bandwidth and pulse-echo response; backing Z/attenuation; insertion loss; StrongX shear data only; exact lens geometry table (radii/heights) beyond Eqs. 2.1–2.2; Fresnel lens tilt from assembly (§6.1.3) unresolved.
