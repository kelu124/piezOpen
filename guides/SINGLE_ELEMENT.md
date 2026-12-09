# Synthesis guide — off-the-shelf single-element immersion transducer, 1–10 MHz

> This guide **combines** the per-paper guides into one recommended route. Each choice cites the paper it comes
> from. Combining steps from different papers is itself *inference*: build one, measure it, and update this
> page.

## 0. Pick the variant
| Use | Backing | Matching | Focus | Based on |
|---|---|---|---|---|
| A. Bench test of the pulser/AFE, through-transmission | air | 1 epoxy layer | flat | [sunol2018immersion](sunol2018immersion.md) |
| B. Pulse-echo imaging (default) | W-epoxy | 1 W- or Al₂O₃-epoxy layer, moulded | flat | [kim2023rapid](kim2023rapid.md) + [roberts2023openust](roberts2023openust.md) |
| C. Focused pulse-echo | as B | as B | printed smooth lens | B + [stevenson2025fresnel](stevenson2025fresnel.md) |

## 1. Choose frequency → part numbers
PZT-5A/850 discs, N_t ≈ 2000 Hz·m (roberts2023openust §2.2), so t ≈ 2.0 mm / f[MHz].

| f target | disc thickness | suggested Ø | near field D²/(4λ) in water | λ/4 Al₂O₃-epoxy (2750 m/s) | λ/4 W-epoxy 86.7 wt% (1317 m/s) |
|---|---|---|---|---|---|
| 1 MHz | 2.0 mm | 20–25 mm | 68–105 mm | 690 µm | 330 µm |
| 2 MHz | 1.0 mm | 10–12.7 mm | 34–54 mm | 340 µm | 165 µm |
| 3.5 MHz | 0.57 mm | 10–12.7 mm | 59–96 mm | 200 µm | 94 µm |
| 5 MHz | 0.40 mm | 6–10 mm | 30–84 mm | 140 µm | 66 µm |
| 10 MHz | 0.20 mm | 3–6 mm | 15–61 mm | 70 µm | 33 µm |

(Table values: *inference*, computed with c_water = 1480 m/s.) Keep D/t ≥ 10 so the thickness mode stays clean
(see the transducer-design skill). Catalogue discs from Steminc, APC, PI Ceramic or CTS come in most of these
thicknesses; prefer **wrap-around electrodes** (sunol2018immersion).

**Recommendation for a first imaging build: 3.5 MHz, Ø 10–12.7 mm** (*inference*). It sits in the middle of the
band, the parts are cheap, an Al₂O₃-epoxy layer of 200 µm can still be moulded, and the AD9633 samples it with
a large margin.

## 2. Bill of materials (variant B/C)
| Item | Choice | From |
|---|---|---|
| Disc | PZT-5A/850, thickness per table, wrap-around preferred | sunol2018immersion, kim2023rapid |
| Leads | 25 µm Cu shim tabs bonded with fast epoxy, or solder on the wrap-around pads | kim2023rapid, sunol2018immersion |
| Coax | 50 Ω micro-coax or RG174, short | kim2023rapid |
| Matching | Epotek 301 (or any low-viscosity epoxy) + 25 vol% Al₂O₃ 0.3 µm, **or** Araldite + 86.7 wt% W | kim2023rapid, roberts2023openust |
| Backing | Araldite Standard + W powder, 80.8 wt% (or 11 vol%) | roberts2023openust, kim2023rapid |
| Housing | FDM PLA/PETG (mould + body), or SLA | kim2023rapid |
| Lens (C) | Liqcreate StrongX printed by mSLA | stevenson2025fresnel |
| Front coating | Aptflex F7 PU or RTV silicone, thin | roberts2023openust |
| Seal | RTV (DOWSIL 732) | kim2023rapid |

## 3. Build sequence (variant B)
1. **Measure the bare disc**: thickness (micrometer, after dressing the electrode edges, as open-UST found a
   +22 µm error) and impedance (NanoVNA or analyser). Record fr and fa.
2. **Print the housing as a mould** (kim2023rapid). Front cavity depth = t_disc + λ/4. For λ/4 < 300 µm, set
   the depth with a **feeler-gauge or shim spacer** under the pressing block rather than relying on FDM layers
   (*inference*).
3. **Wire the disc** (Cu shim tabs or wrap-around pads) and bond it into the housing.
4. **Mould the matching layer**: degas the mix (centrifuge or vacuum), fill the cavity, press with a
   silicone-faced block plus weight, and cure 16–24 h. Check thickness by measuring the stack minus the disc
   (open-UST method).
5. **Cast the backing**: mix W-epoxy (`python3 scripts/tungsten_epoxy.py <mL> 80.8`), pack it behind the disc,
   and angle or scatter the rear face (open-UST wedge). Thickness ≥ ~10 mm at ≥ 2 MHz (*inference*, from the
   attenuation figures in kim2023rapid Table 1).
6. **Seal** with RTV and add a thin PU or silicone front coating if the matching layer is porous or
   conductive (W).
7. **Re-measure impedance** at each step (stevenson2025fresnel Fig. 5 shows how fr moves as layers are added).

Variant C: bond a printed StrongX lens on the front instead of the plain front face. Make it smooth and concave,
R = F·(1 − c_w/c_L) ≈ 0.40·F, with a thin centre. Its Z of 2.98 MRayl partially matches.

## 4. Test
- Pulse-echo off a steel block or glass plate in water at the natural focus (flat) or at F (focused). Report fc,
  −6 dB FBW and ringdown.
- Through-transmission between two identical units (sunol2018immersion method) if no hydrophone is available.
- Drive with a single pulse of width 1/(2fc) (sunol2018immersion eq. 16).

## 5. Interface to the pulser/AFE (*inference*)
- C0 ≈ ε0·εr·A/t. Ø 12.7 × 0.57 mm PZT-5A (εr^T ≈ 1750) gives ≈ 3.4 nF free, ~1.7 nF clamped, so
  1/(ωC0) ≈ 13–27 Ω at 3.5 MHz. That is low impedance, so check the pulser's peak current and consider a
  series inductor or step-down transformer for 50 Ω.
- Small elements (Ø ≤ 6 mm at 5–10 MHz) move into the 100 Ω–1 kΩ range, where cable capacitance matters. Keep
  the coax short or tune with a shunt inductor (open-UST approach).

## 6. Open items
- Validate this combined recipe with a real build (owner).
- Pending sources that may change the recommendations: hu2022affordable (3D-printed 1.5/3/6 MHz focused,
  not fetched) and zhu2022gradient (gradient matching at 3 MHz).
