# Norwegian (no) retranslation, 2026-12-06: acceptance sample

Translator: Claude (Sonnet 5.5). Full fidelity review of all 19 groups by other agents. Then, per country, a random sample of
150 long strings (seed 101, `tools/translation_sample.py`, the 43 overlays kept from `main` skipped) read against the English by a further agent that
did not translate or review them. Rule: at most 5 rows with a real error and at most 1 booking-critical; otherwise full re-read and a new seed.

| Country | Rows with real error / 150 | Booking-critical | Result |
|---|---|---|---|
| argentina | 0 | 0 | PASS |
| bolivia | 3 | 1 ("ved middagstid" for noon, fixed in 9 places) | PASS |
| brazil | 1 | 0 | PASS |
| chile | 3 | 0 | PASS |
| colombia | 2 | 0 | PASS |
| costa-rica | 5 | 0 | PASS (at the limit; the four repeating terms fixed everywhere) |
| ecuador | 1 | 0 | PASS |
| guatemala | 2 | 0 | PASS |
| mexico | 2 | 0 | PASS ("Highway NNN" left in English, 33 strings fixed) |
| panama | 1 | 0 | PASS |
| peru | 4 | 0 | PASS |

All fixes applied; patterns were grepped through the country's `no` overlays. 43 overlays held back by checker false positives stay as on `main`
(new translations on branch `claude/no-held-overlays`) and were not sampled.
