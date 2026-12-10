# data: triage incoming (6 items)
- Date: 2026-12-10
- Commit: 26d5cc7
## What
- `casavant2026accessible`: T. Casavant, *Development of an Accessible Ultrasound Tomography System*, Penn State MSc 2026. This is the thesis the owner named at the start. It is not Roberts' open-UST, which is what 2026-12-09 assumed (see the 13eb6d5 note). Casavant builds a 16-element, 1.3 MHz APC850 array as a PZT slab glued to a PCB, then diced, for about $22 per array.
- `roberts2019flexuct`, `hu2022affordable`, `mitra2024pcb`, `eames2008sonicwindow` are now fetched (owner) and ticked in ACTION_LUC.
- Deleted a second copy of `le2025fabrication` (cmp showed it identical).
- Added `javid2024modular` to ACTION_LUC P1: the procedure Casavant follows. Its DOI is unresolved because the network is down.
## Why
The owner dropped these PDFs from ACTION_LUC, plus the reference thesis.
## Next
casavant2026accessible note + guide (top of TODO), then hu2022affordable.
