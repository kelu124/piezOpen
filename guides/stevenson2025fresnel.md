# Build guide — flat disc + 3D-printed (mSLA) Fresnel lens focused transducer (after Stevenson & Lucas 2025)

> A summary of [stevenson2025fresnel](../literature/stevenson2025fresnel.md). The paper's device is a 1.5 MHz
> therapy transducer; the notes on an imaging variant are *inference*.

## What you get (paper's device)
| Parameter | Value | Source |
|---|---|---|
| f | 1.5 MHz | §2.1 |
| Aperture / F# | Ø 25 mm / f/1 (focal length ≈ 25 mm, *inference* from f/1) | §2.1 |
| Focal zone (FWHM) | 1.6 mm × ~10.7 mm | Table 4 |
| Lens | Fresnel, N = 20 phase steps, StrongX resin | §2.3–2.4 |
| Backing | 50 vol% glass microballoons in epoxy (≈ air) | §2.4 |

## Bill of materials
| Item | Spec | Source in paper | Off-the-shelf alternative |
|---|---|---|---|
| Printer | Elegoo Mars 2 Pro (mSLA) | §2.2 | any LCD-mask resin printer |
| Resin | Liqcreate StrongX (lowest loss of those tested) | Table 1 | Elegoo ABS-like (12 dB/MHz/cm: lossy), Lodour |
| Piezo disc | CTS Ferroperm PZ37 / PZ12 / PZ29 / PZ54, Ø 25 mm, lapped to 1.5 MHz | §2.4 | buy the right thickness: PZT-5A Ø25 × 1.33 mm ≈ 1.5 MHz (N_t ≈ 2000) (*inference*) |
| Electrode | Creative Materials 118-09 silver ink, 5 µm | §2.4 | use the disc's fired silver electrodes as supplied |
| Wire bond | MG Chemicals 8330S silver epoxy | §2.4 | low-temperature solder on fired electrodes |
| Disc-lens bond | cyanoacrylate | §2.4 | thin low-viscosity epoxy |
| Backing | epoxy + 50 vol% 3M K-series glass bubbles | §2.4 | an air pocket (cork/foam spacer) |
| Housing seal | Ablestik epoxy | §2.4 | any 2-part epoxy |
| Matching | transformer, N1/N2 = √(Z1/Z2) | eq. 5 | LC L-network |

## Steps
1. **Design the lens** (eq. 1–2, with z0 the focal length, λ the wavelength in water, N the number of phase steps
   per 2π, and v1, v2 the sound speeds in water and lens):
   - Zone radii: r_k = √((z0 + kλ/N)² − z0²).
   - Full-wave step height for one 2π: h = λ / (1 − v1/v2) (standard form, *inference*), so each of the N
     sub-steps is h/N. With StrongX at 1.5 MHz: λ = 0.99 mm and h ≈ 0.99 / (1 − 1480/2483) ≈ 2.45 mm.
   - Choose the substrate thickness as a trade-off between losses and rigidity (FEA, Fig. 2).
2. **Print** the lens with substrate, and the two housing halves with guide pins, in StrongX. Post-cure per the
   resin datasheet (*inference*).
3. **Prepare the disc**: either lap it to the target frequency while monitoring impedance (paper), or buy one of
   the right thickness. Apply electrodes and attach wires with silver epoxy.
4. **Bond the disc** to the flat back of the lens with a thin layer of cyanoacrylate.
5. **Assemble** the housing halves around it with epoxy. Fill the rear cavity with epoxy + 50 vol% glass
   microballoons, then seal.
6. **Measure impedance at every stage**: resonance drifts as layers are added (Fig. 5).
7. **Match electrically**: a transformer with N1/N2 = √(Z1/Z2), adjusting the wire length to trim the resonance
   to 1.5 MHz.

## Testing (as the paper did)
- Field scan with a Ø 200 µm needle hydrophone and 200 µm steps, 8-cycle bursts at low amplitude without matching
  (to avoid cavitation at the hydrophone).
- Acoustic power on a radiation force balance, 20–420 Vpp at 50 % duty cycle.

## Hooking it to the pulser/AFE (*inference*)
- For pulse-echo use, the lens is fine. Matching is the issue: |Z| at series resonance is 2–12 Ω for Ø 25 mm.
  Add a step-down transformer or L-network from the pulser, and a T/R switch in front of the AD8334.
- A Fresnel lens is frequency-dependent. With broadband pulses the focus spreads axially. For imaging prefer a
  **smooth (non-Fresnel) concave lens**: F = R / (1 − c_w/c_L) gives R ≈ 0.40 F with StrongX.

## Pitfalls reported
- Soft PZT (PZ29, tanδ 0.016) at high CW power heats until the lens melts (StrongX Tg = 130 °C).
- Lead-free PZ12 showed −50° phase at resonance and did not respond to the transformer, so an LC network is
  better for it.
- Standard and low-odour resins are 3–4× lossier than StrongX.

## Imaging variant (*inference*)
A 3.5 MHz PZT-5A disc (Ø 12.7 × 0.57 mm), W-epoxy backing (see `scripts/tungsten_epoxy.py`), and a smooth concave
StrongX lens for F ≈ 25–40 mm, which needs R ≈ 10–16 mm. Lens Z = 2.98 MRayl sits close to the Desilets
broadband value (~4.2 MRayl), so the lens partly acts as the matching layer. Keep the lens thin at the centre
(≈ 0.5 mm) to limit the 3.4 dB/MHz/cm loss.
