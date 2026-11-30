# ENOCH-29 additive extension

This package is designed to be copied into the existing PyCharm project shown in the screenshot. It does **not** replace `gate_analysis.py`, `calendar_analysis.py`, `cipher.py`, `alphabet.py`, `phase_3_calendar_findings.md`, or the existing tests.

## Merge safely

1. Make a backup or commit your current project to Git first.
2. Extract this ZIP.
3. Copy the ZIP's `enoch29/` files into your existing `enoch29/` folder. Keep the existing `__init__.py`; do not overwrite it.
4. Copy `tests/test_extended_research.py` into your existing `tests/` folder.
5. Copy `research/` into your existing `enoch29/research/` folder. If a file with the same name exists, compare before replacing.
6. The runner writes new CSV/JSON files into the project-root `results/` folder.

## Run from the project root

```bash
python -m unittest discover -s tests -v
python -m enoch29.run_extended_research
```

If your current package uses a different import layout, run the modules from the project root and tell me the exact traceback; do not rename or delete existing modules to make imports pass.

## What this extension tests

- Your existing six computational blocks: 61, 61, 61, 61, 60, 60.
- The arithmetic of 364 days, 52 weeks, `364 mod 29 = 16`, and `364 / 14 = 26`.
- The Fibonacci-like recurrence starting at 3 and 5 modulo 29.
- Cumulative day-count differences between a fixed 364-day year and Gregorian/Julian calendar year lengths.

## Historical caution

The six computational blocks are not presented as the historical gate schedule in 1 Enoch 72. The Book's solar-gate account describes changing sunrise/sunset positions and monthly movement. A faithful day-by-day historical comparison requires selecting a translation and transcribing its month-by-month intervals. This package intentionally does not invent that transcription or claim that matching group-size distributions prove a historical connection.

## Existing files preserved

The extension is additive. Your current `gate_analysis.py`, `calendar_analysis.py`, `cipher.py`, `alphabet.py`, and Phase 3 findings remain authoritative until you choose to merge or revise them. The separate Cicada/Gematria Primus cipher engine should remain separate from calendar calculations.
