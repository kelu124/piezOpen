# A Rapid Prototyping Method for Sub-MHz Single-Element Piezoelectric Transducers by Using 3D-Printed Components (Kim, Menichella, Lee, Dayton, Pinton, 2023)

Key: kim2023rapid · Source: Sensors 23(1):313, doi:10.3390/s23010313 (CC BY) · PDF: `data/articles/kim2023rapid.pdf`

## One-line summary
A 590 kHz, 21 × 21 mm square PZT-5A transducer made in **under 26 h**. The matching layer (and optionally the
backing) is moulded **directly onto the PZT, inside the 3D-printed PLA housing**, which serves as the mould. This
removes the separate grinding, lapping and bonding steps.

## Transducer type
Single element, flat, square aperture (8.3 λ). Below piezOpen's 1–10 MHz range, but the **method** carries over
directly. Two variants: type A air-backed and type B with W-epoxy backing.

## Materials (Table 1, §2.2)
- **Piezo**: PZT-5A plate, STEMiNC SM411, 3.5 ± 0.05 mm thick, diced to 21 × 21 mm with a diamond saw. Z = 31.2
  MRayl, c = 4000 m/s, kt = 0.45, ε/ε0 = 850.
- **Electrodes**: 25.4 µm copper shim (ASTM B152, McMaster) on both faces, bonded with J-B Weld ClearWeld fast
  epoxy (~1 h cure). 20 cm of 30 AWG 50 Ω micro-coax (Temp-Flex 50CX-41) soldered to the shim tabs, not to the
  ceramic.
- **Matching layer**: Epotek 301 + **25 vol% alumina (0.3 µm, Pace Technologies)**. c = 2750 m/s, Z = 4.8 MRayl,
  α = 5.3 dB/cm/MHz. λ/4 at 590 kHz = 1.16 mm.
- **Backing (type B)**: FGCI Superclear high-viscosity epoxy + **11 vol% tungsten (10–20 µm, Inframat
  74MR-0006)**, Z = 5.7 MRayl, c = 1900 m/s, α = 25 dB/cm/MHz, 32 mm thick.
- **Housing**: PLA, Ender 3 Pro FDM. 100 µm layers, 0.8 mm shell, 0.4 mm top/bottom, 25 % infill, 50 mm/s,
  200 °C nozzle / 50 °C bed. 8–12 g of filament per housing; 90–120 min print.
- **Seal**: DOWSIL 732 RTV.

## Process (§2.2, Fig. 1–2)
1. Print the housing and rear cap. The front cavity depth = PZT thickness + λ/4 = 3.5 + 1.16 = 4.7 mm, with
   overflow channels at the edges.
2. Dice the PZT. Bond copper shim electrodes to both faces with ClearWeld and solder the coax to the shims.
3. Bond the wired PZT into the housing with ClearWeld.
4. **Matching layer**: Epotek 301 + 25 vol% Al₂O₃, centrifuged 2000 rpm × 3 min to remove bubbles. Put
   ~0.6 mL into the front cavity, press flat with a silicone-coated (hydrophobic) block under a **500 g weight**,
   and let the excess squeeze out through the overflow channels. Cure ~16 h at room temperature.
5. **Backing (type B only)**: mould the W-epoxy into the rear cavity the same way.
6. Fit the rear cap, seal the gaps with DOWSIL 732, and trim the matching-layer overflow with the diamond saw.

## Performance reported
- KLM prediction: −6 dB FBW 31 % (A) vs 44 % (B); A gives 1.75× the pulse-echo sensitivity of B.
- Measured: type A **3.3 kPa/Vpp**, −6 dB FBW **25.3 ± 1.3 %** (N = 3). Type B **2.1 kPa/Vpp**, **43.3 %**.
  Pulse-echo deviation < 6 % between units.
- Beam (ASA simulation): −3 dB focal zone 12.9–42.7 λ, width 3.5 λ at 29 λ.

## Cost / tools
FDM printer, diamond saw (only to dice the plate and trim; avoidable by buying pre-cut plates), centrifuge
(a vacuum chamber is the usual alternative), KLM software (BioSono KLM 2.0). Under 26 h per transducer.

## Relevance to piezOpen
- **The key reusable idea: a "printed housing = mould" matching layer, pressed to a fixed cavity depth.** It
  avoids lapping, which is the hardest DIY step.
- At piezOpen frequencies the layer is much thinner. For example, at 3 MHz λ/4 = 2750/(4·3 MHz) = 0.23 mm. FDM
  layer height (100 µm) then becomes a large fraction of λ/4, so control the cavity depth with **shim stock or
  gauge spacers**, or print by SLA (*inference*).
- Copper-shim electrodes plus micro-coax give a clean way to wire bare plates without soldering on the ceramic.
- Gives proven vol% recipes (25 vol% alumina for matching, 11 vol% W for backing) with measured c, Z and α.

## Limitations / open questions
- Sub-MHz only. Thin layers at MHz frequencies are not validated.
- The shim electrode bond is a non-conductive epoxy bondline, which relies on thin-bondline contact; the paper
  does not discuss it (*inference*).
- Centrifuge and diamond saw are not universal DIY tools.
