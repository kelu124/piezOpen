# jiang2019microscale — 72-element, 70 µm pitch, 10 MHz PZT linear phased array

**Source:** X.-J. Jiang, M.-W. Liu, F.-F. Shi, W. Wang, X.-M. Wu, J.-Y. Chen, 2019, *Sensors* 19(5):1244, doi:10.3390/s19051244 · PDF `data/articles/jiang2019microscale.pdf` (not in git)
**Type:** array · **Band:** ≈10 MHz (measured 9.97 MHz) · **DIY relevance:** ★★☆

## In one sentence
A bulk-PZT linear phased array (72 elements, 50 µm wide, 70 µm pitch, 3 mm long, 130 µm thick) made by
grinding-wheel dicing into a plate on a glass carrier, filling the kerfs, flipping and lapping, then
lithographing Au top electrodes and wire-bonding to a frame PCB; a useful recipe for a sub-λ/2-pitch
array at the top of our band, but its key steps (lithography, wire bonding) are not kitchen-table.

## Build intel
- **Piezo:** PZT plate (grade, supplier not reported); final thickness 130 µm after lapping; claimed 10 MHz (Abstract, §3 p.8). *inference:* with a typical PZT thickness constant (~2000 Hz·m) 130 µm would give ~15 MHz free; the 10 MHz seen may come from front/back loading — the paper does not discuss this.
- **Process order (Fig. 8a, §3 p.8–9):** (1) bond PZT plate to a glass support; (2) cut 72 kerfs with a grinding wheel → 50 µm elements at 70 µm pitch; cut one extra coplanar groove (20–30 µm wide, same depth) at one side for the bottom-electrode return; (3) pour "isolation glue" into the kerfs (crosstalk), conductive adhesive into the groove; (4) grind/polish that face, evaporate or sputter Au bottom electrode, which contacts the conductive glue in the groove; (5) remove the glass, flip, bond the electroded face to a support, grind/polish to 130 µm (this releases the elements); (6) pattern Au top electrodes by photolithography + etch or lift-off, with one pad tied to the conductive groove so the bottom electrode comes out on the top face.
- **Electrodes & wiring:** frame-shaped PCB bonded around the PZT; each element top electrode wire-bonded to the PCB (Fig. 8b, Fig. 9 "weld"); cable from PCB to system (§3 p.9).
- **Backing:** epoxy resin poured over the bonded die, acts as backing and encapsulant (recipe, Z, attenuation not reported) (§3 p.9, Fig. 8b).
- **Matching layer:** one layer on the front face (material, Z, thickness not reported) (§3 p.9, Fig. 8b).
- **Housing:** metal case around the stack (Fig. 8b, Fig. 9).
- **Array specifics:** N = 72, width 50 µm, kerf ≈20 µm, pitch 70 µm < λ/2 (λ = 150 µm at 10 MHz in water) → no grating lobe; simulations show grating lobes appear at 120 and 160 µm pitch (§2.4, Fig. 7). Active aperture 5.12 × 3 mm (§4.2). Note: simulations in §2.1–2.3 use 15 MHz and 0.5 mm element height; the built array is 10 MHz and 3 mm — the paper mixes both.
- **Electrical:** driven with 100 V, 50 ns pulses, PRF 1 kHz from an Olympus Phascan portable phased-array unit for the field test (§4.1 p.9–10); 50 V, 50 ns pulses for imaging (§4.2 p.11). C0, abs Z, tuning not reported.
- **Process tips & pitfalls:** the narrow bandwidth is blamed on the wire bonds being buried directly in the matching layer; authors say they should first be potted in "pure glue" (§4.2 p.11). Measured beam much wider than simulated, blamed on the 1 mm hydrophone (> 20 µm step) and delay resolution (§4.1, Fig. 12).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 9.97 MHz (single element, pulse-echo) | Fig. 13 |
| −6 dB bandwidth | 8.69–11.26 MHz, 25.8 % | Fig. 13 |
| −20 dB bandwidth | 7.04–17.33 MHz, 84.5 % | Fig. 13 |
| pulse length | 247 ns (−6 dB), 495 ns (−20 dB) | Fig. 13 |
| peak-peak sensitivity | 62.68 dB (reference not given) | Fig. 13 |
| focal pressure, 32 el., F = 1.5 mm | ≈0.5 V p-p hydrophone signal (no Pa calibration) | Fig. 11 |
| imaging | ≈400 µm features resolved in a C-scan, focus 2 mm | §4.2, Fig. 14 |
| insertion loss, C0, abs Z | not reported | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT ceramic plate | not reported | active layer, diced into 72 bars | lapped to 130 µm, ≈10 MHz | §3, Abstract |
| other | glass substrate | not reported | temporary support during dicing and lapping | removed after step 4 | §3 p.8 |
| epoxy-adhesive | "isolation glue" kerf filler | not reported | fills 20 µm kerfs, reduces crosstalk | not reported | §3 p.8 |
| conductive | conductive adhesive | not reported | fills 20–30 µm groove, brings bottom electrode to top face | not reported | §3 p.8 |
| conductive | Au electrodes | evaporated or sputtered | bottom and lithographed top electrodes | not reported | §3 p.8–9 |
| matching | matching layer | not reported | front acoustic matching | not reported | §3 p.9, Fig. 8b |
| backing | epoxy resin | not reported | poured backing and encapsulant | not reported | §3 p.9 |
| cable-connector | frame-shaped PCB + wire bonds | not reported | element interconnect | not reported | §3 p.9, Fig. 9 |
| housing-3dprint | metal case | not reported | housing | not reported | Fig. 8b, Fig. 9 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — 10 MHz sits at the top of our band; the 50 ns, 50–100 V pulses they used are within
STHV748 reach (±90 V, a 50 ns half-period ≈ 10 MHz). Each element is tiny (50 µm × 3 mm × 130 µm, C0
probably ~10–30 pF), so its source impedance at 10 MHz is hundreds of ohms and any coax run will swamp
it: keep cables short or put a preamp/buffer near the head before the AD8334, plus T/R protection.
With 4 channels only, we could drive sub-apertures or use a mux; a simpler DIY alternative is a coarser
pitch at 2–5 MHz cut with a dicing saw, keeping the same kerf-fill / coplanar-groove return trick.

## Gaps / not reported
PZT grade/supplier, kerf filler and conductive glue products, matching layer material/thickness, backing
recipe, C0 and impedance spectra, crosstalk numbers, insertion loss, element yield, calibrated pressure.
