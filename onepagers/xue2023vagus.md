# xue2023vagus — Air-kerf PZT 2-D arrays flip-chip bonded to PCB/FPCB with ACF (MSc thesis)

**Source:** C. Xue, 2023, *MSc thesis, TU Delft* (repository uuid:fae0f59e-7c40-4d6b-b8bd-ca683c51e49d), doi not reported · PDF `data/articles/xue2023vagus.pdf` (not in git)
**Type:** array (2-D, 256 el. 2 MHz; dual-band 2/4 MHz) · **Band:** 1.7–3.4 MHz measured · **DIY relevance:** ★★☆

## In one sentence
A hands-on record of building 2-D PZT arrays without kerf filler: buy pre-electroded PZT-5A plates, laminate anisotropic conductive film (ACF), pre-dice the back 20 %, flip onto a via-in-pad PCB, dice through from the top, ground with Al foil + silver paste, parylene-coat — with dicing-saw recipes, the many ways pillars fell off, and why PMN-PT failed.

## Build intel
- **Piezo:** PZT-5A plates from PIEZO.COM, pre-sputtered electrodes: 2 MHz = 1016 µm, 4 MHz = 495 µm (490 µm in §4.4); PMN-0.3PT <001> 2.13 MHz, 890 µm from JFE Mineral (§4.1). c used: PZT 4350 m/s, PMN-PT 4601 m/s (§5.2.1).
- **Electrodes & wiring:** (a) pressure-sensitive ACF Adhesive Research ARclad 9032-70 (acrylic, 25 µm, RT, roller or die-bonder) — weak; **pre-bonding on a 50 °C hotplate** made it hold all 256 pillars (§4.3.1, Fig. 4.3); (b) thermocompression ACF HS HighTech TFA22023-30 (3 µm Au-plated beads, 25 µm): pre-bond 80 °C / 0.2–3 MPa / 3–5 s, final 180 °C / 50–150 MPa / 20 s (§4.1). 180 °C kills PMN-PT (Tc ~140 °C) (§4.3.1). On the 1.14 mm inner array: 50 MPa ≈ 6.7 kg OK, 8 kg cracked PZT, 15 kg crushed it through the FPCB (§4.4.2). Ground: thin Alfa Aesar silver paste brushed on Al foil, array laid face-down (keeps paste out of kerfs), 93 °C / 15 min hotplate or RT 24–48 h; tungsten wire leads glued with silver paste (§4.1, §5.2.1).
- **Backing:** none added — copper-filled via-in-pad PCB (8-layer rigid, 1.6 mm; PCBWay) or 4-layer FPCB (Beton tech) acts as backing; author blames high-Z copper vias for lost output and suggests hollow vias (≤6-layer boards) for air backing (§3.3, §5.3, §6.2.1). Thesis states both "16 mm" and "1.6 mm" board thickness (§5.3) — *contradiction; 1.6 mm per §4.3.1 stack-up*.
- **Matching layer(s):** none built; suggested options: AZ31B Mg alloy 10.36 MRayl, W/EpoTek 301-2 mixes, parylene C (§6.2.1).
- **Housing & sealing:** parylene C by CVD (690 °C vaporiser, 2–3 h; 5 µm on prototype 2) chosen over PDMS: PDMS (3D-printed 3 mm mould, 1 h vacuum degas, 120 °C 1 h) gave uncontrolled thickness and bubbles appeared in water as the device cracked (§4.1, §4.3.1, §4.4.2).
- **Array specifics:** P1: 8 × 32 = 256 el., 2.78 × 11.42 mm aperture, pitch 360 µm, 310 µm pillars, 50 µm kerf (40 µm blade, Disco DAD3240, blade Z09-SD2000-Y1-60) — aspect ratio ~3–4, kerfs air-filled for higher keff (§3.2, §4.3). PCB min pad 250 µm + 100 µm gap limits pitch to ~350 µm (§3.3.2). P2 flex: inner 6 × 6 at 195 µm pitch (4 MHz), outer 2 MHz ring at 350 µm (§4.4).
- **Dicing recipes:** pre-dice 200 µm (20 %) at 20 000 rpm, 0.8 mm/s (Table 4.1); lab SOP for bulk PZT (30 000 rpm, 6 mm/s, 1 L/min) rips off unfilled pillars (§4.3.1). What worked: 3 sub-passes with slowest spindle/feed on the last, and **double-pitch** (cut at 720 µm, then split each pillar) → 100 % pillar retention, <5 % clustering (§4.3.1, Fig. 4.6). P2 inner array: 100 µm back cut 20 000 rpm 4 mm/s, then 2 × 200 µm at 2 mm/s/20 000 rpm and 0.8 mm/s/15 000 rpm (Table 4.3). Set depth with 50–100 µm extra margin: 9 µm uncut web left by tape/PCB height errors (§4.3.1).
- **Process tips & pitfalls:** coolant jet pushes pillars over (left side of the cut worst); drying on a 50 °C hotplate worsened clustering (§4.3.1). Align pre-dice and final kerfs — no common fiducial caused misalignment (§4.3.1). PMN-PT best cut 15 000 rpm / 0.1 mm/s / 0.5 L/min, but arrays never survived; silver-paste cures at 93 °C (5×15 min) + 80 °C epoxy depoled it (Trt 80 °C) → use RT cure (§4.3.3, §5.2.1). Die-bonder tip 1 mm min. could not pick 0.73 mm blocks (§4.4.2).
- **Electrical:** impedance only plotted (Keysight E4990A, Fig. 5.2); no matching (§5.2.1).

