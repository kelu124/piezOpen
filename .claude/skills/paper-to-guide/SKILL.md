---
name: paper-to-guide
description: Turn a fetched paper/thesis/project about building ultrasound transducers into (a) a literature note literature/<key>.md and (b) a step-by-step build guide guides/<key>.md, using the templates here. Use after fetch-paper, for each relevant source. piezOpen repo only.
---

# paper-to-guide

Read the whole source (`pdftotext -layout`, then Read with `pages:` for figures/tables of the
fabrication section). Extract only what is written; mark anything you infer as *inference*;
write "not reported" for missing values. Cite page/section/figure for each number.

## literature/<key>.md

```markdown
# <Title> (<Authors>, <Year>)
Key: <key> · Source: <venue/DOI/URL> · PDF: data/articles/<key>.pdf
## One-line summary
## Transducer type
single / linear array / 2D / ring · flat / focused · fc, BW(-6 dB), element count, pitch, aperture
## Materials
piezo (grade, supplier, dims) · backing · matching layer(s) · lens · electrodes · housing · cable
## Process
key steps in order
## Performance reported
fc, -6 dB BW, sensitivity / insertion loss, axial/lateral resolution, crosstalk, impedance
## Cost / tools
## Relevance to piezOpen
off-the-shelf friendly? frequency fit? usable with a HV pulser (≤100 V) + AD8334-class AFE?
## Limitations / open questions
```

## guides/<key>.md

```markdown
# Build guide — <short name> (after <Authors> <Year>)
> Summarised how-to from [<key>](../literature/<key>.md). Values are the paper's unless marked *inference*.
## What you get        (specs table)
## Bill of materials   (item | spec | qty | source in paper | off-the-shelf alternative)
## Tools
## Steps               (numbered; each with the paper's numbers: thickness, cure time/temp, pressure…)
## Design numbers      (λ/4 matching thickness, backing impedance, focal length… with formula)
## Testing             (impedance analyser / pulse-echo off a steel block / hydrophone)
## Hooking it to the pulser/AFE
## Pitfalls reported
## Deviations / upgrades suggested (*inference*)
```

Then add a line to `literature/REVIEW.md` (comparison table) and tick the TODO via `commit-and-log`.
