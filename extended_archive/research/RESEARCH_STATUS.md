# ENOCH-29 research status and evidence boundaries

## Preserved prior work

The original `cicada_gp_engine.py` and `README_original_preserved.md` are copied into this extension package without edits. `cicada_gp_engine_earlier_copy.py` is retained as a separate earlier snapshot. The calendar work is additive and does not alter the original Gematria Primus-inspired cipher implementation.

## Established calculations in this package

- The Enoch 72 monthly route used here is: gates 4, 5, 6, 6, 5, 4, 3, 2, 1, 1, 2, 3.
- Month lengths used from 1 Enoch 72 are 30, 30, 31 repeated four times, totaling 364.
- The four 3-month quarters total 91 days each.
- Aggregating the two monthly passages assigned to each numbered gate gives historical gate totals 61, 60, 61, 61, 60, 61.
- The pre-existing computational partition remains 61, 61, 61, 61, 60, 60. It has the same multiset of lengths but a different order and different boundary placement. It is not identical to the historical gate schedule.
- For recurrence seeds 3 and 5 modulo 29, the ordered pair period is 14. A 364-step stream therefore contains 26 complete periods; 364 mod 29 = 16. The 14 values in one period contain 10 distinct residues.

## Interpretive limits

1 Enoch 72 describes a cosmological solar-gate itinerary. The six 60/61-day computational blocks are a separate experimental partition. Matching the multiset of block lengths does not demonstrate that the ancient text encoded this partition or Fibonacci arithmetic.

The modulo-29 sequence is a mathematical experiment. No evidence in the cited chapter specifies Fibonacci numbers, modulus 29, seeds 3 and 5, or a connection to Cicada 3301.

## Sources to consult

- 1 Enoch 72:6–33, especially the monthly gate itinerary and 364-day total.
- Nickelsburg, *1 Enoch: A New Translation* (1984), overview of the Astronomical Book and 364-day calendar.
- R. H. Charles translation, 1 Enoch 72, as one English witness; translations and verse numbering can differ.

## Next validation requirements

- Record the exact edition/translation used for every quoted verse.
- Keep east-gate and west-gate labels distinct; the monthly table records the eastern rising gate and corresponding western setting gate.
- Decide explicitly whether four 31-day months are ordinary month lengths or separate intercalary days in the chosen calendar interpretation. This package treats them as 31-day months for arithmetic, while noting that some descriptions explain them as additional quarter-days.
- For any Cicada comparison, identify a specific original puzzle artifact and publish a pre-registered test that could fail. Do not infer a connection from numerical resemblance alone.
