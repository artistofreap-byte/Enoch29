# ENOCH-29

**Independent computational and historical research**  
**Researcher and creator:** Tiffany J. Mathias Bowman  
**Status:** Experimental; reproducible calculations, historical interpretations remain under review.

ENOCH-29 studies the 364-day calendar and solar-gate itinerary in 1 Enoch 72–82, a Fibonacci-like recurrence modulo 29, computational calendar partitions, modern solar-position approximations for Jerusalem, and exploratory comparisons with the 29-symbol Gematria Primus alphabet associated with Cicada 3301.

> No direct historical or operational connection between Cicada 3301 and the Book of Enoch has been established. Numerical similarity is not proof of shared origin, encoding, or intent.

## Completed work

- **Earlier research phases:** calendar arithmetic, six-block comparisons, recurrence analysis, historical-gate reconstruction, alternative calendar arrangements, and experimental Gematria Primus-inspired cipher code are retained in this repository.
- **Phase 11:** working monthly gate reconstruction, 364-day/four-quarter checks, approximate Jerusalem solar model, modulo-29 period verification, and exported results.
- **Phase 12:** annual solar-position approximation, seasonal marker comparison, CSV/JSON exports, and validation report. The Phase 12 script here is a reproducible repository implementation based on the documented method and reported outputs; it is not represented as a byte-for-byte copy of the user's local PyCharm file.

## Core mathematical model

The recurrence is `a(n) = (a(n-1) + a(n-2)) mod 29`, with seeds 3 and 5. Its ordered pair-state period is 14. Since `364 = 26 × 14`, a 364-step sequence contains 26 complete periods. This follows from the selected arithmetic and does not by itself imply historical intent.

The working monthly lengths are `[30,30,31,30,30,31,30,30,31,30,30,31]`, totaling 364 days. The four 31-day months are included in the 364-day total. The working monthly eastern-gate route is `4,5,6,6,5,4,3,2,1,1,2,3`, producing gate totals 61,60,61,61,60,61.

The separate experimental six-block partition `(61,61,61,61,60,60)` is not the historical monthly gate itinerary. Do not conflate these models.

## Run

Python 3.10+; core modules use the standard library. From the repository root:

```bash
python -m unittest discover -s tests -v
python -m enoch29.phase11_gate_verification
python -m enoch29.phase12_solar_gate_analysis
```

Some preserved scripts are standalone and document their own command-line usage in the relevant README. Generated Phase 11/12 data are written to `results/`.

## Repository map

- `enoch29/` — primary research modules and Phase 11/12 scripts
- `tests/` — tests retained from previous research packages
- `research/` — methods, scope, evidence standards, and historical notes
- `results/` — previously generated tables and reports plus reproducible Phase 11/12 outputs
- `extended_archive/` — preserved earlier extended package files and experimental cipher engine
- `phase11_archive/` — complete Phase 11 package snapshot
- `gematria_primus_module/` — earlier standalone alphabet/cipher module

## Research limitations

The six gates are a cosmological model in the ancient text; exact modern azimuth boundaries are not supplied by the text. Solar calculations are modern approximations, not evidence of ancient measurement. The working transcription must be checked against a named critical edition/translation. Cipher outputs are experimental; test keys and sample strings are not authenticated Cicada 3301 plaintext.

## Attribution and reuse

**Creator and independent researcher: Tiffany J. Mathias Bowman.** No open-source license is granted in this package. All rights reserved unless the author adds a license.


## Licensing

- **Source code:** MIT License (`LICENSE`).
- **Original research documentation and datasets:** Creative Commons Attribution 4.0 International (`LICENSE-DOCS`).
- **Third-party materials:** See `THIRD-PARTY-NOTICES.md`; third-party rights are not relicensed here.

These licenses apply only to original material the author has the right to license.
