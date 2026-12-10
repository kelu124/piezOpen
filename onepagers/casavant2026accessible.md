# casavant2026accessible — Accessible ultrasound tomography system (Penn State MSc)

**Source:** Taylor S. Casavant (adv. M. Almekkawy), 2026, *MSc thesis, Penn State, Computer Science & Engineering*, no DOI · PDF `data/articles/casavant2026accessible.pdf` (not in git)
**Type:** array + system · **Band:** 1.3 MHz (measured) · **DIY relevance:** ★★★ — the owner's reference thesis

## In one sentence
A whole 1.3 MHz ultrasound-tomography rig built on a budget: two home-made 16-element arrays. Each array is a PZT slab glued to a PCB and diced in place, for about $22 of parts. The receive side is an op-amp LNA and a PIC32 ADC, and a 4-axis positioner stands in for a full ring (§2.1–2.2, §2.8).

## Build intel
- **Piezo:** APC 850 slab, 1 mm thick, bought as 30.10 × 30.10 mm. It is diced into 20.55 × 10 mm array blanks to waste little material. The design copies the open-UST values, predicting 1.22 MHz; the measured centre is about 1.3 MHz (Table 2.1, §2.2, §3.1.1).
- **Array geometry:** N = 16 active elements plus 2 dummy edge elements, which serve as soldering practice. Element width a = 1 mm, length L = 10 mm, aperture D = 16.225 mm (Table 2.1).
  - **Kerf is inconsistent:** Table 2.1 gives kerf 0.015 mm and pitch 1.015 mm, but the text gives "a kerf of 150 µm as a common dicing blade width" (§2.2). The kerf is set by the dicing blade (DISCO DFD6240). Without a saw, order pre-cut elements, which costs more and is harder to place (§2.2).
- **Electrodes & wiring:**
  - *Bottom (ground):* coat the PCB ground pads with a thin layer of silver paste (Yuecoom), spread with a toothpick. Align the slab to the pad edges with the poling direction the right way up. Dry 24 h (§2.2).
  - *Fixing:* run Loctite Epoxy Marine around all slab edges and keep it off the top face (§2.2).
  - *Dicing:* dice into elements **while the slab is bonded to the PCB**. The ground traces run on the PCB underside so the saw doesn't cut them (§2.2).
  - *Top (signal):* solder 36 AWG enamelled copper wire from an offset pad to each element top, overlapping about 1 mm. Use the lowest workable iron temperature, **300 °C**, with flux paste (Oatey Safe-Flo) and a touch "as quick as possible". Heat noticeably degrades small PZT elements (§2.2).
  - *Checks:* give each joint a gentle pull test, then a continuity check with a multimeter (§2.2).
  - *Cable:* 26 AWG stranded wire into 2.54 mm holes, ending in a 2×9 male header (§2.2).
- **PCB:** a custom board with per-element pads, ground planes and short traces to keep parasitics low, plus M3 corner holes for a 3D-printed friction-fit shaft mount (§2.2, Fig. 2.4).
- **Backing / matching / lens:** none. The PZT sits on the PCB (air or FR4 behind it) with only a thin Sylgard layer on the front (§2.2). *Inference:* expect narrowband, ringy elements; that suits the 10-cycle tone bursts used here, but not short pulses.
- **Housing & sealing:**
  - Mix Sylgard 184 at 10:1 and pour it into a 3D-printed dish that fits the transducer closely. Shim the PCB level with thin wood.
  - Leave a very thin layer over the PZT faces and pop bubbles with a toothpick during the cure.
  - Add a second coat over the exposed wires and the rear solder joints, then clear the screw holes (§2.2).
- **Electrical / drive:**
  - *Transmit:* a function generator (Siglent SDG1032X) gives 10-cycle 1.3 MHz sine bursts at 10 Vpp. Characterisation used CW sine at 20 Vpp (§2.3.1, §3.1).
  - *Receive LNA:* an ADA4805-2 (two stages of 10×, 40 dB total) feeds a PIC32MZ that runs two interleaved 12-bit ADCs at about 6.21 MS/s per channel. It buffers 165 µs per capture and sends it to an ESP32-S3, which forwards it over WiFi (§2.1, §2.4).
