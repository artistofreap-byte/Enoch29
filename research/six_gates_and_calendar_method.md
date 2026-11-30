# Six Gates and Calendar Method

## Two distinct gate models

### Historical monthly route

`historical_gate_reconstruction.py` encodes a twelve-month working schedule. Each month is assigned an eastern gate, a duration, and a direction label. Gate totals are obtained by summing the durations of months assigned to each gate.

The encoded sequence is:

| Month | Eastern gate | Days | Direction |
|---:|---:|---:|---|
| 1 | 4 | 30 | northward |
| 2 | 5 | 30 | northward |
| 3 | 6 | 31 | northward |
| 4 | 6 | 30 | southward |
| 5 | 5 | 30 | southward |
| 6 | 4 | 31 | southward |
| 7 | 3 | 30 | southward |
| 8 | 2 | 30 | southward |
| 9 | 1 | 31 | southward |
| 10 | 1 | 30 | northward |
| 11 | 2 | 30 | northward |
| 12 | 3 | 31 | northward |

This is the project's current transcription/model. Verify it against the primary text and a named scholarly translation before treating it as definitive.

### Computational six-block partition

`dual_gate_analysis.py` defines six consecutive computational blocks with lengths 61, 61, 61, 61, 60, and 60 days. This is a separate experimental partition, not a claim about the historical positions or durations of the celestial gates.

## Recurrence

The recurrence is `a(n) = (a(n-1) + a(n-2)) mod 29`, with initial values 3 and 5. `fibonacci_analysis.py` calculates the sequence and detects its pair-state period.

The 364-day year contains 26 periods because 364 is divisible by 14. This relationship is arithmetic and does not itself demonstrate historical intent.
