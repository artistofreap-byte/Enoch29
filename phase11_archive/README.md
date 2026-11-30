# ENOCH-29 — Phase 11: Independent Six-Gate Verification

**Researcher:** Tiffany J. Mathias Bowman

This module separates the working textual reconstruction of the solar-gate route in 1 Enoch 72 from the project's computational six-block model and Fibonacci-like recurrence modulo 29.

## Included
- Monthly gate route: `4, 5, 6, 6, 5, 4, 3, 2, 1, 1, 2, 3`
- 364-day / four 91-day-quarter validation
- Four seasonal extra days in months III, VI, IX, XII (included in 364)
- Approximate sunrise/sunset azimuth and daylight calculations for Jerusalem (31.8° N)
- Modulo-29 recurrence checks
- CSV and JSON results plus unit tests

## Run in PyCharm
Open this folder, then run in its terminal:
```bash
python -m unittest discover -s tests -v
python -m enoch29.phase11_gate_verification
```
Generated files appear in `results/`.

## Research cautions
The gate route is a working transcription, not a claim that the six gates are six equal consecutive blocks. The four 31-day months are part of the 364-day year; do not add four more days. Solar geometry is approximate and does not establish ancient gate coordinates. The modulo-29 sequence is an independent hypothesis; no connection to Cicada 3301 is proven.

## Selected scholarship
- Eshbal Ratzon, “The Gates Cosmology of the Astronomical Book of Enoch,” *Dead Sea Discoveries* 22(1) (2015), 93–111. https://doi.org/10.1163/15685179-12341336
- Andrei A. Orlov, “Enoch, Astronomical Book of (1 Enoch 72–82),” Marquette University Enoch Dictionary.
- Henryk Drawnel, “Early Babylonian Astronomy and the Duration of the Nychthemeron in 1 En. 72:8–32,” *Revue de Qumran* 36(2) (2024), 231–247.

No license selected; all rights reserved unless the author adds one.
