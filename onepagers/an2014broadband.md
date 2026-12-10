# an2014broadband — GA-designed broadband electrical matching network for piezo transducers

**Source:** J. An, K. Song, S. Zhang, J. Yang, P. Cao, 2014, *Sensors* 14:6828–6843, doi:10.3390/s140406828 · PDF `data/articles/an2014broadband.pdf` (not in git)
**Type:** electronics · **Band:** 200–500 kHz (3-element array at 250/350/450 kHz) · **DIY relevance:** ★☆☆

## In one sentence
A genetic algorithm picks both the topology (ladder of L / C / series-LC / parallel-LC branches) and the
component values of a lossless matching network fed by a transformer, maximising the worst-case transducer
power gain (TPG) over a band from *measured* impedance data; it is shown on a low-frequency oil-logging array,
so the method is what carries over, not the values.

## Build intel
- **Electrical — figure of merit:** TPG = 4·RQ·RL / ((RQ+RL)² + (XQ+XL)²), where ZQ is the impedance the load
  sees looking back into the network; 0 ≤ TPG ≤ 1; GA fitness = min TPG over the band (Eq. 1–2, §1, §2.2).
- **Electrical — topology space:** T- or π-ladder, each branch Z1…Zn ∈ {L, C, parallel LC, series LC}, 2-bit
  encoded; number of branches fixed at the "critical number" found for a plain LC ladder — beyond it more
  branches do not help or degrade (§2.1, Fig. 3; confirmed with 5- and 7-branch RFT designs, Fig. 13–14).
- **Electrical — transformer:** a pulse transformer (voltage step-up, impedance transform, DC block) is modelled
  as an optimal source resistance Rg' = n²·Rg; n is then rounded to a buildable 1:2 or 1:3 and the other parts
  re-optimised to realisable values (§2.3, §3.2.1, Fig. 15–18).
- **Electrical — GA settings:** topology GA population 120, tournament of 3, uniform crossover, mutation 0.1,
  elitism; values by real-coded GA (BLX-α, α = 0.3; non-uniform mutation b = 5; clearing niching) then
  Nelder–Mead refinement; runs on a laptop (§2.2–2.3).
- **Electrical — validation:** on the Fano LCR benchmark (1 Ω ∥ 1.2 F ∥ 2.3 H, 0–1 rad/s) Tmin = 0.8611 vs RFT
  0.849 and RSE 0.855 (Table 1).
- **Electrical — real case:** three transducers (250/350/450 kHz) in parallel on one network; impedance measured
  with an HP4294A with the radiating face **under water** (Fig. 7–8); T-type, 3 branches chosen because the array
  reactance is negative (§3.2.1). Built network (Fig. 17b, 50 Ω source, 1:3 transformer) uses parts of the order of
  100–350 µH and 727–950 pF (values read from the figure; exact placement not recoverable from text).
- **Electrical — weighting trick:** down-weighting the band between the element centres (300, 400 kHz) where
  the impedance swings wildly gives better TPG at the frequencies that matter (§3.2.1, Fig. 11–12).
- **Measurement procedure:** sine from Tektronix AWG5002C, transducer in water, small series sense resistor Rt
  for current; scope MSO5204 records VL and IL; P = (VL·IL/2)·cos φ (Eq. 4, §3.2.2, Fig. 19).
- **Process tips & pitfalls:** transformer core losses cut energy above 400 kHz; authors suggest a better
  high-frequency soft ferrite (§3.2.2, Fig. 20).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | 250 / 350 / 450 kHz (three elements) | §3.2.1, Fig. 6 |
| band matched | 200–500 kHz | §3.2.1 |
| −6 dB bandwidth | not reported | — |
| Tmin, Fano benchmark | 0.8611 (GA + simplex) | Table 1 |
| delivered power | "increase a lot" when matched; numbers only in Fig. 20 | §3.2.2, Fig. 20 |
| transducer C0 / abs Z | only plotted | Fig. 8 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| other | ferrite pulse transformer, 1:2 or 1:3 | not reported | impedance step-up and DC block in matching network | loses energy above ~400 kHz | §3.2.1–3.2.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The method (measure Z in water with a VNA, then optimise min-TPG over the band for a ladder of
L/C/LC branches) is directly reusable at 1–10 MHz with any optimiser (scipy) instead of a GA. The resulting
networks are bidirectional, so they also shape the receive path into the AD8334. Two cautions: (1) a
transformer + multi-branch ladder adds ringing and delay for a unipolar ±90 V spike — for pulse-echo a single
shunt/series L is usually enough; (2) the STHV748 output is a low-impedance switch, not a 50 Ω source, so set
Rg to its on-resistance (plus any series R) when optimising. T/R protection (diodes or a T/R switch) still sits
between the network and the AD8334.

## Gaps / not reported
Transducer construction, C0, −6 dB bandwidth, pulse-echo results, transformer core part number, numeric
power gain, any result in the MHz range.
