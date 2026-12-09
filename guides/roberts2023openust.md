# Build guide — open-UST 16-element linear module, 1.2 MHz (after Roberts et al. 2023)

> A summary of [roberts2023openust](../literature/roberts2023openust.md) and the open-UST manufacturing docs
> (`data/projects/openust/docs/*.md`, sources cited as `docs/<page>`). Values come from the paper or docs unless
> marked *inference*. The full instructions, including photos and tooling STLs, are in the open-UST repo; this
> guide gives the sequence and the numbers that matter.

## What you get
| Parameter | Value | Source |
|---|---|---|
| Elements / module | 16, pitch 2.54 mm | Table 1 |
| Element | PZT 850 bar, 1 (w) × 1 (t) × 10 (elevation) mm | §2.2 |
| Centre frequency | 1.22 MHz (TX impulse), −6 dB FBW 53 % | Table 2 |
| Opening angle / elevation beamwidth | 55° / 16 mm | Table 2 |
| Impedance at resonance | ~1.1 kΩ, −9° | Table 2 |
| Full system | 16 modules → 256-element, 220 mm ring | §2.1 |

## Bill of materials (per the paper and docs)
| Item | Spec | Source | Off-the-shelf alternative |
|---|---|---|---|
| PZT bars | APC International item 689, PZT 850, 1×1×10 mm, silver electrodes, polarity mark | §2.2 | Steminc / PI Ceramic bars of the same size |
| Tungsten powder | grade not reported in the paper | §2.3 | any fine (1–10 µm) W powder (*inference*) |
| Epoxy | Araldite Standard (resin + hardener) | §2.3 | any slow-cure 2-part epoxy; re-measure c and Z (*inference*) |
| Conductive epoxy | MG Chemicals 8331 (8331-14G) | docs/rear-electrode-connection | — |
| Acoustic coating | Aptflex F7 polyurethane, 6:1 by weight | docs/acoustic-coating | RTV silicone / PU of Z ≈ 1.5 MRayl (*inference*) |
| Rigid coating | Glass Cast 10 epoxy + pigment; Loctite EA9455 cable seal | docs/rigid-coating | — |
| PCB bond | Loctite 3090 | docs/pcb-housing-assembly | — |
| PCBs | 2-layer FR4 1.6 mm, immersion silver: module interconnect, matching (22 µH pads), DL5 breakout | hardware-distribution/circuit-boards | — |
| Cable | 3M 3659 34-way screened round ribbon | technical-datasheets | micro-coax (lower crosstalk, higher cost) |
| Connector | Samtec header + IDC; ITT Cannon DL5-260P plug | docs | whatever your AFE uses |
| Filament | PLA (housing, tooling), PVA (sacrificial moulds) | §1.1 | — |
| Shield | adhesive copper foil, polyimide tape | docs/electromagnetic-shielding | — |
| Hardware | M3 threaded inserts, M3/M5 screws, hex nuts, heatshrink | docs | — |

## Tools
FDM printer able to print PVA, vacuum chamber (< 5 mbar), stereo microscope, micrometer, balance (0.01 g),
scalpel, P2000 paper, steel gauge blocks and glass plates, the custom tooling STLs (`hardware-distribution/custom-tooling`,
`transducer-module`), soldering iron, heat gun.

## Steps
1. **Inspect and sort the PZT** (docs/pzt-element-preparation): scrape overhanging electrode off the edges, which
   adds about 22 µm to the measured thickness. Measure t and w (measured: t = 999 ± 8 µm, w = 1000 ± 20 µm, N = 288).
   Store bars in a gridded tray with IDs and sort them by width into batches of 20.
2. **Matching layer** (docs/matching-layer-deposition):
   - Print a PVA deposition mould with slot widths calibrated to the batch.
   - Lightly abrade the *front* electrode (the face without the polarity mark) with P2000 and clean it with IPA.
   - Place the bars front-up, all with the same polarity.
   - Mix W-epoxy at **86.7 wt% W**: 25.98 g W, 2.18 g resin, 1.74 g hardener per 5 mL. Mix resin and hardener
     5 min, then add the W and mix 15 min.
   - Blade-coat in **one stroke at ~0.6 mm/s**.
   - Compress with a greased glass lid resting on gauge blocks, tightening the screws a quarter turn at a time.
     Cure 24 h.
   - Dissolve the PVA mould in room-temperature water (~36 h). Trim each bar flush with a scalpel.
   - Check the layer thickness as matched minus unmatched thickness. Target **165 µm** = λ/4 at 2 MHz with
     c = 1317 m/s.
3. **Expose the front electrode**: cut the matching layer back at one end of each bar on the custom trimmer.
4. **Housing and PCB** (docs/pcb-housing-assembly):
   - Print the PLA housing. Dissolve its PVA supports and fit the M3 inserts.
   - Solder the header to the interconnect PCB.
   - Level the housing on the base plate to within 25 µm, then bond the PCB to it with Loctite 3090.
5. **Align the elements** (docs/pzt-element-alignment):
   - Print a PVA alignment mould.
   - Abrade the rear electrode and fix each bar into its slot with a thin coat of washable PVA glue, matching
     layer down.
   - Dab PVA glue over the exposed front electrode so the backing cannot bond to it.
