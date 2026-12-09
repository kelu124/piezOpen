# Literature review — DIY / low-cost piezoelectric immersion transducers (1–10 MHz)

Living document. Sources are listed in [`data/articles/INDEX.md`](../data/articles/INDEX.md) and
[`data/projects/INDEX.md`](../data/projects/INDEX.md). Per-paper notes are in `literature/<key>.md`, build guides
in `guides/<key>.md`. Statements marked *inference* are ours, not the papers'.

## 1. Scope and state of the field
Open, reproducible transducer builds are rare. The search for this review (2026-12) found **no hobbyist build of
a MHz imaging transducer or array**: the open hardware projects ([projects index](../data/projects/INDEX.md))
are electronics (echOmods, un0rick, lit3rick, Dhvani, Open-LIFU), sub-MHz echosounders, or airborne 40 kHz
arrays. The closest thing to an open manufacturing guide is **open-UST** (Roberts 2023), which says so itself:
"an open-source instructional guide for ultrasound transducer array manufacture does not exist". Everything else
is academic work at varying levels of detail.

## 2. Comparison of reviewed sources

| Key | Type | f | Piezo (off-the-shelf?) | Matching | Backing | Focus | Special tools | Guide |
|---|---|---|---|---|---|---|---|---|
| roberts2023openust | 256-el ring (16 × 16 linear) | 1.2 MHz | APC PZT 850 bars 1×1×10 mm (yes) | W-epoxy 86.7 wt%, 6.7 MRayl, λ/4 @2 MHz | W-epoxy 80.8 wt%, 24 mm | none (elevation height) | FDM (PLA+PVA), vacuum chamber | [✓](../guides/roberts2023openust.md) |
| sunol2018immersion | single | 2.0 MHz | APC 850 Ø10×1 disc, wrap-around (yes) | Weicon MS-1000 epoxy 4.3 MRayl, 0.45 mm | air (paraboloid) | flat | lathe | [✓](../guides/sunol2018immersion.md) |
| leaoneto2021superresolution | single | ~3 MHz | PZT-5A Ø25 (yes) | GY279 epoxy | W + Araldite AW106 | core-shell ball lens | FDM | [✓](../guides/leaoneto2021superresolution.md) |
| kim2023rapid | single | 0.59 MHz | STEMiNC PZT-5A 3.5 mm plate (yes, diced) | 25 vol% Al₂O₃ / Epotek 301, moulded in housing | air or 11 vol% W-epoxy | flat | FDM, centrifuge | [✓](../guides/kim2023rapid.md) |
| stevenson2025fresnel | single (FUS) | 1.5 MHz | Ferroperm Ø25 discs, lapped | — (lens) | microballoon-epoxy (≈ air) | mSLA Fresnel lens f/1 | resin printer | [✓](../guides/stevenson2025fresnel.md) |
| lee2022fpcb | 32-el linear | 1.4 MHz | CTS PZT-5H 1 mm plate, diced | flex PCB (PI/Cu 85/15), ~6 MRayl | none | flat | dicing saw, ACF press | [✓](../guides/lee2022fpcb.md) |
| zhu2022gradient | single | ~3 MHz | PZT-5H / PMN-PT | gradient nano-W / Epotek 301 | — | flat | — | todo |
| smets2026opensource | single | 0.4 MHz | Thorlabs PA25FEW (yes) | — | Thorlabs TS10 epoxy | — | resin printer | todo |
| jang2016double | single | 7 MHz | custom 1-3 composite | — | — | press-focus + lens | — | todo |
| randad2018renal | single/lens | 0.17–1 MHz | PZ36 | Al₂O₃/W epoxy | PU foam | printed (holographic) lens | Objet printer | todo |
| joyce2014crossed | row-column 2D | ~5 MHz | 1-3 composite | flex PI | — | — | dicing saw | todo |
| woerdman2023neurostimulator | 2D 16×16, 30×30 | 4 MHz | PZT-5A 510 µm sheet (yes) | — | — | — | dicing saw, ACF | todo |
| xue2023vagus | 2D 256-el | 2 MHz | PZT / PMN-PT | — | air | — | dicing saw | todo |
| li2020sparse | sparse 2D 79-el | 2 MHz | 1-3 / PZT fibre | — | — | — | — | todo |
| angerer2020singlefibre | 157 × module (USCT) | 2–2.5 MHz | PZT fibres in polymer | TMM4 | cast | — | — | todo |
| kratkiewicz2019photoacoustic | sparse 50-el (RX) | 5 MHz | commercial elements | — | — | — | FDM holder | todo |

## 3. Cross-cutting findings

### 3.1 Piezo element
- **Buy the thickness and you buy the frequency.** fr ≈ N_t/t with N_t ≈ 2000–2040 Hz·m for PZT 850/5A
  (roberts2023openust §2.2). Every off-the-shelf build picks a catalogue thickness: 1 mm → ~2 MHz.
