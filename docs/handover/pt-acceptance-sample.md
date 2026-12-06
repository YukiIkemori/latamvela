# pt acceptance sample (2026-12-06)

Independent reviewers (not the translators, not the fidelity reviewers) read 150 random long strings per country
(published pt overlays of this PR only; the 47 held overlays are excluded). Pass rule: at most 5 rows with a real error and at most 1 booking-critical.

| Country | Seed | Rows with a real error | Booking-critical | Result |
| --- | --- | --- | --- | --- |
| argentina | 1079 | 0 | 0 | PASS |
| bolivia | 1037 | 1 | 0 | PASS |
| brazil | 1082 | 0 | 0 | PASS |
| chile | 1077 | 0 | 0 | PASS |
| colombia | 1014 | 2 | 0 | PASS |
| costa-rica | 1035 | 0 | 0 | PASS |
| ecuador | 1040 | 2 | 0 | PASS |
| guatemala | 1024 | 0 | 0 | PASS |
| mexico | 1028 | 1 | 0 | PASS |
| panama | 1047 | 1 | 0 | PASS |
| peru | 1025 | 1 | 0 | PASS |

All errors found were fixed and checked for repeats in the same country (none repeated).
