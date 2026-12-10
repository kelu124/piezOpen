# rathod2019impedance — Review of electric impedance matching for piezo sensors/actuators/transducers

**Source:** V.T. Rathod, 2019, *Electronics* 8(2):169, doi:10.3390/electronics8020169 · PDF `data/articles/rathod2019impedance.pdf` (not in git)
**Type:** electronics (review) · **Band:** kHz to 111 MHz examples · **DIY relevance:** ★★☆

## In one sentence
A formula-oriented review of how to electrically match a piezo element to pulser, cable and receiver —
BVD fitting from a measured admittance, single-frequency shunt/series inductor and L-networks, low-pass vs
high-pass filter-type matching, cable effects and tuning for spike pulsers — useful as a cookbook of
equations to apply to one's own VNA sweep.

## Build intel
- **Electrical — first move:** cancel the C0 reactance with a single inductor: shunt L = 1/(ω²C0) at series
  resonance; at parallel resonance shunt L = 1/(ω²C0) + Ra²C0, with Ra = 4kt²Zc / [πωaC0(Z1+Z2)]
  (Z1, Z2 = load and backing acoustic impedance) (§3.1, p. 9).
- **Electrical — L-section (low-pass):** source RPUL, transducer RTRA ∥ C0, series L_MC + shunt C_MC chosen for
  conjugate match (Eq. 16–18, Fig. 7). Eq. 18 is printed as C_MC = RPUL/(ω RTRA)·√(RTRA/RPUL − 1) − C0, which is
  not dimensionally a capacitance — *inference*: use the textbook C = √(RTRA/RPUL − 1)/(ω RTRA) − C0 and
  L = RPUL·√(RTRA/RPUL − 1)/ω (p. 9–10).
- **Electrical — BVD fit from a VNA sweep (procedure):** measure admittance; at series resonance (max abs Y)
  R = 1/Re Y, C0 = Im Y/ω; from parallel resonance (min abs Y) get the motional C and L; refine each resonance
  by nonlinear regression (MATLAB nlinfit), then a global fit for an extended multi-branch BVD
  (Eq. 19–23, §3.2, Fig. 8). An impedance analyser or VNA is sufficient (§3.2).
- **Electrical — filter-type matching:** with Zs (system) and Zx (transducer), series element A and shunt B
  from Eq. 26–27; A > 0, B < 0 gives a low-pass network (lowers fc, widens BW), B > 0, A < 0 high-pass (raises
  fc, kills low-frequency content) (§3.3, Fig. 9). Example 50 MHz needle: Zx = 12.6 Ω ∠−55.5°
  = 12.24 − j17.8 Ω; low-pass EIMN moved fc 47.5 → 36.1 MHz, BW 50.5 → 90.7 %, SNR 65.9 → 70.5 dB; high-pass
  gave BW 101.6 % (§4.8, Fig. 16).
- **Electrical — pulse-echo placement:** tuning sits across the pulser output for TX and across the probe for
  RX; in pulse-echo one network must compromise; parallel (shunt) inductive tuning damps electrical ringing
  best; a nonlinear (diode) "selective damping" stage in the emission path suppresses spike oscillation
  (§3, Fig. 6; §3.4, Fig. 10). Proper TX+RX tuning gave >100 % gain in BW and amplitude in a KLM study (§4.3).
- **Electrical — cable:** round-trip delay correction Td = 2Lc/vc; reflection from Z0 vs ZL mismatch; a 2.2 m
  42 AWG coax (l = 5×10⁻⁷ H/m, c = 3×10⁻¹¹ F/m) shifts and narrows the resonances of a 50 MHz element (§2.4.1–
  2.4.3). T/Π LC cable-matching: L_T = 0.1507 Z_M/f, C_T = 0.1472/(Z_M f), +52.9 % / +33.6 % efficiency on a
  200 m cable (§2.4.3). Pulse-echo amplitude falls exponentially with cable length, faster at higher fc
  (12/20/50 MHz PZT-5H tests, §4.6).
- **Electrical — worked examples:** 0.8 MHz element BVD-matched to 50 Ω, ~300 % voltage gain (§4.1, Table 2);
  111 MHz element with L-network shunt 100 pF + series 8 nH on PCB, +65 % pulse-echo (§4.7, Fig. 13–14);
  L-type receive matching in NDE >9× voltage (§4.9, Table 2).
- **Piezo choice vs impedance:** Table 1 gives ρ, c, Z, k33, εr, Q — e.g. PZT-5H 3850 m/s, 28.9 MRayl,
  k33 0.75, εr 3400, Q 65; PZT-4 4100 m/s, 30.8 MRayl, εr 1300, Q 500; PVDF 3.9 MRayl, εr 5–13 (§2.5, Table 1).
  High εr (PZT-5H, PMN-PT) lowers electrical impedance of small elements (§3).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | review — examples 0.8, 12–50, 111 MHz | §4.1, §4.6, §4.7 |
| −6 dB bandwidth | needle 50.5 → 90.7 % with low-pass EIMN | §4.8 |
| SNR gain | 65.9 → 70.5 dB (needle) | §4.8 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT-5H | generic | reference properties | 7500 kg/m3, 3850 m/s, 28.9 MRayl, k33 0.75, εr 3400, Q 65 | Table 1 |
| piezo | PZT-4 | generic | reference properties | 7500 kg/m3, 4100 m/s, 30.8 MRayl, k33 0.7, εr 1300, Q 500 | Table 1 |
| piezo | PMN-PT | generic | reference properties | 8030 kg/m3, 4610 m/s, 37.1 MRayl, k33 0.9, εr 5000 | Table 1 |
| backing | conductive silver epoxy | E-Solder 3022, VonRoll Isola | backing of 12–50 MHz elements, lapped to 1 mm | not reported | §4.6 |
| matching | epoxy | Epo-tek 301, Epoxy Technology | quarter-wave layer | quoted 6.0 MRayl (*inference*: high for neat 301, treat with caution) | §4.6 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — The practical recipe for us: sweep the element in water with a VNA, fit BVD (§3.2), then
start with one shunt inductor resonating C0 at fc — it lowers the load seen by the STHV748, damps ringing and
also helps receive SNR into the AD8334. If the element's resistance at fc is far from ~50 Ω, use the
L-section (or a low-pass filter EIMN, which also trims harmonics from a unipolar spike). Keep the network
between the pulser/T-R node and the coax, and keep T/R protection diodes before the AD8334; include the coax
length in the model above ~10 MHz (§2.4).

## Gaps / not reported
No original measurements; component tolerance/Q and voltage ratings of matching parts not discussed;
several printed equations (Eq. 18) look mistyped — re-derive before use.