- **Pitfall — electrical pickup:** square-wave bursts coupled about 4 Vpp (after amplification) into the receiver, enough to mask the real signal. Sine bursts and single-element transmit "significantly" reduce it; better shielding is left as future work (§3.1.3, Fig. 3.6–3.7).
- **Sync shortcut:** transmit and receive aren't synchronised. Bursts repeat every 150 µs and each capture of 165 µs is aligned by hand afterwards (§2.3.1).

## Measured performance
| quantity | value | locator |
|---|---|---|
| centre frequency | ≈ 1.3 MHz (sweep 1–1.5 MHz, 0.02 MHz steps; design 1.22 MHz) | §3.1.1, Fig. 3.1 |
| −6 dB bandwidth | not reported (sweep only 1–1.5 MHz) | — |
| beam | strong response within about ±10 mm laterally at 100–200 mm, falling off beyond; matches k-Wave | §3.1.2, Fig. 3.2–3.3 |
| electrical impedance / C0 | not reported | — |
| LNA gain | 40 dB, measured with a 10 mVpp input | §3.2, Fig. 3.9 |
| cost | $22.28 per array (PZT $16, PCB $2.05, wire $4, header $0.23) + $37.96 consumables (epoxy $13.06, Sylgard $24.90); about $60 for one array, $82 for two, system ≈ $1,642 | Tables 2.2–2.4 |

## Materials
| category | material | product / supplier | role | key properties | locator |
|---|---|---|---|---|---|
| piezo | PZT APC 850 | APC International, 30.10 × 30.10 × 1 mm slab | array elements (diced) | 1 mm thick → ≈1.3 MHz measured | Table 2.1, §2.2 |
| conductive | silver paste | Yuecoom | PZT bottom electrode to PCB ground pad | 24 h dry at room temperature | §2.2 |
| epoxy-adhesive | Loctite Epoxy Marine | Loctite (Henkel) | holds the slab edges to the PCB; insulation | cure per manufacturer; $13.06 per tube | §2.2, Table 2.3 |
| silicone-encapsulant | Sylgard 184 | Dow Corning | waterproof seal and thin front face layer | 10:1 mix; $24.90 per kit | §2.2, Table 2.3 |
| cable-connector | 36 AWG copper wire + 26 AWG stranded + 2×9 2.54 mm header | generic | element top contact; harness | solder at 300 °C with flux | §2.2 |
| other | flux paste | Oatey Safe-Flo | lowers heat at the PZT solder joint | — | §2.2 |
| housing-3dprint | 3D-printed potting dish + friction-fit shaft mount | in-house | sealing mould; mounting | material not reported | §2.2 |

## Fit with our stack (STHV748 pulser + AD8334/AD9633 AFE)
*Inference.* This is the natural upgrade path; the thesis's own future work (§4.1.1) asks for exactly what the owner's boards do:
- an FPGA (Zybo Z7) generating the bursts;
- a high-voltage amplifier on transmit;
- multi-channel ADCs (LTC2315-12) so all 16 receive elements are captured at once and synchronised with transmit;
- a 256 × 8-element helmet later (§4.1.2).

Four STHV748 channels at up to about ±90 V would give much more transmit amplitude than 10 Vpp. The AD8334 front end (time-gain control, 4 channels) and the AD9633 (4 channels, 12 bit, up to 125 MS/s) replace the PIC32 and fix the sync problem. Watch out for three things:
- Unshielded wiring picks up the high-voltage edges, the same failure as §3.1.3. It needs a T/R switch, coax or twisted pairs, and a grounded shield.
- The elements are unbacked, so they ring. Use burst mode, or add backing.
- C0 is not reported. Measure it before choosing tuning. *Estimate:* εr ≈ 1750 for APC 850 at 1 × 10 mm² × 1 mm gives about 155 pF, which at 1.3 MHz is roughly 800 Ω reactive.

## Gaps / not reported
- Impedance spectrum, C0, bandwidth and pulse-echo sensitivity.
- Element-to-element variation and crosstalk.
- Exact Sylgard thickness.
- The kerf contradiction above.

The procedure comes from Javid et al. 2024 (ref. [27], *Neuroelectronics*), which is on ACTION_LUC as `javid2024modular`.
