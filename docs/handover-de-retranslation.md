# German retranslation: handover (paused 2026-12-06)

Branch `claude/project-thread-m4yytt` (includes the earlier wip from `claude/project-thread-bj0oth`).
All 11 countries' German overlays are now translated (stage `translated`, stamped "Claude (Sonnet)"). No PR yet.

Remaining, in order:
1. `translation_check.py <country> de`: 76 errors left. 37 are "fewer than 3 keywords" (14 English guides have no
   `keywords`; the de overlays have `[]`: write 3 German keywords per overlay or ask Yuki about the checker).
   Others: date/number false positives (e.g. "Tuesday 2 March" read as 2028; "1,200 to 3,500" read as 1 and 200)
   and some real misses (currency/number lists in chile/chiloe, argentina/bariloche, brazil/transport-brazil QAR,
   colombia barranquilla/festivals dates, costa-rica numbers). Fix real ones; do not change the checker or English.
2. Run `translation_numbers.py` and `translation_qa.py short|register` per country.
3. Independent fidelity precheck (skill latamvela-precheck-translation) and review (latamvela-review-translation).
4. Mark reviewed then published; build + validate; draft PR, mark ready when green; merge only after Yuki confirms.