## Measured performance
| quantity | value | locator |
|---|---|---|
| fr 2 MHz PZT: bulk / array | 2.3 MHz / 1.68 MHz | Table 5.1 |
| fr 4 MHz PZT: bulk / array | 4.56 MHz / 3.34–3.4 MHz | Table 5.1, §5.2.3 |
| peak pressure, bulk PZT 2 MHz | 263 kPa at ~8.7 mm | Table 5.2 |
| peak pressure, bulk PMN-PT | 54.7 kPa (90 kPa at side lobes) | Table 5.2, §5.2.1 |
| peak pressure, 256-el. array (all elements in parallel) | 176 kPa at 9–11 mm | Table 5.2 |
| peak pressure, 4 MHz inner 6 × 6 array | 1.14 MPa at 1.2 mm | Table 5.2 |
| drive | 20 V sine, 20 cycles, Rigol DG4202 | §5.1 |
| bandwidth / insertion loss | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5A plate | PIEZO.COM | array active layer | 1016 µm (2 MHz), 495 µm (4 MHz), pre-electroded | §4.1 |
| piezo | PMN-0.3PT <001> crystal | JFE Mineral | trial active layer | 890 µm, Tc ~140 °C, Trt 80 °C, brittle | §4.1, §5.2.1 |
| conductive | pressure-sensitive ACF | Adhesive Research ARclad 9032-70 | RT flip-chip bond | 25 µm acrylic, needs 50 °C assist | §4.1, §4.3.1 |
| conductive | thermocompression ACF | HS HighTech TFA22023-30 | flip-chip bond | 25 µm, 3 µm Au beads, 180 °C 50–150 MPa | §4.1 |
| conductive | silver paste | Alfa Aesar | ground plane bond, wire attach | 93 °C 15 min or RT 24–48 h | §4.1, §5.2.1 |
| conductive | aluminium foil | not reported | common top ground | not reported | §4.1 |
| cable-connector | tungsten wire | not reported | ground/signal leads | glued with silver paste | §4.1 |
| silicone-encapsulant | parylene C | CVD in-house | encapsulation | 5 µm, 2.5 MRayl | §4.4.2, §6.2.1 |
| silicone-encapsulant | PDMS | not reported | rejected encapsulant | 120 °C 1 h cure, bubbles in water | §4.1, §4.3.1 |
| epoxy-adhesive | EpoTek 301-2 (written "301-2f") | Epoxy Technology | mount device on glass for test | cured 80 °C | §5.1, §5.2.1 |
| other | 8-layer rigid PCB, via-in-pad | PCBWay | interconnect + de facto backing | 1.6 mm, Cu-filled vias | §3.3 |
| other | 4-layer flexible PCB | Beton tech | dual-band interconnect | 36 × 22 mm | §3.3, §4.4 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 2–4 MHz is in band; the thesis drove only 20 V sine bursts, so a ±90 V STHV748 pulse would give much more pressure but risks the weak ACF bonds and unfilled pillars. 310 µm × 310 µm × 1 mm PZT-5A pillars have C0 of order 1–2 pF each: single-element receive into an AD8334 needs a preamp, and with only 4 channels the realistic use is grouping pillars into a few sub-apertures. The ACF + pre-dice + double-pitch dicing recipe is the transferable part; add kerf filler and a real backing for pulse-echo work.

## Gaps / not reported
Bandwidth, pulse-echo response, element impedance, crosstalk, ACF contact resistance; final P1 dicing parameters only in figure images; "8.7 µm"/"10 µm" focal distances in §5.2 text are *typos for mm* (Table 5.2).
