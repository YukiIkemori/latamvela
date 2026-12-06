# Spanish (es) retranslation: handover (2026-12-06)

Branch `claude/project-thread-5x50t1`. Paused by the coordinator (Yuki: at most 4 languages at once). No PR yet.

## Done (translated by Claude Sonnet 5.5 workers, status `translated`, not yet prechecked or reviewed)
Peru, Chile, Argentina, Brazil, Colombia (all stale es overlays replaced), Mexico: first 3 chunks (4 articles: mexico-7-days, festivals-and-events-mexico, mexico-10-days, solo-female-travel-mexico, where-to-stay-mexico, teotihuacan).

## Not started
Rest of Mexico, Costa Rica, Ecuador, Bolivia, Guatemala, Panama. Find them with
`python3 tools/translation_batch.py extract <country> es` (stale = missing or older sourceModifiedAt), then
`split <country> es N` (about 65k English chars per chunk) and run the brief
`.claude/skills/latamvela-translate/briefs/translator.md` per chunk. Max 20 concurrent subagents.

## Open after translation
- translation_check false positives to settle without changing the checker: "fewer than 3 keywords" (English has 2), thousands separators in "Route 5, 1,050 km", street numbers read as ARS amounts, "QR" read as QAR, roman numerals as extra numbers.
- brazil: two strings got an added "en" only to pass the identical-to-English check (food[0].whereToLook, sources[50].supports in brazil-7-days/health-and-safety): revisit.
- Then: translation_numbers.py, translation_qa.py, skill latamvela-precheck-translation (independent fidelity review), latamvela-review-translation, publish (overlays `published`), draft PR, build and validate, ready. Do not merge before Yuki confirms.
