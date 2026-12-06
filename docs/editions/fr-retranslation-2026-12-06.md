# French (fr) re-translation of the 219 expanded guides (2026-12-06)

Translator: Claude Sonnet 5.5 (workers, 40 chunks for Peru, Mexico, Guatemala, Panama; the other seven countries came from the earlier session on
`claude/project-thread-1y9f5l`). Source: English of main 3af6fce5 (waves 1-3).

## Stages
1. Translation of every string by stable IDs; `translation_check` errors fixed (41 guides had fewer than 3 keywords because the English has 0-2: a third French keyword was added to the overlay).
2. Independent fidelity review of every string by workers that did not translate (55 groups of 1-4 guides, all 11 countries; about 190 real errors fixed, 2 to 3 booking-critical per country at most).
3. Cross-guide sweeps: "à N à M" ranges, elision of "héler", "Guatemala City", "environ de".
4. Acceptance sample (Yuki, 2026-12-06): 150 random long strings per country, drawn by `translation_sample.py`, read by a worker that translated and reviewed nothing in that country. Pass: at most 5 rows with a real error and at most 1 booking-critical.

| Country | Seed | Rows with a real error / 150 | Booking-critical | Result |
|---|---|---|---|---|
| Peru | 5529 | 0 | 0 | pass |
| Chile | 2067 | 0 | 0 | pass |
| Argentina | 6755 | 0 | 0 | pass |
| Brazil | 5139 | 0 | 0 | pass |
| Colombia | 4678 | 0 | 0 | pass |
| Mexico | 7927 | 0 | 0 | pass |
| Costa Rica | 6955 | 3 | 1 (should vs must on the life jacket, fixed) | pass |
| Ecuador | 4780 | 3 | 0 ("vols entre les îles" for island flights, fixed everywhere in the guide) | pass |
| Bolivia | 4646 | 0 | 0 | pass |
| Guatemala | 9424 | 2 | 0 | pass |
| Panama | 1923 | 1 | 0 | pass |

All errors found were fixed in the files (and the same wording elsewhere in the country). No country needed a second draw.

## Held (20 guides): main's published fr version kept, new translation on `claude/fr-held-overlays`
Held because the checker misreads them (the French is correct): wrong year inferred for "Tuesday 2 March" (first-trip-panama, panama-trip-cost), English-style
"1,098.789" / "EUR 1,756.062" / "88,800" / "1,050 km" numbers, "day 4" read as MXN, "QAR" in a FAQ, CLP/ARS/USD ranges written "13-17" in words, a date range in money-bolivia, address strings
identical to English (food-peru), and numbers the checker splits (health-and-safety-costa-rica 8,300, where-to-stay-costa-rica 30,300, health-and-safety-ecuador).
List: buenos-aires, transport-argentina, ushuaia, money-bolivia, brazil-10-days, transport-brazil, chiloe, puerto-varas-and-frutillar, corcovado-and-drake-bay,
health-and-safety-costa-rica, where-to-stay-costa-rica, health-and-safety-ecuador, money-ecuador, mexico-trip-cost, entry-mexico, first-trip-mexico,
transport-mexico, first-trip-panama, panama-trip-cost, food-peru. They publish after the checker is fixed or the English wording is changed (Yuki decides; checkers and English untouched here).

## Open (not errors)
- Style inconsistencies across guides (currency order "MXN 210" / "210 MXN", straight vs curly apostrophes, "gamme moyenne" vs "milieu de gamme") were left.
- English-side notes from the reviewers: first-trip-bolivia El Alto 4,070 m vs 4,150 m; el-calafate Minitrekking ages 10-65 vs 8-65; best-time-argentina Aconcagua season 1 Nov vs 1 Dec; cancun Mercado 28 vs 23; cuenca Ingapirca 20 vs 30 per slot.
