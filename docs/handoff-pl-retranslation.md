# Polish (pl) retranslation: status (2026-12-06, updated)

Finished. 186 of 219 pl overlays are retranslated from the wave-3 English, fidelity-checked by workers that did not translate them, and marked `published`. The other 33 guides are held back: their live versions from `main` are restored in this branch, and the new translations are kept on branch `claude/pl-held-overlays`, because `translation_check.py` reports errors on correct Polish for them (list below). English files and checkers were not changed.

Held guides (checker error, Polish is correct): the "fewer than 3 keywords" ones (English has only 2 keywords): argentina (argentina-10-days, argentina-7-days, bariloche, best-time-argentina, el-calafate, el-chalten, entry, festivals-and-events, food, puerto-iguazu, solo-female-travel, transport, ushuaia, where-to-stay), costa-rica (festivals-and-events, food, puerto-viejo-and-cahuita, san-jose), ecuador (festivals-and-events, food), bolivia (copacabana-and-isla-del-sol, la-paz, salar-de-uyuni). Number/date/currency misreads: puerto-varas-and-frutillar, money-argentina, brazil-10-days, first-trip-costa-rica, health-and-safety-costa-rica, where-to-stay-costa-rica, health-and-safety-ecuador, money-ecuador, first-trip-panama, panama-trip-cost. Also the el-calafate "identical to English" (a proper-name address).

Cross-guide wording left unchanged (style, not errors): airport "port lotniczy" spelling, "Panama City"/"miasto Panama", "Pao de Acucar" in Rio, "fawela/favela", currency order, capitalised Ty/Cie.

## Acceptance sample (2026-12-06)
150 random long strings per country, read by agents that neither translated nor fidelity-checked them (seeds in brackets). Rule: at most 5 real errors and at most 1 booking-critical per country.
peru 1/0 (6601), chile 2/0 (7939), argentina 0/0 (9875), brazil 1/0 (4305), colombia 0/0 (7592), costa-rica 0/0 (9055), ecuador 3/0 (3253), bolivia 3/0 (7524), mexico 2/0 (2138), guatemala 5/0 (8458; "ending in Panajachel" calque fixed everywhere), panama 1/0 (8080). All PASS. Every error found was fixed, with a grep for the same wording. The 33 held guides were not sampled (they stay at their live version).
