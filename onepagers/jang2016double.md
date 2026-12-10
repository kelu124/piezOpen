# jang2016double — Double-focused (press-focus + epoxy lens) 7 MHz 1-3 composite transducer

**Source:** Jang & Chang, 2016, *Sensors* 16(8):1248, doi:10.3390/s16081248 · PDF `data/articles/jang2016double.pdf` (not in git)
**Type:** single element (focused, HIFU/imaging) · **Band:** ~7 MHz · **DIY relevance:** ★★☆

## In one sentence
A 10 mm 1-3 PZT-5H/epoxy composite is press-focused (F 15 mm) on a heated RTV mould, then a cast Epo-tek 301 lens (faster than water → concave) pulls the focus in to 10.2 mm (F# 1.52 → 1.02) — a recipe for getting low F# without cracking the piezo, with a closed-form lens-radius design for a curved aperture.

## Build intel
- **Piezo:** PZT-5H CTS3203HD (CTS), bulk 21 × 21 × 1 mm; 1-3 composite, pillar 61 µm, kerf 19 µm (58 % ceramic vol. fraction), lapped to 278 µm, cut to 10 mm disc (§2.2–2.3, Fig. 5). Design rules: kerf dp < Vs/(4√2·fc) (avoid first lateral mode), pillar dc < H/2 (Eq. 11–12); thickness from KLM/PiezoCAD (§2.2).
- **Dicing:** Disco DAD322 saw, ZH05-SD2000 blade 19 µm thick, 350 µm deep at 80 µm pitch; dice one direction → fill → cure 24 h RT → dice orthogonal → fill/cure → lap (§2.3).
- **Kerf filler:** Epo-tek 301 + LP-3 (Thiokol polysulfide) mixture; ratio not reported (§2.2, Table 2).
- **Electrodes & wiring:** sputtered Cr/Au 500/5000 Å both faces; front face Cr/Au also sputtered onto the brass housing for ground; 160 µm wire on back face to SMA centre pin (§2.3).
- **Press focusing:** hemispherical RTV664 (Momentive) mould on fixture, heated to 100 °C in oven; composite placed on mould and pressed with a 30 mm diameter steel ball; cool 24 h at RT. Target press focal length 15 mm (§2.3). Composite chosen because press-focusing solid ceramic/single crystal cracks (§1, §2.2).
- **Backing:** air backing for max transmit power. Brass cylinder (10 mm ID) filled with Epo-tek 301 (24 h cure), a hole drilled in the centre smaller than the bore → composite edge-bonded to the epoxy ring with Epo-tek 301, back face sits over air (§2.3).
- **Matching layer(s):** none (HIFU convention). Reflection coefficient piezo/water −0.83 vs piezo/Epo-tek 301 −0.69 (§3).
- **Lens / focusing:** Epo-tek 301, c 2650 m/s > water 1480 m/s → concave lens. Lens radius Rc = 6 mm solved numerically (Eq. 10, MATLAB) for aperture 10 mm, press focus 15 mm, target 10 mm; lens 500 µm at centre, 670 µm at edge, with a 6.5 mm standoff of the same epoxy (Table 1, §2.1). Thin-lens shortcut Rc = Fd(1 − VM/VL) (§2.1). Casting: 3D-printed lens mould (ROKIT 3DISON MULTI) around a 12 mm steel ball on glass, transducer fixed in it, Epo-tek 301 cast, cured 24 h RT, mould lapped off (§2.3, Fig. 6–7).
- **Housing & sealing:** brass cylinder = ground + case; SMA connector (§2.3).
- **Electrical:** abs Z 25 Ω, −20.6° at peak (press-focused, in water); 20.5 Ω, −23.6° after lens (HP4294A, 1–11 MHz) (§3, Fig. 9). Composite clamped εr 741.4, kt 0.69 (Table 2).
- **Process tips & pitfalls:** Epo-tek 301 attenuation 3.6 dB/mm at 3.5 MHz → up to 4.8 dB lens loss (§3). Part of the lens mould stays after lapping (Fig. 7). Measured focus 10.2–10.3 mm vs 10 mm design.

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency (press-focused / double) | 6.88 / 6.77 MHz | §3, Fig. 8 |
| −6 dB bandwidth | 1.56 MHz / 1.91 MHz (called "fractional" but given in MHz, ≈ 23 % / 28 % *inference*) | §3, Fig. 8 |
| focal length | 15.2 mm → 10.2 mm (10.3 mm pulse-echo) | §3, Fig. 10 |
| −3 dB lateral width / DOF (measured) | 325 µm / 3.2 mm → 250 µm / 1.33 mm | §3 |
| −3 dB lateral width / DOF (PZFlex sim) | 158 µm / 2.19 mm → 95 µm / 0.803 mm | §2.1, Fig. 4 |
| −6 dB focal volume | 1.03 → 0.26 mm³ | §3 |
| abs Z at peak | 25 Ω → 20.5 Ω | §3, Fig. 9 |
| pulse-echo setup | Olympus 5800PR, 12.5 µJ, 50 Ω, 20 dB attenuator | §3 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H ceramic | CTS3203HD, CTS | composite pillars | ρ 7820, c 4732 m/s, Z 37.0 MRayl, ε33S 1200, kt 0.53 | Table 2 |
| piezo | 1-3 PZT-5H/epoxy composite (58 %) | in-house | active layer | ρ 4325, c 3835 m/s, Z 16.59 MRayl, ε 741.4, kt 0.69, 278 µm | Table 2, §2.2 |
| epoxy-adhesive | Epo-tek 301 + LP-3 | Epoxy Technology + Thiokol | kerf filler | ρ 1163, c 2635 m/s, Z 3.06 MRayl | Table 2 |
| lens | Epo-tek 301 | Epoxy Technology | concave lens + 6.5 mm standoff | ρ 1150, c 2650 m/s, Z 3.05 MRayl, 3.6 dB/mm at 3.5 MHz | Table 2, §3 |
| epoxy-adhesive | Epo-tek 301 | Epoxy Technology | edge bond to brass, backing ring | 24 h RT cure | §2.3 |
| conductive | Cr/Au sputtered 500/5000 Å | not reported | electrodes, ground to housing | — | §2.3 |
| silicone-encapsulant | RTV664 silicone | Momentive | press-focus mould | heated to 100 °C | §2.3 |
| backing | air | — | backing | max transmit | §2.3 |
| housing-3dprint | lens mould | ROKIT 3DISON MULTI printer | lens casting mould | lapped off after cure | §2.3 |
| other | brass cylinder (10 mm ID) | not reported | housing + ground | — | §2.3 |
| cable-connector | SMA connector, 160 µm wire | not reported | signal | — | §2.3 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — abs Z ≈ 20 Ω at 6.8 MHz is low but within what the STHV748 can drive in short bursts; peak current at ±90 V into ~20 Ω is ~4.5 A, close to the STHV748 output-current limit, so start at lower HV or add a series resistor/shunt inductor tuning. Air backing gives ~25 % bandwidth — OK for focused C-scans, mediocre axial resolution. The AD8334 receive side needs a T/R switch; the 64 MHz ADC samples 7 MHz comfortably. The lens trick (curved bowl + fast epoxy lens) is directly reusable with a commercial curved PZT bowl instead of a press-focused composite.

## Gaps / not reported
Epo-tek 301/LP-3 mixing ratio, poling/re-poling after press focusing, C0, insertion loss, kPa/V transmit sensitivity, yield of press focusing.