- Soft PZT (850/5A/5H) is used for imaging and sensing. Soft PZT overheats under continuous drive
  (stevenson2025fresnel: the PZ29 device's lens melted).
- **Aspect ratio matters**: bars with w/t ≈ 1 couple lateral and thickness modes, giving several resonances and
  poor damping (roberts2023openust §2.2, §3.1). Keep w/t ≲ 0.6 for arrays, or use discs with D/t ≥ 10.
- Wrap-around electrodes (sunol2018immersion) and copper-shim tabs (kim2023rapid) both avoid soldering on the
  front face.

### 3.2 Matching layer
- Target Z: √(Zp·Zw) ≈ 6.9–7 MRayl (narrowband) or (Zp·Zw²)^(1/3) ≈ 4.2 MRayl (broadband, Desilets).
- **Recipes found**:
  - W-epoxy at 86.7 wt% (Araldite): 6.67 MRayl, 1317 m/s (roberts2023openust).
  - Al₂O₃ 25 vol% in Epotek 301: 4.8 MRayl, 2750 m/s (kim2023rapid).
  - Al₂O₃ 87 wt% in epoxy: 8.5–9.3 MRayl (lee2022fpcb).
  - Weicon MS-1000: 4.3 MRayl (sunol2018immersion).
  - Flex PCB at 85/15 PI/Cu: ~6 MRayl (lee2022fpcb).
- **Thickness control is the hard DIY step.** Methods seen:
  - blade-coat then compress between gauge-block glass plates (open-UST; ±13.6 µm, but the glass cracked);
  - mould inside the printed housing under a pressing block (kim2023rapid; no lapping);
  - cast thick and sand down (sunol2018immersion);
  - buy it as a flex PCB with a fab-controlled thickness (lee2022fpcb).
- A layer tuned **above** fr broadens the band (open-UST: λ/4 at 2 MHz on a 1.2 MHz element raised the −12 dB
  FBW from 70 % to 175 %).
- Matching layers took **half** the open-UST build time (2 of 4 months).

### 3.3 Backing
- Air (or microballoon epoxy) gives maximum sensitivity and a narrow band: therapy, flow, through-transmission
  (sunol2018immersion, stevenson2025fresnel, kim2023rapid type A).
- W-epoxy gives damping and bandwidth: 80.8 wt% / 24 mm thick (open-UST), 11 vol% / 32 mm (kim2023rapid type B:
  25 % → 43 % FBW, −36 % sensitivity). More tungsten raises impedance but **lowers** attenuation
  (roberts2023openust §2.3). A wedged or scattering rear face helps.
- Mass calculator for W-epoxy: [`scripts/tungsten_epoxy.py`](../scripts/tungsten_epoxy.py).

### 3.4 Focusing
- Flat elements: natural focus at D²/(4λ) (sunol2018immersion eq. 17).
- **Printed lenses**: StrongX resin is the lowest-loss consumer resin measured (3.4 dB/MHz/cm, c = 2483 m/s,
  stevenson2025fresnel Table 1). Standard "ABS-like" resin is 12 dB/MHz/cm. Fresnel lenses are
  frequency-specific; smooth lenses suit broadband imaging (*inference*). Data on FDM materials as lenses:
  ferri2019lens (not yet summarised).
- Elevation focusing by aperture height alone (open-UST: 10 mm, optimised by simulation).

### 3.5 Arrays: four DIY routes (*inference*, from the sources)
1. **Individual pre-cut bars** placed in a printed, dissolvable alignment mould, with conductive-epoxy fillets to
   a PCB (open-UST). No saw needed; pitch ≥ ~1.5 mm, so fine for ≤ ~1.5 MHz linear/ring arrays.
2. **Plate diced on tape and bonded to a flex PCB** (lee2022fpcb; woerdman2023neurostimulator). The flex is the
   interconnect and, at 3–5 MHz, can be the λ/4 layer. Needs a saw.
3. **Monolithic plate with electrodes patterned only on the flex** (pseudo-array; joyce2014crossed). No dicing,
   but more crosstalk.
4. **Commercial single elements in a printed holder** (kratkiewicz2019photoacoustic). Sparse, expensive per
   channel, but zero fabrication.

### 3.6 Electrical interface
- Element impedance spans orders of magnitude: Ø 25 mm discs measure 2–12 Ω at series resonance
  (stevenson2025fresnel); 1×10 mm bars measure ~1.1 kΩ (open-UST). Matching is by transformer
  (N1/N2 = √(Z1/Z2)) or a shunt inductor (open-UST has pads for 22 µH per channel).
- Ribbon cable gives −37 dB receive crosstalk (open-UST).
- Optimal single-pulse width tw = 1/(2fs) (sunol2018immersion eq. 16). Maps to the pulser's pulse-width setting.

## 4. Gaps
- No open, reproducible **MHz imaging** single-element build with pulse-echo bandwidth and sensitivity data.
- No validated DIY method for matching layers below ~150 µm (≥ 4 MHz).
- No free KLM tool in an open workflow (TODO: `scripts/klm.py`).
- Several key sources are paywalled or bot-blocked (see INDEX `not fetched`): Hu 2022/2023 (the $80 3D-printed
  1.5/3/6 MHz focused transducer), Eames 2008 (PZT-on-PCB 2D), the Roberts PhD thesis.
