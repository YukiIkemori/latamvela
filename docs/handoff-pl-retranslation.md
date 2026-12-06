# Polish (pl) retranslation: handover (2026-12-06)

Branch `claude/project-thread-8gw0dp` (continues the earlier pl work from `claude/project-thread-kz1igi`, fast-forwarded). No PR yet. Paused by the coordinator (max 4 languages at once).

## Done
- All 219 pl overlays are retranslated from the wave-3 English (Mexico, Guatemala, Panama translated in this session by 20 Sonnet workers; the other 8 countries came from the earlier session). Overlays are still `review.status: translated`.
- Independent fidelity pass (workers that did not translate, brief `latamvela-precheck-translation/briefs/fidelity.md`) finished for: Mexico, Guatemala, Panama (all guides), and Peru, Chile, Argentina g1-g5, Brazil g1-g5.
- `translation_numbers.py` applied for Mexico, Guatemala, Panama.

## Still to do
1. Fidelity pass (same brief, groups of about 4 guides, max 20 workers at a time) for: argentina `where-to-stay-argentina`; brazil `transport-brazil`, `where-to-stay-brazil`; all of colombia (26 guides incl. country.json), costa-rica (20), ecuador (19), bolivia (17). Give workers these recurring errors: "lodge" is not "loża"; "unless essential" = "chyba że są niezbędne"; "fishmongers" is not "rybacy"; "spiked drinks" = drinki z dosypanym środkiem; "return" = w obie strony; English-style numbers (run `translation_numbers.py COUNTRY OUT.json pl`, apply with `patch_strings.py list`, skip law numbers such as "Ustawa 21.070" and "$20.000").
2. Cross-guide term unification (low priority, not errors): airport "Międzynarodowy port lotniczy ..." (a few "lotnisko" left, Argentina), "Święta Dolina" (Peru health/best-time), "Pão de Açúcar" (Rio guide still "Głowa Cukru"), "fawela/favela" (Brazil), "Panama City" vs "miasto Panama", currency order (CODE 12 vs 12 CODE), capitalised Ty/Cię in some guides.
3. Mark reviewed then published: `python3 tools/translation_check.py --mark reviewed <country> pl ...` then `--mark published` (see skill latamvela-publish step on statuses). Frozen copies in `content/_frozen` are not to be deleted.
4. Build and validate: `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`. Open the PR as draft, mark ready after local checks pass, ask Yuki before merging.

## Known checker conflicts (Polish is correct; English and checkers must not change)
- "fewer than 3 keywords": the English has only 2 keywords (argentina and others). Mexico/Guatemala ones were fixed by adding Polish keywords.
- `panama-trip-cost` sources[26] and `first-trip-panama` sources[39]: "dates missing 2028-03-02" (checker infers the wrong year for "Tuesday 2 March"; 2 March 2027 is a Tuesday).
- "1,098.789" left English-style in entry-mexico/transport-mexico/first-trip-mexico (checker cannot parse localised 3-digit decimals); "EUR 1,756.062" in argentina; "88, 800" brazil-10-days sources[58]; "1,050 km"/"13-17 CLP 4,500" in puerto-varas-and-frutillar; bariloche sources[5],[37] and transport-argentina sources[29]; health-and-safety-peru title length.
These will fail validate.py; Yuki needs to decide how to handle them (fix the checker, or amend the English text).