6. **Rear electrode connection** (docs/rear-electrode-connection):
   - Mix 0.5 g + 0.5 g MG 8331 and thin it with 0.1 g acetone. It stays usable for about 15 min.
   - Apply with a sewing needle to form a fillet from each PCB pad to its rear electrode. Cure 24 h, then check
     continuity.
   - **Never use solvents near the PVA mould.**
7. **Backing** (docs/backing-layer-casting):
   - Mix W-epoxy at **80.8 wt% W**: 153.79 g W, 20.30 g resin, 16.24 g hardener per 42 mL (enough for 4 modules).
   - Pack it into the wedged scattering structure first, then overfill the cavity and scrape it flush.
   - Cure 24 h, then dissolve the alignment mould (~36 h).
8. **Front electrode connection**: conductive-epoxy fillets from the PCB pads to the exposed front electrodes.
   Trim any overhang flush.
9. **Shielding** (docs/electromagnetic-shielding): polyimide tape over the PCB, then copper foil cut from the
   printed templates. Solder 4 twisted bundles of cable braid to the foil.
10. **Rigid coating** (docs/rigid-coating):
    - Seal the cable entry with EA9455.
    - Assemble the PVA split mould. Inject Glass Cast 10 (44.68 g resin, 20.11 g hardener, 6.48 g pigment per
      60 mL) through a 15 ga needle and cure 24 h.
11. **Acoustic coating** (docs/acoustic-coating):
    - Mix Aptflex F7 at 36 g A + 6 g B per 2 modules. It has a 20 min working time; work in a fume hood.
    - Vacuum-degas the mix, inject it around the sides, then coat the front face. Scrape it to about **400 µm**
      and pick out any trapped air between the elements with a needle. Cure 48 h.
12. **Finish** (docs/finishing): dissolve the moulds (~36 h), trim the flashing and fit heatshrink strain relief.

## Design numbers
- Matching impedance target: √(31.5 · 1.5) = 6.87 MRayl. The 86.7 wt% W-epoxy reaches 6.67 MRayl at 1317 m/s.
- λ/4 = c/(4f) = 1317 / (4 · 2 MHz) = 165 µm. Tuning the layer to **2 MHz rather than 1.22 MHz** deliberately
  boosts the high-frequency content; it raised the −12 dB FBW from 70 % to 175 % (§3.2).
- Backing at 80.8 wt% W balances impedance (damping) against attenuation, since more W means less loss (§2.3).
- The masses for other volumes come from `tungstenPolymerRatio` (Matlab), which the docs reference but the repo
  does not contain. Use [`scripts/tungsten_epoxy.py`](../scripts/tungsten_epoxy.py) instead
  (`python3 scripts/tungsten_epoxy.py <mL> <wt%>`). It reproduces both docs recipes to within ~1 % using
  ρ_W = 19.17 and ρ_epoxy = 1.075 g/cm³, solved from the recipes. The W volume fraction is ≈ 19 % for the backing
  and ≈ 27 % for the matching layer.

## Testing (as the paper did)
- Impedance after backing casting, in water (HP 4193A). A cheaper instrument such as a NanoVNA or an impedance
  analyser is enough to reject bad modules early (*inference*).
- TX impulse: 80 ns pulse into a 200 µm PVDF needle hydrophone.
- Field scans, then watershot transmit–receive with a 1-cycle, 1.4 MHz, 80 V tri-state pulse.

## Hooking it to the pulser/AFE
- 80 V tri-state single-cycle drive was used; a ±80–90 V STHV748-class pulser is equivalent (*inference*).
- Elements are about 1.1 kΩ at resonance. The 22 µH per-channel inductor footprint on the matching PCB can be used
  to tune out the cable capacitance (*inference*: compute L = 1/(ω²·C_total) with C_total measured at the plug).
- Receive crosstalk of −37 dB comes from the ribbon cable. For an AD8334 front end, use short cables or micro-coax
  if crosstalk matters.

## Pitfalls reported
- The composite's viscosity cracked the glass plates during compression. Use thicker glass, spread the clamping
  load over a larger area, or blade-coat thinner (§ docs note).
- Solvents dissolve the PVA moulds and leave a PVA film on the electrodes that prevents bonding.
- w/t ≈ 1 couples the lateral and thickness modes, so the element has several resonances and the backing damps
  it poorly.
- Matching layers took about 2 of the 4 months. Without them the −6 dB FBW drops from 53 % to 39 %, and the low
  frequencies are unaffected.

## Deviations / upgrades for piezOpen (*inference*)
- **Single-element variant**: the same stack (W-epoxy matching layer, W-epoxy backing, PU coating) on one larger
  plate or disc is a simple first build. See `guides/SINGLE_ELEMENT.md` (to write).
- **Higher frequency (3–5 MHz)**: bars 0.4–0.6 mm thick and ≤ 0.6·t wide to avoid mode coupling (w/t ≤ 0.6).
  Above 1–2 MHz the 1 mm off-the-shelf minimum width makes this a dice-a-plate job.
- Fill the kerfs with a lossy epoxy to damp the lateral modes, as the paper suggests (§3.1).
