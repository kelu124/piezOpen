#!/usr/bin/env python3
"""Masses of tungsten powder, resin and hardener for a W-epoxy composite.

Replacement for open-UST's missing Matlab `tungstenPolymerRatio`.
Defaults reproduce the open-UST docs (Araldite Standard, resin:hardener 100:80 by weight):
  80.8 wt% W, 42 mL -> 153.79 g W, 20.30 g resin, 16.24 g hardener (backing)
  86.7 wt% W,  5 mL ->  25.98 g W,  2.18 g resin,  1.74 g hardener (matching layer)
rho_W = 19.17 and rho_epoxy = 1.075 g/cm3 are solved from those two recipes (ideal mixing, no porosity).
The docs' matching-layer masses actually correspond to 86.9 wt% (25.98/(25.98+3.92)); results agree within ~1 %.

Usage: tungsten_epoxy.py <volume_mL> <W_weight_fraction_%> [--rho-epoxy 1.075] [--ratio 0.8]
"""
import argparse

RHO_W = 19.17  # g/cm3, fitted to the open-UST recipes (handbook 19.25-19.3)


def masses(volume_ml, wt_pct, rho_epoxy=1.075, hardener_per_resin=0.8):
    w = wt_pct / 100.0
    # mixture density for weight fraction w (ideal mixing)
    rho_mix = 1.0 / (w / RHO_W + (1 - w) / rho_epoxy)
    total = rho_mix * volume_ml
    m_w = w * total
    m_epoxy = total - m_w
    m_resin = m_epoxy / (1 + hardener_per_resin)
    m_hard = m_epoxy - m_resin
    vol_frac = (m_w / RHO_W) / volume_ml
    return m_w, m_resin, m_hard, rho_mix, vol_frac


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("volume_ml", type=float)
    ap.add_argument("wt_pct", type=float)
    ap.add_argument("--rho-epoxy", type=float, default=1.075)
    ap.add_argument("--ratio", type=float, default=0.8, help="hardener/resin by weight")
    a = ap.parse_args()
    m_w, m_r, m_h, rho, vf = masses(a.volume_ml, a.wt_pct, a.rho_epoxy, a.ratio)
    print(f"tungsten  {m_w:8.2f} g\nresin     {m_r:8.2f} g\nhardener  {m_h:8.2f} g")
    print(f"density   {rho:8.2f} g/cm3, W volume fraction {vf*100:.1f} %")
