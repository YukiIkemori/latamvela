# Romanian re-translation (wave 1-3 English), 2026-12-06

Translator: Claude (Sonnet) workers; checkers/reviewers were separate workers that did not translate.
Scope: 219 guides in 11 countries. 161 are published (overlay of the current English); 58 are held (see below).

## Checks
- `translation_check` 0 errors on the 161 published; `translation_numbers` applied; `translation_qa short` only short titles.
- Full independent fidelity review of every string of the 161 guides (29 reviewer groups): 258 errors found, all fixed
  (4 booking-critical: price notation with comma vs dot, "each way" read as one way, "may not" read as "might not",
  arrival-day table market row). Typical slips: "Mondays" read as months, "buffer" as tank, "Book X first" as "the first".
- Acceptance sample (Yuki's rule: 150 random strings per country, pass at <=5 errors and <=1 booking-critical):
  - Seed 20261206 (all 219 guides, before the fidelity pass): argentina 1, bolivia 2, brazil 3, chile 2, colombia 1,
    costa-rica 2, ecuador 1 (1 booking-critical: "both island flights"), guatemala 0, mexico 1, panama 0, peru 2. All pass; errors fixed.
  - Seed 20261207 (the 161 published guides only, after the fidelity pass): argentina 1, colombia 1, the other nine 0;
    0 booking-critical. All pass; the two errors fixed.

## Held (58 guides)
Their new Romanian is on branch `claude/ro-held-overlays`; the overlays on this branch are main's earlier published ones.
Reasons: English has fewer than 3 `keywords` (checker error, English not changed here) or a checker false positive
(e.g. "Route 40, 1,392 km", "Tuesday 2 March" read as 2028). Decision on the checker/English is Yuki's.
