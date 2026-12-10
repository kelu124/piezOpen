# Tagging an article (data/articles/tags.json)

One entry per article key, after its one-pager is written. Values for every list field MUST come from
`data/articles/tags_vocab.json` (validated by `python3 scripts/build_tags.py`, which also writes `TAGS.md`).
Tag from the one-pager (and the PDF if the one-pager is silent). Describe **what the paper itself built/did**,
not what it cites.

```json
"<key>": {
  "kind": ["single-element"],              // 1+ of: single-element, array, material, electronics, modelling, measurement, system, review
  "array_layout": ["none"],                // none for non-arrays; else linear, 2d-matrix, sparse-2d, row-column, ring, annular, multi-element-holder, flexible
  "focus": ["flat"],                       // flat, lens, fresnel-lens, curved-piezo, press-focused, electronic, n/a (materials/electronics papers)
  "piezo": ["pzt-disc"],                   // what the active element is; n/a if none
  "band_mhz": [2.0, 2.0],                  // [lo, hi] centre frequencies actually built/measured; null if none
  "actions": ["buy-elements", "solder-wires", "cast-backing"],   // steps needed to REPRODUCE the build, in order
  "materials": ["pzt-ceramic", "araldite", "tungsten-powder"],   // consumables needed to reproduce
  "equipment": ["soldering-iron", "oven", "oscilloscope"],       // tools needed to reproduce
  "complexity": 2,                         // 1 kitchen-table … 5 cleanroom (see vocab); judge by the hardest REQUIRED step
  "diy_relevance": 3,                      // 1-3, same as the one-pager stars
  "stack_fit": "needs-tuning",             // fit with STHV748 pulser + AD8334/AD9633 AFE: direct, needs-tuning, needs-preamp, needs-hv-change, out-of-band, n/a
  "cost": "$22 per array",                 // only if the paper reports it, else null
  "summary": "≤ 20 words: what it is and the one reusable trick"
}
```

Rules: reviews/modelling/electronics papers still get actions/materials/equipment for what they describe
(may be short lists, or [] if nothing physical). Don't invent: if unsure leave the tag out. No new vocabulary
terms without adding them to tags_vocab.json (and saying so).
