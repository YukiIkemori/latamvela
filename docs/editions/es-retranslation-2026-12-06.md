# Spanish (es) retranslation, 2026-12-06

All 219 guides retranslated from the current English by Claude Sonnet 5.5 workers (65k-character chunks, no machine
translation), numbers formatted with `translation_numbers.py`, keywords added to 37 guides (the English has none).

## Acceptance (Yuki, 2026-12-06): 150 random long strings per country, read against the English by an agent that did not translate them
Pass rule: at most 5 real errors, at most 1 booking-critical. Errors counted before fixing; each repeating pattern was then fixed across the country.

| Country | Seed | Real errors | Booking-critical | Result |
|---|---:|---:|---:|---|
| Peru | 9990 | 3 | 0 | pass |
| Chile | 17901 | 1 | 0 | pass |
| Argentina | 1108 | 2 | 1 | pass |
| Brazil | 11913 | 5 | 0 | pass (at the limit; 42 strings of two repeating patterns fixed) |
| Colombia | 14152 | 2 | 0 | pass |
| Mexico | 29740 | 0 | 0 | pass |
| Costa Rica | 24897 | 4 | 0 | pass |
| Ecuador | 19426 | 0 | 0 | pass |
| Bolivia | 29484 | 3 | 0 | pass |
| Guatemala | 18343 | 1 | 0 | pass |
| Panama | 28851 | 1 | 0 | pass |

No country failed, so no full re-read was needed. Another reviewer should draw with a seed not listed here.

## Held overlays
27 guides still raise `translation_check` errors that are checker misreads (thousands separators, street numbers or "4x4" read as amounts, address-only strings, "2 March" read as 2028). Main keeps their published Spanish; the new translations are on branch `claude/es-held-overlays` (`docs/handover-es-held-overlays.md`) and wait for a checker fix. The other 192 overlays are `published`.
