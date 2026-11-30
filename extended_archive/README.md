# ENOCH-29 — additive research extension

This package extends, rather than replaces, the prior Gematria Primus-inspired cryptanalysis work. The original `cicada_gp_engine.py` is preserved byte-for-byte from the retrieved Library copy. The prior README is retained as `README_original_preserved.md`.

## What's added

- `enoch29/calendar_model.py`: 1 Enoch 72 monthly gate itinerary, historical gate totals, four 91-day quarters, and the separate existing user-defined six-block partition.
- `enoch29/fibonacci29.py`: recurrence modulo 29 using seeds 3 and 5; pair-period computation and 364-day summary.
- `enoch29/calendar_comparison.py`: arithmetic comparison of 364-day, Julian, Gregorian, and approximate tropical-year lengths.
- `research/`: historical table, modern calendar context, and evidence/limitations.
- `tests/test_enoch29.py`: deterministic tests for the added modules.
- `results/`: generated CSV and text outputs.

## Run tests

From this directory:

```bash
python -m unittest discover -s tests -v
```

## Regenerate results

```bash
python generate_results.py
```

## Important distinction

The historical solar-gate itinerary in 1 Enoch 72 is not the same thing as the pre-existing six consecutive computational blocks (61, 61, 61, 61, 60, 60). The historical monthly route is 4,5,6,6,5,4,3,2,1,1,2,3; aggregating both passages for each gate gives totals 61,60,61,61,60,61. The historical gate totals are not six chronological consecutive calendar blocks.

The modulo-29/Fibonacci model is an independent experiment. No claim is made that 1 Enoch or Cicada 3301 used this recurrence.

## Preserved originals

- `cicada_gp_engine.py` — copied from the prior Library file, not modified.
- `cicada_gp_engine_earlier_copy.py` — earlier snapshot retained separately.
- `README_original_preserved.md` — original README retained separately.
