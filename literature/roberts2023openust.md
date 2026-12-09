# open-UST: An Open-Source Ultrasound Tomography Transducer Array System (Roberts, Martin, Brown, Cox, Treeby, 2023)

Key: roberts2023openust · Source: IEEE TUFFC 2023, doi:10.1109/TUFFC.2023.3280635 · preprint arXiv:2302.10114 ·
PDF: `data/articles/roberts2023openust.pdf` · Project files: `data/projects/openust/` (github.com/morganjroberts/open-UST),
docs: morganjroberts.github.io/open-UST

Related: PhD thesis *Development and feasibility assessment of open-UST: a low-cost, open-source manufacturing
framework for an ultrasound tomography research system* (M. Roberts, UCL, 2023, CC BY-NC 4.0, UCL Discovery
eprint 10180081 — **not fetched**, Cloudflare-blocked; drop it into `incoming/`), and the precursors
`roberts2021module` (IUS 2021, 16-element module) and `roberts2019flexuct` (2019 workshop paper) — same blocking.

## One-line summary
A 256-element, 220 mm ring array for ultrasound tomography, built as 16 linear modules of 16 elements each from
off-the-shelf 1×1×10 mm PZT bars. The build uses a 3D printer (PLA + water-soluble PVA), a vacuum chamber and hand
tools. Materials cost about £2k, and assembly took 4 person-months.

## Transducer type
Linear-array modules assembled into a 16-sided ring. Flat elements; the 10 mm elevation height alone gives weak
elevation focusing, with no lens. Centre frequency ≈ 1.2 MHz. 16 elements per module, pitch 2.54 mm (chosen to
match PCB connector pitch) (§2.1, Table 1).

## Materials (§2.2–2.3, docs)
- **Piezo**: individual PZT 850 bars, 1 × 1 × 10 mm, APC International item 689; Zp = 31.5 MRayl, N_T = 2040 m/s,
  N_L = 1500 m/s. Tolerances ±130 µm width, ±25 µm thickness.
- **Matching layer**: tungsten powder + Araldite Standard epoxy, 86.7 wt% W → c = 1317 m/s, Z = 6.67 MRayl
  (target √(Zp·Zw) = 6.87). λ/4 at **2 MHz** = 165 µm; achieved 174 ± 13.6 µm (N = 128).
- **Backing**: tungsten/Araldite, 80.8 wt% W, 24 mm thick, cast in one piece behind all the elements, with a
  wedged scattering structure on the rear face.
- **Front coating**: 400 µm Aptflex F7 polyurethane (Z ≈ 1.5 MRayl), which also provides electrical insulation.
  Outer rigid shell in Glass Cast 10 epoxy.
- **Electrodes**: MG Chemicals 8331 conductive silver epoxy (diluted 0.1 g acetone per 1 g epoxy), filleted
  from each electrode to its PCB pad.
- **Housing**: 3D-printed PLA. Sacrificial moulds in PVA, dissolved in water (about 36 h).
- **Interconnect**: 2-layer FR4 PCB, Samtec header, 3M 3659 34-way screened round ribbon cable, copper-foil shield
  soldered to the cable braid. ITT Cannon DL5-260P plug (Verasonics-compatible). The plug PCB has pads for one
  22 µH matching inductor per channel.

## Process (summary of paper Fig. 4 and the docs)
1. Measure every PZT bar and sort them by width. Dress the electrode edges first: overhanging electrode added
   about 22 µm to the measured thickness.
2. Matching layer: blade-coat W-epoxy over batches of 20 bars held in a PVA mould, compress the layer to height
   between glass plates sitting on gauge blocks, dissolve the mould, then trim each bar with a scalpel.
3. Expose a strip of the front electrode on a custom trimmer.
4. Hold the bars in a PVA alignment mould on a reference base plate, bonded to the housing and PCB.
5. Rear electrode → PCB pad with a conductive-epoxy fillet. Block the exposed front electrode with a PVA glue dab.
6. Cast the backing (W-epoxy) and dissolve the mould.
7. Front electrode → PCB with a conductive-epoxy fillet.
8. Shield with copper foil and seal the cable with epoxy. Cast the rigid epoxy coating, then the vacuum-degassed
   polyurethane acoustic coating. Dissolve the moulds and fit heatshrink strain relief.

## Performance reported (Table 2)
- In water: |Z| = 1114 ± 121 Ω, phase −8.6 ± 5° at 1.23 MHz. The damping is weak because the lateral and
  thickness modes are coupled (w/t ≈ 1) and the kerfs are water or PU-filled.
- Transmit impulse response: fc 1.22 MHz; −6 dB FBW 53 %, −12 dB FBW 175 %. Without matching layers: 39 % / 70 %.
- Transmit–receive: −6 dB FBW 29 %, SNR 61.2 dB, receive crosstalk −37.1 dB (capacitive coupling in the ribbon cable).
- Beam: lateral −6 dB opening angle 55.4°, elevation beamwidth 16.3 mm, skew ≈ 0.5° (elevation) / 1.2° (lateral).
- Drive: 1-cycle, 1.4 MHz, 80 V tri-state pulse (Verasonics).

## Cost / tools
About £2k in total: £906 PZT, £140 filament, £954 other parts and consumables. Tools: FDM 3D printer (PLA + PVA),
vacuum chamber (< 5 mbar), micrometer, balance (0.01 g), microscope, soldering iron. Assembly: 4 months for one
person, of which the matching layers took about 2 months.

## Relevance to piezOpen
- **The best documented open array build there is.** Every step uses off-the-shelf parts and avoids a dicing saw.
- Element |Z| ≈ 1.1 kΩ at resonance. C0 = ε0·εr·A/t with A = 10 mm², t = 1 mm and εr^T ≈ 1750 gives about
  155 pF free, or roughly half that clamped (*inference*; εr is the typical PZT-850 datasheet value, not taken
  from the paper). This is a high-impedance load, and a few metres of cable add hundreds of pF, so the plug PCB
  carries a tuning inductor per channel. An 80 V pulse is within the range of an STHV748-class pulser.
- Frequency is only 1.2 MHz. Moving to 3–5 MHz with the same method means 0.4–0.6 mm thick bars, ≤ 0.3 mm wide for
  w/t ≤ 0.6, and a 50–100 µm matching layer, which is at the limit of the blade-coating method (*inference*).

## Limitations / open questions
- Weak damping comes from w/t ≈ 1 mode coupling, so the response has several resonances (1.22–2.86 MHz).
- Compressing the viscous composite between glass plates cracked the glass; this tooling is an open issue.
- No KLM design was done (material properties were not available).
- Cable crosstalk is −37 dB.
