# Six Gates and Calendar Comparison — Research Method

## Research questions
1. How does the six-part computational partition of a 364-day year behave?
2. How does 364 compare arithmetically with Julian and Gregorian years?
3. What is the actual recurrence period for seeds 3 and 5 modulo 29?
4. Can a historical solar-gate schedule from a specified translation of 1 Enoch 72 be transcribed and compared without forcing a match?

## Computational partition
The current Phase 3 partition is 61, 61, 61, 61, 60, 60 days. Its ranges are 1–61, 62–122, 123–183, 184–244, 245–304, and 305–364. This is an experimental partition, not a quotation from the ancient text.

## Calendar arithmetic
A 364-day year contains 52 seven-day weeks. Compared with a 365-day common Gregorian year, it differs by one day; compared with a 366-day leap year, it differs by two days. These arithmetic comparisons do not imply a direct historical conversion between calendar traditions.

## Fibonacci recurrence
The recurrence is `x[n] = (x[n-1] + x[n-2]) mod 29`, initialized with 3 and 5. The period is calculated from the ordered pair state `(x[n], x[n+1])`; do not assume a 14-step period without verification.

## Historical gate transcription protocol
1. Identify the exact translation and edition of 1 Enoch 72.
2. Transcribe each month/interval exactly as printed.
3. Record whether the passage describes days, gate positions, or durations.
4. Keep eastern sunrise gates distinct from western sunset gates.
5. Independently check the transcription.
6. Only then compare it with the computational partition.

## Evidence standards
A repeated number, matching total, or similar distribution is a lead for testing, not proof of shared origin. A Cicada 3301 connection requires a documented puzzle input, a predeclared transformation, reproducible output, and independent verification.
