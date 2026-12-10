# ferri2019lens — Choosing polymers for 3D-printed holographic acoustic lenses

**Source:** Ferri, Bravo, Redondo, Jiménez-Gambín, Jiménez, Camarena, Sánchez-Pérez, 2019, *Polymers* 11(9):1521, doi:10.3390/polym11091521 · PDF `data/articles/ferri2019lens.pdf` (not in git)
**Type:** material (lens) / measurement · **Band:** 0.38–1.11 MHz · **DIY relevance:** ★★☆

## In one sentence
FDTD study + one water-tank validation that gives a usable rule for any 3D-printed lens on a flat element: pick a polymer whose sound speed is clearly *different* from water (preferably faster) so that the nominal lens thickness lands at 10–25 printer voxels, and a table of c, ρ, Z for 13 printable polymers.

## Build intel
- **Lens design equations:** nominal thickness d = λwater · crel/(crel − 1), crel = clens/cwater (Eq. 9); local thickness h = d·β/2π for slow lenses, h = d·(2π − β)/2π for fast lenses (Eq. 8), β = phase from time-reversal at the registration surface. Linear rule valid only when lens Z ≈ water Z; otherwise use a Fabry–Pérot model (§2.4).
- **Error budget:** phase error from speed uncertainty ε(β) = 2π·εr(crel)/(crel − 1) (Eq. 12) → blows up for polymers with c near water; voxel-discretisation error ε0(β) = 2π(crel − 1)/(crel·nλ) (Eq. 15) → favours thin lenses. Both errors are smaller on the fast side (Fig. 3, §2.6).
- **Main rule:** optimum nominal thickness 10–25 voxels, roughly independent of frequency, aperture and target distance (380 and 760 kHz sims, water and transcranial) (§4.1–4.4, §6). Change *material* when you change frequency to stay in that window (§6).
- **Fast vs slow:** fast rigid polymers preferred — shear waves less harmful, robust to errors in actual c, lower absorption than soft amorphous thermoplastics; slow elastomers (silicone) transmit more energy but give no focusing-quality gain; avoid c ≈ cwater (§6).
- **Printing:** validation lens printed by SLA on Formlabs Form 2 in Standard Grey resin, 100 µm axial / 140 µm lateral resolution; post-cure 405 nm LED 1.25 mW/cm² for 30 min at 60 °C (§2.5, Fig. 2a). SLA with fibre-free resins gives better isotropy than FDM (§2.6).
- **Measuring the printed material:** pulse-echo on a printed test cylinder (30 mm tall, 25 mm radius) → c 2440.7 ± 2.2 m/s, ρ 1162.0 ± 1.4 kg/m³ for Standard Grey (§2.5).
- **Validation transducer:** custom single element PZT26 (Ferroperm) in a stainless steel housing, 2a = 50 mm, flat lens designed for F = 30 mm; 50-cycle bursts at 1.112 MHz, 1 ms PRI, < 10 kPa at focus; NI PXI5412 + ENI 1040L amplifier, Onda HNR-500 hydrophone, 64 MS/s digitiser, 0.1 mm scan steps (§2.5, §3.3).

## Measured performance
| quantity | value | locator |
|---|---|---|
| frequency | 1.112 MHz (experiment); 380 / 760 kHz (sims) | §3.3, §4 |
| −6 dB bandwidth | not reported | — |
| focal peak (design F = 30 mm) | z = 28.3 mm (focal shift) | §4.5, Fig. 9a |
| transverse focal spot | ~1.2 mm, smaller than λ | §4.5, Fig. 9d–f |
| Standard Grey nominal thickness | 20 voxels at 760 kHz, 14 voxels at 1.112 MHz (0.244 mm voxel) | Table 1, §3.3 |
| lens attenuation | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| lens | Standard Grey photopolymer resin (SLA) | Formlabs (Form 2) | printed holographic lens | c 2440.7 m/s, ρ 1162, crel 1.65, zrel 1.92, τ 0.90 | §2.5, Table 1 |
| lens | Somos PerFORM (SLA) | Somos | candidate lens polymer | c 3510 m/s, ρ 1.61 g/cm³, zrel 3.81, τ 0.66 | Table 1 |
| lens | Polyamide (FDM) | not reported | candidate | c 2810 m/s, ρ 1.36, zrel 2.57, τ 0.81 | Table 1 |
| lens | PEEK (FDM) | not reported | candidate | c 2420 m/s, ρ 1.32, zrel 2.15, τ 0.87 | Table 1 |
| lens | PPS (FDM) | not reported | candidate | c 2290 m/s, ρ 1.63, zrel 2.52, τ 0.81 | Table 1 |
| lens | PEI (FDM) | not reported | candidate | c 2240 m/s, ρ 1.27, zrel 1.92, τ 0.90 | Table 1 |
| lens | VeroClear (listed as SLA) | Stratasys | candidate | c 2030 m/s, ρ 1.17, zrel 1.60, τ 0.95 | Table 1 |
| lens | ABS (FDM) | not reported | candidate | c 2010 m/s, ρ 1.09, zrel 1.48, τ 0.96 | Table 1 |
| lens | PSU (FDM) | not reported | candidate | c 1920 m/s, ρ 1.25, zrel 1.62, τ 0.94 | Table 1 |
| lens | PLA (FDM) | not reported | candidate | c 1820 m/s, ρ 1.26, zrel 1.54, τ 0.95 | Table 1 |
| lens | silicone (moulded) | not reported | slow lens candidate | c 1160 m/s, ρ 0.98, zrel 0.77, τ 0.98 | Table 1 |
| lens | FEP (DLP) | not reported | slow lens candidate | c 930 m/s, ρ 2.17, zrel 1.37, τ 0.98 | Table 1 |
| lens | TPU (FDM) | not reported | slow lens candidate | c 630 m/s, ρ 1.1, zrel 0.47, τ 0.87 | Table 1 |
| piezo | PZT26 | Ferroperm (Meggitt) | validation source, 50 mm, 1.112 MHz | not reported | §2.5 |
| other | stainless steel housing | custom | transducer case | not reported | §3.3 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — Lens only; it does not constrain the electronics. Scaling the voxel rule to our band: at 5 MHz λwater ≈ 0.30 mm, Standard Grey d ≈ 2.54λ ≈ 0.75 mm, i.e. ~15 voxels at a 50 µm resin-printer voxel (in range) but only ~5 voxels at 140 µm (too coarse). So above ~2 MHz use a fine-voxel resin printer and a fast polymer; check attenuation of the resin at MHz (not given here) before committing. A plain focusing lens (no skull correction) uses the same Eq. 8–9 and is a cheap alternative to buying curved elements.

## Gaps / not reported
Polymer attenuation values (only qualitative), lens bonding/coupling to the element, transducer bandwidth and backing, absolute focal pressure/gain, Table 1 values are mostly literature (refs 41–45), not measured, except Standard Grey. Note VeroClear c here (2030 m/s) differs from other sources (e.g. 2560 m/s in randad2018renal).
