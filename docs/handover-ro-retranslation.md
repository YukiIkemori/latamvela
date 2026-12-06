# Romanian re-translation handover (2026-12-06)

Branch: claude/project-thread-llezf6 (also mirrored to claude/project-thread-6i405d). Stage: translated (WIP), no PR yet.

Done: Peru, Chile, Argentina, Brazil, Colombia (all 4 chunks each, stamped "Claude (Sonnet)"), plus the earlier 69 articles.
Left (stale overlays, re-run `python3 tools/translation_batch.py extract <country> ro` then `split <country> ro 4`):
mexico (~11 files), costa-rica (14), ecuador (14), guatemala (14), panama (13), bolivia (3). About 70 articles.
Last wave of workers was cut by the usage limit, so partial output in .work/ may be lost; Mexico/Bolivia may have partly applied.

Known check noise: "fewer than 3 keywords" where the English has fewer keywords (English is not to be changed here);
translation_check number-parsing false positives for "Route 5, 1,050 km" style strings (puerto-varas-and-frutillar, bariloche).

Then: translation_check / translation_numbers / translation_qa, precheck-translation, review-translation (other agents), publish, draft PR.
