# Finnish (fi) retranslation of the 219 expanded English guides — 2026-12-06

Branch `claude/latamvela-fi-translation`. Translator: Claude (Sonnet 5.5), workers in parallel; informal singular (sinä). English, the checker and other languages unchanged.

## Stages
- Translation: all 11 countries from the current English (after wave 3). Statuses stamped `translated`.
- Fidelity review: 69 groups of 1-4 guides, every string read against the English by workers that did not translate it. About 1,000 real errors fixed (recurring: month ranges like `kesä–elokuu`, `from` prices, `advised against` softened, non-resident, cuts of meat, English left in source labels, English-style number formats).
- Cross-guide sweep: month ranges, airport / tourism-board / UK Foreign Office names, `ohjaamo`, `savu-uuni`, apostrophe-inflected names.
- Acceptance sample (independent workers, 150 long strings per country, seed 71206): real-error rows (booking-critical) — peru 2 (0), chile 6 (6) FAIL, argentina 3 (0), brazil 1 (0), colombia 1 (0), mexico 4 (0), costa-rica 0 (0), ecuador 0 (0), bolivia 2 (0), guatemala 0 (0), panama 2 (0). Chile failed on English-style thousands commas in `chile-trip-cost`; fixed across the country and re-drawn with seed 71207: 3 rows (0 booking-critical) PASS. Rule: at most 5 rows, at most 1 booking-critical.

## Held articles
`translation_check` still reports ERROR on 45 guides; every remaining one is a known checker false positive (address numbers such as `Route 5, 1,050 km` read as numbers, names and addresses identical to English, `1 098,789` read as 98 and 789, `tammikuusta … 2027` date flags, `under 12` read as USD). Per project rule these are not promoted: the page on `main` is restored and the new translation is kept on branch `claude/fi-held-overlays`.

- argentina: argentina-10-days, argentina-7-days, argentina-trip-cost, bariloche, el-chalten, food-argentina, solo-female-travel-argentina, transport-argentina
- bolivia: money-bolivia
- brazil: brazil-10-days, brazil-7-days
- chile: chile-10-days, chile-7-days, chile-trip-cost, chiloe, first-trip-chile, food-chile, puerto-varas-and-frutillar, san-pedro-de-atacama
- costa-rica: health-and-safety-costa-rica, where-to-stay-costa-rica
- ecuador: ecuador-trip-cost, health-and-safety-ecuador, money-ecuador, where-to-stay-ecuador
- guatemala: antigua-guatemala, food-guatemala, guatemala-10-days, guatemala-7-days, volcano-hikes-near-antigua
- mexico: entry-mexico, first-trip-mexico, mexico-10-days, mexico-7-days, mexico-city, mexico-trip-cost, money-mexico, playa-del-carmen, transport-mexico, tulum
- panama: entry-panama, first-trip-panama, panama-10-days, panama-7-days
- peru: first-trip-peru

## Status
The other 174 guides are `published` (reviewed then published). `content/_frozen/` is untouched. Build, `validate.py --origin https://latamvela.com` and 344 unit tests pass locally.
