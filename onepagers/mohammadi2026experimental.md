# mohammadi2026experimental — 3-layer graded alumina/epoxy backing (weak data — use with caution)

**Source:** M. Mohammadi, 2026, *Archives of Advanced Engineering Science* (BON VIEW), 10.47852/bonviewAAES62028686 · PDF `data/articles/mohammadi2026experimental.pdf` (not in git)
**Type:** material (backing) · **Band:** tested with a 2.25 MHz probe · **DIY relevance:** ★☆☆

## In one sentence
Alumina (50/100/200 µm)/epoxy backings cast as single layers (3–35 vol %) and as a 3-layer graded stack (15/19/23 vol %, 6 mm) show a qualitative rise of "sound absorption" with filler and voids, but no Z, c or dB/cm attenuation is reported and several units are wrong, so the numbers cannot be reused for design.

## Build intel
- **Materials:** epoxy LR620 (ρ 1.17 g/cm³, stated Z "3 ×10⁵ kg·cm⁻²·s⁻¹" ≈ 3 MRayl) with Eponate 520 hardener (Iran Composite Company); alumina > 99 % (Merck), ρ 3.86 g/cm³, stated Z ≈ 35 MRayl; powder sieved to 50, 100, 200 µm; 9 volume fractions per size (3–35 vol %) plus unfilled controls (§2, Table 1). Resin:hardener ratio and cure schedule: **not reported**.
- **Mixing / degassing route:** mechanical stirrer (REMI RQ-40 Plus): 15 min at RT; then container in 70 °C water, 90 rpm, 20 min (to drop viscosity and release bubbles); then into a −4 °C bath at 50 rpm; hand-cast into the mould (§2, Fig. 2). No vacuum degassing mentioned.
- **Graded (FGM) backing:** three layers, 15 → 19 → 23 vol % alumina, total thickness 6 mm; layer-by-layer casting (Fig. 8, Fig. 11, §3.4). Which face goes against the piezo: **not stated**.
- **Defects:** above ~19–23 vol % the mix turns semi-gel, traps bubbles and cavities (SEM, sample "31 Al 200", Figs. 6-7); 100 µm powder formed point-contact clusters (§3.2). Hardness peaks at 19 vol %, modulus at 15 vol % (§3.3, Fig. 9, Table 1). Epoxy-on-alumina contact angle ≈ 62° (§3.1, Fig. 4).
- **Acoustic test:** no impedance tube; a 2.25 MHz HUATEC contact probe with a Masterscan D-70 flaw detector (§2, Fig. 3). "Absorption" rises from 25 % at 3 vol % to 95 % at high loading (Fig. 10); FGM reaches 98 % (Fig. 11, §3.4). The quantity "absorption %" is not defined, and the author attributes the rise above 23 vol % partly to voids (§4).

## Sanity check (small journal — flagged)
- **Units are wrong:** hardness reported as 16.1 → 60 kPa (§3.3.1) and elastic modulus max 160 kPa (§3.3.2, Table 1); cured epoxy is ~3 GPa, so these are off by ~10⁴–10⁵ or mislabelled (*inference*).
- **Confounded comparison:** the FGM's higher absorption is partly credited by the author to its larger thickness (6 mm) vs single layers (§3.4) — single-layer thickness is not given, so the "30 % improvement" (abstract) is not a like-for-like result.
- **Text contradictions:** Fig. 3 caption says "aluminum particles"; §4 points to "Figure 9(b)" for bubbles but Fig. 9 is hardness; contact-angle sequence 78° → 45° vs quoted 62° (Fig. 4 vs §3.1).
- **Missing:** no density of composites, no sound speed, no acoustic impedance of any composite, no dB/cm, no transducer built.
- **Physics:** alumina in epoxy at ≤ 23 vol % gives Z ≈ 4–6 MRayl (*inference*, rule of mixtures: ρ ≈ 1.8–2.0 g/cm³ × c ≈ 2.6–3 km/s) — well below the ~10–15 MRayl usual for PZT backings, i.e. a light, ringing-prone backing unless very lossy.

## Measured performance
| quantity | value | locator |
|---|---|---|
| "sound absorption" single layer | 25 % (3 vol %) → 95 % (high vol %), 2.25 MHz | §3.4, Fig. 10 |
| "sound absorption" FGM 15/19/23 vol %, 6 mm | up to 98 % | §3.4, Fig. 11 |
| optimum for hardness / modulus | 19 vol % / 15 vol % | §3.3 |
| attenuation (dB/cm), Z, c | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| epoxy-adhesive | epoxy LR620 + Eponate 520 hardener | Iran Composite Company | backing matrix | ρ 1.17 g/cm³, Z ≈ 3 MRayl (as stated) | §2 |
| filler-powder | alumina powder > 99 %, sieved 50/100/200 µm | Merck | backing filler | ρ 3.86 g/cm³, Z ≈ 35 MRayl (as stated); best 15–19 vol % | §2, §3.3 |
| backing | graded alumina/epoxy 15/19/23 vol % | in-house | graded backing | 3 layers, 6 mm total; "98 % absorption" at 2.25 MHz; Z not reported | §3.4, Fig. 8, Fig. 11 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — No transducer; nothing to drive. Only usable as a processing hint (warm the mix to ~70 °C to cut viscosity, keep alumina ≤ ~20 vol % to avoid voids). For a real backing prefer the quantified W/epoxy data in wang2026nickelfoam or zhu2022gradient.

## Gaps / not reported
Composite Z, c, density, attenuation in dB/cm vs frequency; definition of "absorption"; resin:hardener ratio and cure; sample thicknesses; correct mechanical units; any transducer-level test.
