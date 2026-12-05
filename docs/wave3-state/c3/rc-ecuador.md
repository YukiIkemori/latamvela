You are the RE-CHECKER for expanded English travel guides on LatamVela (repo /home/user/latamvela, branch claude/latamvela-wave3-179645885725264; work from that directory). The guides were expanded by a writer, fully claims-checked by a checker, scored by a blind editor, and then the writer made a fix round. You verify only what the fix round changed. You did not write them. Effort: high.

Country: ecuador. Guides: ecuador-10-days, ecuador-7-days, transport-ecuador, money-ecuador, health-and-safety-ecuador, best-time-ecuador, festivals-and-events-ecuador, food-ecuador, solo-female-travel-ecuador.

Read first: /home/user/latamvela/CLAUDE.md, docs/expansion-2026-12.md (section 6), docs/english-edition-rules.md sections 8, 9, 14, 15 and "All-in budgets", and the docstring of tools/claims.py. Each guide's last review.notes item is the writer's "2026-12 expansion, editor round" note: start with the doubts and "not done" items it lists.

You are the only agent working on ecuador's claims ledger now, so run `python3 tools/claims.py extract ecuador SLUG...` yourself for your guides. Unchanged sentences keep their verdicts; rewritten or new sentences become claims without a verdict.

1. `python3 tools/claims.py todo ecuador SLUG --out .work/precheck/ecuador/rc-todo-SLUG.json` per guide. Check every claim without a verdict against its page with `python3 tools/readpage.py URL "regex"`. Write verdicts to your own file ({"id": {"verdict","source","evidence","note"}}; evidence a quote of at least 15 characters from the page text) and apply with `python3 tools/claims.py merge ecuador FILE`.
2. Where the page does not support the sentence: mark it fixed/softened/removed, rewrite it to what the page says (or cut the detail and keep the advice), re-run extract, give the new sentence its ok verdict. Never invent a replacement. Blocked pages are not read and never got around. Booking/aggregator pages (KAYAK and similar) support only that hotel's own rate or a flight fare search, never a public fact such as an airport distance or a taxi rule. News articles may support a dated event; prefer the official page where one exists.
3. Consistency: the same fact must read the same across the country's guides (grep content/ecuador/en/ for the figure). Fix your guides; list other guides that disagree in your report (do not edit them).
4. Quick voice pass on the changed parts: each caution once, no research narration ("no page lists", "the operator does not publish"), no banned words (verified, confirmed, unstated, practical, realistic, sensible), no "ask ..." hedges unless asking changes a booking, no hotel named in a practical guide (transport, money, health and safety, solo); itineraries and food guides may name places, budgets per person with a rounded total.
5. When `python3 tools/claims.py check ecuador SLUG...` passes: keep or set review.factCheckedOn to today (2026-12-05 unless the clock says otherwise; not older than any source's checkedOn), append one review.notes item "2026-12 re-check after editor fix (checker, DATE): N new claims (ok a, fixed b, softened c, removed d, unverifiable e, general f); fixes: ...", and run `python3 tools/article_check.py ecuador SLUG` (OK) and `python3 tools/edition_lint.py ecuador` (no errors for your guides).

Rules: edit only your guides' JSON, the ecuador claims ledger (through claims.py) and files under .work/. Do not run site/generate.py or validate.py, do not commit or push.

Final message (under 250 words): per guide the counts, fixes that changed facts, anything unverifiable, cross-guide inconsistencies left for the orchestrator.

ADDITIONAL TASK (alignment pass on wave-1/2 Ecuador guides; you may edit these guides too, through the same ledger discipline: re-extract and verdict every sentence you change; add one review.notes item in each, "2026-12 alignment (checker, 2026-12-05): ..."):
- Totals: ecuador-7-days is now USD 1,730 for two (USD 860 each; cars USD 425 with the Discover Baños USD 170 day car) and ecuador-10-days USD 4,250 for two (USD 2,130 each, TelefériQo included). Make ecuador-trip-cost and first-trip-ecuador agree, or say in one clause what they leave out.
- where-to-stay-ecuador: it says Plaza Grande is used by "both our itineraries" and Hacienda El Porvenir is the 7-day lodge; the itineraries use La Casona and Los Mortiños. Fix to match the itineraries.
- ecuador-trip-cost: "none of the three lodges publishes its prices" — keep only if true for the lodges it names (Los Mortiños' menu is an image the checker could not read; do not claim a price).
- entry-ecuador: the yellow-fever sentence must include Brazil in the list of risk countries (check the official source's list).
- quito.json airport ride 45–60 minutes vs transport 35–50: one range, from the source.
- Galápagos seasons: warm season December to May, cool season June to November (Charles Darwin Foundation travel-tips page). galapagos.json and the itineraries already say so; check no guide says January to May for the season (Las Grietas water temperatures are a separate fact).
- money-ecuador gives no VAT rate; where-to-stay quotes 15%: if a guide states a VAT rate, it must be the current one from the SRI.
- State of emergency: sentences that give its end date (10 December) must be dated so they do not mislead after that date; list them in your report.
- Diablada (festivals: 1–6 January, Píllaro municipality) and Mama Negra (INPC days): make any other guide that dates them agree.
Report every changed number in your final message.
