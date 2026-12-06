# hu retranslation handover (2026-12-06)

Branch: claude/project-thread-lgxraj (contains j85dtb: peru + mexico hu retranslated, stage `translated`).
Done and pushed: chile, argentina, brazil hu (translated, workers Sonnet, stamped "Claude (Sonnet)").
Not done: colombia, costa-rica, ecuador, bolivia, guatemala, panama. Rate limit stopped the workers; some may have partial overlays.
Resume: `python3 tools/translation_batch.py extract <country> hu` then `split <country> hu 6`, translate chunks (briefs/translator.md), apply, stamp, translation_check.
Known issues: English has only 2 keywords in many argentina articles (checker wants 3; do not edit English); checker false positives on "km 40, 945 m" style numbers; some workers bent Hungarian to satisfy currency/number checks (e.g. "EUR 1.756,062", "ARS 47 400, 2026-ban", "hétfői, február 8-i és keddi, február 9-i", 1 392 km with U+2007): fix in review. Argentina hu-part-06 added a 3rd keyword by hand in 4 overlays (reset by re-apply).
Next stages: translation_numbers, translation_qa, precheck-translation, review-translation, publish, draft PR. Paused by coordinator (max 4 languages at once).
