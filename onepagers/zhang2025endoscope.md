# zhang2025endoscope — 64-element 5 MHz 2-2 composite endoscope phased array + TI EVM imaging platform (build log)

**Source:** Zhang, Chen, Yang, 2025, *arXiv preprint (submitted to Elsevier)*, arXiv:2507.18628 · PDF `data/articles/zhang2025endoscope.pdf` (not in git)
**Type:** array (linear/phased, 64 el.) + system (32-ch TI EVM platform) · **Band:** 5 MHz design (array not measured); platform tested with 5 MHz single probe and 7 MHz commercial array · **DIY relevance:** ★★☆

## In one sentence
A student build log of a 64-element 5 MHz 2-2 composite phased array (bought cut-and-filled composite, own matching/backing/electrodes/flex) plus a 32-channel TX7332 + AFE5832 EVM platform — valuable mainly for its documented failures: matching-layer casting, per-element electrode sputtering through a mask, and three failed ways to attach a flex PCB.

## Build intel
- **Piezo:** 2-2 piezocomposite bought cut-and-filled from Xinwei Electronic (Baoding, China); element pitch 0.17 mm, width 0.14 mm, length 10 mm, thickness 0.295 mm, total length 10.88 mm (Table 1). Thickness from t = λ/2 = C_L/(2f0) (§3). *Inference:* 0.295 mm at 5 MHz implies C_L ≈ 2950 m/s for the composite; kerf = 0.17 − 0.14 = 0.03 mm.
- **Electrodes & wiring:** supplier could not deliver separate per-element electrodes, so they sputtered them: laser-cut stainless-steel mask matching the element pitch + a hollow stainless holder of composite thickness, everything cleaned with alcohol, double-sided tape to fix holder on a glass slide, mask aligned under a microscope, magnetron sputter 30 mA for 120 s (§3). Mask could not be made wide enough (steel deforms), so two sputter runs were needed; failures: dirty surface, loose fixing, no top/bottom continuity between runs (Fig. 6).
- **Interconnect (failures):** elements too narrow to solder wire → custom FPC (Fig. 7). (1) epoxy bond under pressure after microscope alignment: ~half of electrodes did not conduct; (2) pre-tinned FPC with solder paste + hot press: solder balls too large → bridging, and the sputtered silver electrodes peeled on heating; (3) mechanical pressure from structural parts: never verified (device destroyed in an accident), final demo held with tape, not waterproofed (§3).
- **Backing:** tungsten powder : epoxy 4:1 by mass (following Darmawan, ~1 µm particles), stirred, vacuum-stirred 10 min to degas, poured in PTFE mould, cured 120 °C for 2 h (§3). Z/attenuation not reported.
- **Matching layer(s):** single epoxy λ/4 layer, c = 2450 m/s → 0.12 mm design (§3). Attempts: (1) doctor-blade on glass: hard to demould, uneven, bubbles (no degassing, low surface energy); (2) spin coat 1000 rpm 2 min: still uneven and cannot reach 0.12 mm; (3) **press method that worked:** epoxy on glass pre-coated with Rain-X water repellent, two 0.12 mm alumina flakes as spacers, second glass pressed on top (§3).
- **Lens / focusing:** none built for the 64-el probe (electronic steering only) (§3).
- **Platform:** TI TX7332EVM (32 ch three-level pulser up to ±100 V, 0.3–1.2 A, integrated T/R switches) + AFE5832EVM (32 ch VCA + 12-bit 80 MSPS ADC, LVDS) + TSW1400EVM capture + HSDC Pro (§2, Fig. 1–3). Tested with a 5 MHz single probe (3-cycle burst) and a Genosound 80-el 7 MHz linear array (0.48 mm pitch, 32 el. connected, 6-cycle burst) imaging a copper wire in a water tank (§2).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency (64-el design) | 5 MHz design, not measured | §3 |
| −6 dB bandwidth | not reported | — |
| insertion loss / sensitivity | not reported | — |
| platform imaging | B-mode of copper wire with 7 MHz commercial array (qualitative) | §2, Fig. 4–5 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | 2-2 piezocomposite (cut-and-fill) | Xinwei Electronic, Baoding, China | active layer, 64 el. | pitch 0.17 mm, width 0.14 mm, t 0.295 mm, 5 MHz | Table 1, §3 |
| backing | tungsten-epoxy 4:1 by mass | not reported | backing block | vacuum-degassed, 120 °C 2 h cure in PTFE mould | §3 |
| filler-powder | tungsten powder | not reported | backing filler | ~1 µm (per Darmawan) | §3 |
| matching | epoxy resin | not reported | λ/4 matching layer | c 2450 m/s, 0.12 mm design | §3 |
| other | Rain-X water repellent | ITW Global Brands | release agent on glass for pressed matching film | — | §3 |
| other | alumina flakes 0.12 mm | not reported | thickness spacers for pressed film | 0.12 mm | §3 |
| conductive | sputtered electrodes (silver per text) | magnetron sputter | per-element electrodes | 30 mA, 120 s; peel when heated | §3 |
| cable-connector | flexible printed circuit (FPC) | custom design | element fan-out | epoxy-pressure bond ~50 % open | §3, Fig. 7 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Same architecture class as ours (TX7332 ±100 V three-level pulser + integrated T/R vs STHV748 ±~90 V; AFE5832 VCA+ADC vs AD8334+AD9633), so a 5 MHz composite array of this kind is in band and drivable directly; only 4 channels on our stack means multiplexing or sub-aperture use. Tiny 0.14 mm × 10 mm elements have low C0 and high impedance, so expect weak receive into the AD8334 unless cable is short or per-element tuning is added. The pressed-epoxy matching trick and W-epoxy 4:1 backing transfer directly to single-element builds.

## Gaps / not reported
Composite material/volume fraction, epoxy brands, backing Z and attenuation, electrode metal thickness, element C0/impedance, any acoustic measurement of the 64-el probe (destroyed before testing), cable type.
