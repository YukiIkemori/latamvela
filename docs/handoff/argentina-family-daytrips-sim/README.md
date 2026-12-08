# Argentina: family, day-trip and SIM guides — work memo (paused 2026-12-08)

Paused on Yuki's instruction (2026-12-08 17:08 UTC: stop all threads and save). No PR opened yet; nothing merged.

- Branch: `claude/project-thread-vim3cd` (from main 5230b58). Shared code per the coordinator's 11-country rule:
  `FIRST_NIGHTS_RE` + `connectivity`, `answer_booking_allowed` allows `family-`/`day-trips-`, edition_lint 5a exempts them.
- Guides (kind planning): `family-argentina`, `connectivity-argentina`, `day-trips-from-buenos-aires`,
  `day-trips-from-mendoza`, `day-trips-from-salta`. Registry rows added with status `drafted` (still drafted).

## Done
1. English written (one writer agent per guide), 26 photos approved from Commons.
2. One blind score each (contract = `score-<slug>.md`): family 8, connectivity 7.5, Buenos Aires 7, Mendoza 8, Salta 7.5.
3. Independent review per guide: fact check, photo check, contract fixes (one round), marked reviewed
   (`review.status` published, factCheckedOn/photosApprovedOn/offersCheckedOn 2026-12-08). Tally in `contract-<slug>.md`:
   - family 14/15 fixed; connectivity 11/13; Mendoza 11/15 (all 5 booking-critical fixed, Uco night partly);
     Salta 12/14 (2 booking-critical partly: lunch/fuel prices, coach fares not published);
     Buenos Aires 9/15 — 4 booking-critical open only because operators publish no readable data
     (Areco coach, all-in lunch/taxi, El Ombú price, Buquebus fares). Decide whether it ships with them stated as gaps.

## Next steps
1. Checklist close by a fresh agent (contract items only, no new findings; second fix round allowed if needed).
2. Set registry rows to `published` for passed guides; re-add family-argentina's link to day-trips-from-buenos-aires.
3. Build + validate (`--origin https://latamvela.com`), then 14-language translation (latamvela-translate, Sonnet,
   one worker per language), translation check per `10-translation-check-prompt.md` (~150 rows/language,
   known mistranslation patterns), statuses reviewed → published.
4. Before merging: merge latest main (other country threads edit the same three shared lines — identical text),
   open PR (draft → ready for one CI run), merge, check the live pages.

## Errors found in OTHER Argentina guides (not edited, to avoid staling their translations)
- mendoza.json: "a few kilometres beyond Uspallata, Puente del Inca" (it is ~75 km further, past Los Penitentes);
  Horcones trail "closes in winter" (park: open all year, weather permitting; also argentina-10-days);
  Confluencia ARS 55,000 (2025-26 rate; 2026-27 decree 66,000; also argentina-7-days/10-days).
- entry-argentina: Colonia ferries "from the Buquebus terminal" — Colonia Express uses its own terminal (Puerto Madero Sur).
- SIM budget differs: argentina-trip-cost / argentina-10-days ARS 36,000 for two vs 7-days/family ARS 18,000;
  those guides say "top-ups from ARS 9,000" but Personal's minimum in the app is ARS 4,000 (9,000 = 2 GB bonus threshold).
- KAYAK flight ranges moved (BA–Iguazú USD 96–186, BA–Bariloche 113–225 on 12-08 vs 94–183 / 110–215 on 12-02).
