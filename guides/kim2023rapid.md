# Build guide — square PZT-5A transducer with matching/backing moulded in a 3D-printed housing (after Kim et al. 2023)

> A summary of [kim2023rapid](../literature/kim2023rapid.md). The paper builds a 590 kHz device; the
> **"Rescaling to 1–10 MHz"** section adapts it to piezOpen's range (*inference*, not validated by the paper).

## What you get (paper's device)
| Parameter | Type A (air) | Type B (W-epoxy) | Source |
|---|---|---|---|
| fc | 590 kHz | 590 kHz | §2 |
| Aperture | 21 × 21 mm flat | same | §2 |
| TX sensitivity | 3.3 kPa/Vpp | 2.1 kPa/Vpp | Abstract |
| −6 dB FBW | 25.3 ± 1.3 % | 43.3 % | Abstract, §3 |
| Build time | < 26 h | < 26 h | Abstract |

## Bill of materials
| Item | Spec | Source in paper | Off-the-shelf alternative |
|---|---|---|---|
| PZT plate | STEMiNC SM411 PZT-5A, 3.5 mm, diced 21×21 | §2.2 | buy pre-cut plates or discs at the target thickness |
| Electrodes | Cu shim 25.4 µm (ASTM B152) | §2.2 | Cu tape without adhesive |
| Bond epoxy | J-B Weld ClearWeld (fast, ~1 h) | §2.2 | any 5-min/1-h clear epoxy |
| Coax | Temp-Flex 50CX-41, 30 AWG, 50 Ω, 20 cm | §2.2 | RG178 / RG174 |
| Matching resin | Epotek 301 (low viscosity) | §2.2 | low-viscosity casting epoxy |
| Alumina | 0.3 µm, Pace Technologies, 25 vol% | §2.2 | polishing alumina 0.3–1 µm |
| Backing resin | FGCI Superclear (high viscosity) | Table 1 | Araldite Standard (as in open-UST) |
| Tungsten | 10–20 µm, Inframat 74MR-0006, 11 vol% | §2.2 | any 1–20 µm W powder |
| Housing | PLA, Ender 3 Pro | §2.2 | any FDM / SLA |
| Sealant | DOWSIL 732 RTV | §2.2 | acetic or neutral-cure RTV |

## Tools
FDM printer, centrifuge (2000 rpm) or vacuum chamber, a flat pressing block with a silicone face, a 500 g weight,
a diamond saw (optional), soldering iron.

## Steps
1. **Design and print the housing** with a front cavity of depth t_PZT + λ/4 (3.5 + 1.16 = 4.7 mm here), overflow
   channels at each edge, and a rear cavity (empty for type A, mould volume for type B). Print settings: 100 µm
   layers, 0.8 mm shell, 25 % infill, 200/50 °C.
2. **Prepare the PZT**: cut to size. Bond 25 µm copper shim to both faces with ClearWeld, leaving tabs sticking
   out. Solder the coax to the tabs (not to the ceramic).
3. **Mount the PZT** into the housing with ClearWeld, front face forming the floor of the front cavity.
4. **Matching layer**:
   - Mix Epotek 301 with 25 vol% Al₂O₃ (0.3 µm) and centrifuge at 2000 rpm for 3 min.
   - Transfer ~0.6 mL gently into the front cavity.
   - Press with the silicone-faced block under 500 g, and check that the excess comes out of the overflow
     channels.
   - Cure ~16 h at room temperature.
5. **Backing (type B)**: fill the rear cavity with Superclear + 11 vol% W (10–20 µm) using the same moulding
   approach, and cure. Skip this step for type A.
6. **Close**: fit the rear cap, seal all external gaps with DOWSIL 732, and trim the matching-layer overflow.

## Design numbers
- Matching λ/4 = c/(4f) = 2750/(4·590 kHz) = 1.16 mm.
- Matching Z = 4.8 MRayl, close to Desilets (Zp·Zw²)^(1/3) ≈ 4.2 MRayl.
- Backing Z = 5.7 MRayl with α = 25 dB/cm/MHz: 32 mm × 25 × 0.59 ≈ 470 dB of round-trip loss, so internal echoes
  are fully absorbed (*inference*). At MHz frequencies a much thinner backing suffices.
- Volume to mass for powder fills: m_powder = φ·V·ρ_powder, with ρ_Al₂O₃ ≈ 3.95 and ρ_W ≈ 19.3 g/cm³
  (*inference*). `scripts/tungsten_epoxy.py` works in weight %. Convert with
  w = φρ_W / (φρ_W + (1−φ)ρ_e), e.g. 11 vol% W ≈ 68 wt% with ρ_e = 1.1 (*inference*).

## Rescaling to 1–10 MHz (*inference*)
| f | PZT-5A t ≈ 2000/f | λ/4 alumina-epoxy (2750 m/s) | cavity depth |
|---|---|---|---|
| 1 MHz | 2.0 mm | 0.69 mm | 2.69 mm |
| 2.25 MHz | 0.89 mm | 0.31 mm | 1.20 mm |
| 3.5 MHz | 0.57 mm | 0.20 mm | 0.77 mm |
| 5 MHz | 0.40 mm | 0.14 mm | 0.54 mm |

- Below about 0.3 mm the FDM layer height (100 µm) is too coarse. Use a **shim or feeler-gauge spacer** under the
  pressing block to set the layer, or print the housing by SLA (25–50 µm).
- Sub-µm alumina keeps the particles well below λ even at 10 MHz.
- At high frequency use thinner coax and keep it short: C_cable can exceed C0 for small elements.

## Testing (as the paper did)
- KLM simulation first (BioSono KLM). Free alternatives exist: write a KLM in Python (a piezOpen TODO).
- Hydrophone at 29 λ with 1- and 10-cycle bursts. Pulse-echo off a reflector to check consistency between units.

## Hooking it to the pulser/AFE
- Large-area plates have low impedance at fr: they draw more current but are easy to drive. Check the pulser's
  current limit (*inference*).
- With the 25–43 % FBW, use multi-cycle bursts for therapy-style use, or 1-cycle pulses with type B for imaging.

## Pitfalls reported
- Epoxy is hydrophilic: the pressing block **must** have a hydrophobic face (silicone) or the layer tears when
  the block is removed.
- Remove bubbles from the alumina-epoxy before moulding (centrifuge).

## Deviations / upgrades (*inference*)
- Combine this method with open-UST's W-epoxy matching (86.7 wt%, 6.7 MRayl) for a closer-to-ideal single layer.
- Use a printed concave front cavity to mould a **focusing lens** in the same step. This needs a lens material
  with c ≠ water. A concave alumina-epoxy front would work as a lens, but it would no longer be a uniform λ/4
  layer, so put the lens on top of the matching layer instead.
