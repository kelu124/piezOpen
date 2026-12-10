# roberts2019flexuct — FlexUCT: first 4-element low-cost tomography prototypes

**Source:** Roberts, Martin, Cox, Treeby, 2019, *Int. Workshop on Medical Ultrasound Tomography* (KIT Scientific), pp. 53–66 · PDF `data/articles/roberts2019flexuct.pdf` (not in git)
**Type:** array (4-element segment) / material · **Band:** 2 MHz design · **DIY relevance:** ★★★

## In one sentence
The first prototype step towards open-UST (see `roberts2023openust`). It builds 4-element segments from 1×1×10 mm PZT bars using a milled steel-shim stencil for the matching layer, milled PVA alignment strips and a hand-mixed tungsten-epoxy backing. Two failures recorded here are worth learning from: the unmatched ground-contact strip, and an echo from the rear face of the backing.

## Build intel
- **Piezo:** PZT bars 1 mm thick × 1 mm wide × 10 mm elevation (Fig. 1). Thickness 1 mm was chosen for about 2 MHz assuming c = 4010 m/s (§2.2, ref. APC datasheet). Width 1 mm "so that the electrode area is large enough to easily terminate signal leads by hand-soldering" (§2.2). The 10 mm elevation was picked from k-Wave beamwidth sims as a compromise between slice thickness and near-field length (§2.2, Fig. 2). Supplier is not named in this paper.
- **W-epoxy characterisation:** samples from 72.5 to 95 wt % W. Sound speed was measured by through-transmission substitution in DI water and density by simplified hydrostatic weighing. The **sound speed is lowest at ~87.5 wt % W**. The Devaney model gets the trend right but not the values (§2.3, Fig. 3: c ≈ 1250–1750 m/s, Z ≈ 4–19 MRayl over that range at 2 MHz; read from the graph, *approx.*).
- **Matching layer:** target Z = √(30.5·1.5) = 6.76 MRayl → **86.9 wt % W**, c = 1317 m/s → λ/4 = 165 µm at 2 MHz (§3.1). *Note:* the 2023 paper quotes Zp 31.5 MRayl, 86.7 wt % and the same 1317 m/s.
- **Stencil deposition:** 1 × 8.5 mm slots cut with a 1 mm end mill in **0.2 mm steel shim**. The elements sit flush in an acrylic jig with 1 mm slots, the stencil is registered with pins, the composite is spread with a blade, the stencil is lifted off, and the layer cures at room temperature (§3.1, Fig. 5). 45 samples gave **150.9 ± 15.4 µm** (callipers) (§3.1). The paper rejected 3D-printed λ/4 standoffs because their thickness stops being repeatable as the target approaches the print layer height (§3.1).
- **Alignment mould:** 1×1×13 mm slots milled into a 1.5 mm 3D-printed PVA strip, which is bent and welded onto a PVA form. Milled slots have sharper corners than printed slots and aligned the elements better (microCT, Fig. 6) (§3.2). Elements are held with water-soluble PVA glue (§3.3).
- **Electrodes & wiring:** flat ribbon-cable leads pass through holes in an acrylic cable-guide plate and are **soldered to the rear electrodes**. A common ground goes to a **1.5 × 1 mm unmatched area** on the front electrode (§2.4, §3.3).
- **Backing:** **92.5 wt % W**, the highest that can be hand-mixed (above this, pressure and heat are needed). It is pushed into a PVA mould, 12 mm thick, cured at room temperature, and bonds to the PZT and the guide plate while encapsulating the leads (§3.3). Measured c = 1407 m/s (§4.4).
- **Housing & sealing:** all PVA moulds are dissolved in warm water. Aptflex F7 two-part PU (Z 1.5 MRayl) is cast in a printed PVA mould to give a uniform coating for waterproofing and insulation (§3.3, Fig. 7).
- **Electrical:** no electrical matching. Driven straight from a Verasonics Vantage-256 with a 3-cycle, 2 MHz, **30 V** tri-state pulse (§4.1).
- **Process tips & pitfalls:** (1) The unmatched ground strip radiates weakly, which shrinks the effective elevation, so the beamwidth was 9.5 mm against 7.1 mm predicted (§4.2–4.3, Fig. 9). (2) A burr on the stencil and surface tension at the layer edges gave uneven coverage. The fix proposed is larger slots plus a thicker layer lapped down after cure (§4.3). (3) The 92.5 % backing is not lossy enough: an internal echo arrives at 18.5 µs, matching a round trip through 12 mm at 1407 m/s (17.1 µs). Its spectrum sits below 1.2 MHz. The fix is a more absorbing backing (§4.4, §5), which is why open-UST moved to 80.8 wt % and 24 mm.

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | ~2 MHz ("transducer resonance") | §4.4 |
| −6 dB bandwidth | not reported | — |
| elevation beam angle std (4 elements) | 0.57° (1.1 mm at 110 mm) | §4.2 |
| elevation beamwidth at ring centre | 9.5 mm (predicted 7.1 mm) | §4.2 |
| matching-layer thickness | 150.9 ± 15.4 µm (N = 45) | §3.1 |
| crosstalk | negligible: undriven elements do not radiate | §4.3, Fig. 9 |
| backing sound speed (92.5 wt %) | 1407 m/s | §4.4 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT bar 1×1×10 mm | not named (APC datasheet cited) | element | c ≈ 4010 m/s assumed, Zp 30.5 MRayl | §2.2, §3.1 |
| filler-powder | tungsten powder | not reported | filler | — | §2.3 |
| epoxy-adhesive | epoxy resin matrix | not named | matrix for W composites | — | §2.3 |
| matching | W-epoxy 86.9 wt % | in-lab mix | λ/4 at 2 MHz | Z 6.76 MRayl, c 1317 m/s, 165 µm target | §3.1 |
| backing | W-epoxy 92.5 wt % | in-lab mix | 12 mm backing | c 1407 m/s, too little attenuation | §3.3, §4.4 |
| silicone-encapsulant | Aptflex F7 polyurethane | Precision Acoustics | front coating, waterproofing | Z 1.5 MRayl | §3.3 |
| housing-3dprint | PVA filament (sacrificial), PLA | not reported | moulds, strain relief clip | water-soluble | §3.2–3.3 |
| other | steel shim stock 0.2 mm | not reported | matching-layer stencil | 1 × 8.5 mm milled slots | §3.1 |
| other | acrylic | not reported | deposition jig, cable-guide plate | — | §2.4, §3.1 |
| cable-connector | flat ribbon cable | not reported | signal leads | — | §2.4 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Driven unmatched at 30 V from a Verasonics, so an STHV748 at ±30–90 V will easily drive it. The elements are 1 mm² × 1 mm bars with high impedance (about 1 kΩ at resonance per the 2023 follow-up), so receiving into an AD8334 needs an inductor or transformer for tuning plus T/R protection. With 4 elements per segment, one segment maps directly onto our 4 channels.

## Gaps / not reported
PZT grade and supplier; epoxy brand, cure time and tungsten particle size; attenuation figures; impedance spectra; bandwidth; sensitivity and insertion loss.
