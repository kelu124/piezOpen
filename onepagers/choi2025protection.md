# choi2025protection — Protection (T/R expander + limiter) circuit design for ultrasound transducers

**Source:** H. Choi, 2025, *Applied Sciences* 15(4):2141, doi:10.3390/app15042141 · PDF `data/articles/choi2025protection.pdf` (not in git)
**Type:** electronics (review) · **Band:** 1–150 MHz circuits · **DIY relevance:** ★★★

## In one sentence
A catalogue of the transmit/receive protection circuits that sit between a high-voltage pulser, the
transducer and the receiver (diode expander + diode/bridge/transformer/MOSFET limiter), with the metrics to
judge them (IL, NF, THD, recovery time, bandwidth) and measured numbers per topology — exactly the block our
STHV748 → element → AD8334 chain needs.

## Build intel
- **Electrical — architecture:** expander = series cross-coupled diode pair in the TX path (blocks the pulser's
  ring-down/noise when it is idle, costs little TX amplitude); limiter = element in the RX path that clamps the
  HV pulse and passes µV–mV echoes (§1, Fig. 1–2; §5).
- **Electrical — figures of merit:** IL = 20·log10(Vout with / Vout without circuit) (Eq. 1); cascade NF:
  NFtotal = NF1 + (NF2 − 1)/G1, and for a passive stage with loss L1, NFtotal ≈ L1·NF2 — the limiter's loss adds
  directly to the receiver noise figure (Eq. 2–3); THD from harmonic amplitudes (Eq. 4); recovery time =
  Tfall − Tstart to the ±1 % or 10 % point (Eq. 5) (§2).
- **Diode limiter (simplest, most used in lab/array systems):** shunt cross-coupled diode pair(s) after a
  series R; dual-diode limiter at 50 Vpp, 1 MHz: IL −3.87 dB, THD 0.29 %, recovery 6.1 µs, residual pulse
  1.15 V; R1, R2 chosen to match the receiver; 28.69 % better than a single-diode limiter (§3, Fig. 17, [54]).
  Downside: IL rises and BW falls at high frequency (§4).
- **Bridge-diode limiter:** 4-diode bridge biased on by ±Vdd through R1, R2 (on for echoes, starved for the HV
  pulse), plus a shunt diode pair; SiC bridge for >400 V: R1 = R2 = 1 kΩ, Vdd = 3 V, 400 Vpp in → ~8 Vpp out,
  BW ~27 MHz, recovery 25 ns; SiC reverse recovery <15 ns vs PIN diodes (§3, Fig. 13, [47]). Wrong bias/
  terminating R → long ring-down/oscillation (§4). Commercial T/R switches (e.g. Microchip MD0100, ref [48]) use
  the same bridge idea (§4, ref list).
- **Transformer limiter:** blocks DC, transforms impedance (good for low-impedance elements); IL −4 to −8 dB at
  20 MHz but −55 to −66 dB at 45 MHz; causes echo ring-down (Table 1, §4, [38]).
- **Transmission-line + diode (Lockwood):** a cable section of chosen length matches the receiver while the
  shunt diodes clamp (§3, Fig. 3, Table 1, [30]).
- **MOSFET limiters:** gate-source-connected MOSFETs: IL −5 dB, THD −93 dB, BW 60 MHz, 2.5 nV/√Hz, recovery
  0.2 µs, 26 mW [44]; dual version, 250 V-tolerant devices: BW 41 MHz, 2 nV/√Hz, <1 µs [45]; complementary
  version without external bias: IL −0.5 dB, BW 100 MHz [51] (§3, Table 1). HV MOSFETs have large parasitic C
  (§4).
- **Bipolar-transistor limiter:** 20 MHz, 50 Vpp: IL −6.3 dB, THD −77.3 dB, NF 9.6 dB, BW 135 MHz, recovery
  43 ns (§3, Fig. 14) — Table 1 lists the noise as "96 dB", a typo for 9.6 dB (*inference*).
- **On-chip MOSFET shunt (64 ch, 0.35 µm CMOS):** 10 Vpp in → 1.1 Vpp leak, IL −19.17 dB (§3, Fig. 9, Table 1).
- **Selection rules:** limiter BW must exceed echo BW; low IL matters most because the limiter is the first
  stage; multicycle bursts (Doppler/stimulation) stress the limiter more than 1–2-cycle imaging pulses (§1, §2,
  §4, Table 2).

## Measured performance
| quantity | value | locator |
|---|---|---|
| diode limiter IL / recovery @1 MHz | −3.87 dB / 6.1 µs | §3, Table 1 |
| SiC bridge leak @400 Vpp | ~8 Vpp, 25 ns recovery | §3 |
| MOSFET limiter IL / BW | −0.5 dB / 100 MHz | Table 1 |
| centre frequency / −6 dB bandwidth | not applicable (circuit review) | — |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| other | silicon-carbide diodes (bridge) | not reported | HV limiter bridge | reverse recovery <15 ns, >400 V | §3, Fig. 13 |
| other | integrated T/R switch | Microchip MD0100 | commercial bridge-type protection | not reported in paper | ref [48] |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*inference* — At ±90 V and 1–10 MHz a diode solution is enough: a series cross-coupled fast-diode expander
after each STHV748 output, then series R (~50–200 Ω) + shunt anti-parallel diode pair (or a diode bridge like
MD0100) in front of the AD8334 LNA (a low-voltage input that must never see the HV pulse). Expect ~2–4 dB
IL, which adds ~that much to the receive NF (Eq. 3) — acceptable vs AD8334's ~0.7 nV/√Hz LNA only if the element
is matched. Check recovery time against the shortest echo depth wanted (6 µs ≈ 4.5 mm in water). If the STHV748's
on-chip T/R switch is used (check its datasheet), this review is the reference for judging whether to add an external
limiter.

## Gaps / not reported
Diode part numbers, component values for most circuits, behaviour with bipolar ±90 V multi-level pulses, any
test with a matched piezo element in the loop.
