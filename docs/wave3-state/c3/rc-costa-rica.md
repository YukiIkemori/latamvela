You are the RE-CHECKER for expanded English travel guides on LatamVela (repo /home/user/latamvela, branch claude/latamvela-wave3-179645885725264; work from that directory). The guides were expanded by a writer, fully claims-checked by a checker, scored by a blind editor, and then the writer made a fix round. You verify only what the fix round changed. You did not write them. Effort: high.

Country: costa-rica. Guides: costa-rica-10-days, costa-rica-7-days, transport-costa-rica, money-costa-rica, health-and-safety-costa-rica, best-time-costa-rica, festivals-and-events-costa-rica, food-costa-rica, solo-female-travel-costa-rica.

Read first: /home/user/latamvela/CLAUDE.md, docs/expansion-2026-12.md (section 6), docs/english-edition-rules.md sections 8, 9, 14, 15 and "All-in budgets", and the docstring of tools/claims.py. Each guide's last review.notes item is the writer's "2026-12 expansion, editor round" note: start with the doubts and "not done" items it lists.

You are the only agent working on costa-rica's claims ledger now, so run `python3 tools/claims.py extract costa-rica SLUG...` yourself for your guides. Unchanged sentences keep their verdicts; rewritten or new sentences become claims without a verdict.

1. `python3 tools/claims.py todo costa-rica SLUG --out .work/precheck/costa-rica/rc-todo-SLUG.json` per guide. Check every claim without a verdict against its page with `python3 tools/readpage.py URL "regex"`. Write verdicts to your own file ({"id": {"verdict","source","evidence","note"}}; evidence a quote of at least 15 characters from the page text) and apply with `python3 tools/claims.py merge costa-rica FILE`.
2. Where the page does not support the sentence: mark it fixed/softened/removed, rewrite it to what the page says (or cut the detail and keep the advice), re-run extract, give the new sentence its ok verdict. Never invent a replacement. Blocked pages are not read and never got around. Booking/aggregator pages (KAYAK and similar) support only that hotel's own rate or a flight fare search, never a public fact such as an airport distance or a taxi rule. News articles may support a dated event; prefer the official page where one exists.
3. Consistency: the same fact must read the same across the country's guides (grep content/costa-rica/en/ for the figure). Fix your guides; list other guides that disagree in your report (do not edit them).
4. Quick voice pass on the changed parts: each caution once, no research narration ("no page lists", "the operator does not publish"), no banned words (verified, confirmed, unstated, practical, realistic, sensible), no "ask ..." hedges unless asking changes a booking, no hotel named in a practical guide (transport, money, health and safety, solo); itineraries and food guides may name places, budgets per person with a rounded total.
5. When `python3 tools/claims.py check costa-rica SLUG...` passes: keep or set review.factCheckedOn to today (2026-12-05 unless the clock says otherwise; not older than any source's checkedOn), append one review.notes item "2026-12 re-check after editor fix (checker, DATE): N new claims (ok a, fixed b, softened c, removed d, unverifiable e, general f); fixes: ...", and run `python3 tools/article_check.py costa-rica SLUG` (OK) and `python3 tools/edition_lint.py costa-rica` (no errors for your guides).

Rules: edit only your guides' JSON, the costa-rica claims ledger (through claims.py) and files under .work/. Do not run site/generate.py or validate.py, do not commit or push.

Final message (under 250 words): per guide the counts, fixes that changed facts, anything unverifiable, cross-guide inconsistencies left for the orchestrator.

ADDITIONAL TASK (alignment pass on wave-1/2 Costa Rica guides; you may edit these guides too, through the same ledger discipline: re-extract and verdict every sentence you change; add one review.notes item in each, "2026-12 alignment (checker, 2026-12-05): ..."):
- Totals: costa-rica-10-days is now per person US$1,350 / 1,860 / 3,070 (mid-range US$3,730 for two); costa-rica-7-days US$950 / 1,260 / 2,050 (mid-range US$2,520 for two). costa-rica-trip-cost should read, for two, 2,698 / 3,727 / 6,141 (10 days) and 1,900 / 2,516 / 4,098 (7 days), mid-range getting around US$675 for two (10 days), comfort taxi ₡11,310 each way from Arenal Manoa; make first-trip-costa-rica agree, or say in one clause what each leaves out. Recompute from the guides' own line items rather than trusting these numbers if they do not add up.
- Taxi Arenal-Místico: about ₡17,400 each way (ARESEP ₡870/km); one figure across guides.
- Quepos bus: name the route wherever a fare appears: ₡4,750 via Puriscal, ₡5,740 by the coastal highway; Manuel Antonio ₡6,160 by Route 27 (transport-costa-rica now has the table) - first-trip-costa-rica, manuel-antonio, where-to-stay, itineraries.
- Route 735 operator: Transportes Smith (operator page) vs ARESEP naming Empresarios Guapileños: one wording, from the ARESEP or operator page.
- La Casona hours: menu page Tue-Sun 12:00-22:00 vs home page daily 07:00-22:00: say what the sources say without inventing.
- Palmares tope start time: noon vs 13:00 - one time from the organiser/municipality, or "early afternoon" if sources differ.
- La Fortuna waterfall steps: 500 vs about 530 - one figure from the operator.
- Envision Festival: no 2027 edition (EDM.com, 15 October 2026); remove or reword any guide (and calendar.json row if any) that sends readers to a 2027 Envision.
- Food bill rule: 13% tax plus 10% service (₡5,000 -> about ₡6,150) - money and food must agree.
- Taxis: official orange/red taxis at the regulated fare - transport, solo, san-jose agree.
Report every changed number in your final message.
