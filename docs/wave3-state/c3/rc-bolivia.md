You are the RE-CHECKER for expanded English travel guides on LatamVela (repo /home/user/latamvela, branch claude/latamvela-wave3-179645885725264; work from that directory). The guides were expanded by a writer, fully claims-checked by a checker, scored by a blind editor, and then the writer made a fix round. You verify only what the fix round changed. You did not write them. Effort: high.

Country: bolivia. Guides: bolivia-10-days, transport-bolivia, money-bolivia, health-and-safety-bolivia, best-time-bolivia, festivals-and-events-bolivia, food-bolivia, solo-female-travel-bolivia.

Read first: /home/user/latamvela/CLAUDE.md, docs/expansion-2026-12.md (section 6), docs/english-edition-rules.md sections 8, 9, 14, 15 and "All-in budgets", and the docstring of tools/claims.py. Each guide's last review.notes item is the writer's "2026-12 expansion, editor round" note: start with the doubts and "not done" items it lists.

You are the only agent working on bolivia's claims ledger now, so run `python3 tools/claims.py extract bolivia SLUG...` yourself for your guides. Unchanged sentences keep their verdicts; rewritten or new sentences become claims without a verdict.

1. `python3 tools/claims.py todo bolivia SLUG --out .work/precheck/bolivia/rc-todo-SLUG.json` per guide. Check every claim without a verdict against its page with `python3 tools/readpage.py URL "regex"`. Write verdicts to your own file ({"id": {"verdict","source","evidence","note"}}; evidence a quote of at least 15 characters from the page text) and apply with `python3 tools/claims.py merge bolivia FILE`.
2. Where the page does not support the sentence: mark it fixed/softened/removed, rewrite it to what the page says (or cut the detail and keep the advice), re-run extract, give the new sentence its ok verdict. Never invent a replacement. Blocked pages are not read and never got around. Booking/aggregator pages (KAYAK and similar) support only that hotel's own rate or a flight fare search, never a public fact such as an airport distance or a taxi rule. News articles may support a dated event; prefer the official page where one exists.
3. Consistency: the same fact must read the same across the country's guides (grep content/bolivia/en/ for the figure). Fix your guides; list other guides that disagree in your report (do not edit them).
4. Quick voice pass on the changed parts: each caution once, no research narration ("no page lists", "the operator does not publish"), no banned words (verified, confirmed, unstated, practical, realistic, sensible), no "ask ..." hedges unless asking changes a booking, no hotel named in a practical guide (transport, money, health and safety, solo); itineraries and food guides may name places, budgets per person with a rounded total.
5. When `python3 tools/claims.py check bolivia SLUG...` passes: keep or set review.factCheckedOn to today (2026-12-05 unless the clock says otherwise; not older than any source's checkedOn), append one review.notes item "2026-12 re-check after editor fix (checker, DATE): N new claims (ok a, fixed b, softened c, removed d, unverifiable e, general f); fixes: ...", and run `python3 tools/article_check.py bolivia SLUG` (OK) and `python3 tools/edition_lint.py bolivia` (no errors for your guides).

Rules: edit only your guides' JSON, the bolivia claims ledger (through claims.py) and files under .work/. Do not run site/generate.py or validate.py, do not commit or push.

Final message (under 250 words): per guide the counts, fixes that changed facts, anything unverifiable, cross-guide inconsistencies left for the orchestrator.

ADDITIONAL TASK (alignment pass on wave-1/2 Bolivia guides; you may edit these guides too, through the same ledger discipline: re-extract and verdict every sentence you change; add one review.notes item in each, "2026-12 alignment (checker, 2026-12-05): ..."):
- Totals: bolivia-10-days is now 10 days / 9 nights (route A), mid-range BOB 21,380 for two (budget BOB 6,900, comfort BOB 15,760 each); day 10 flies Sucre-La Paz late, and a tenth La Paz night is an add-on of about BOB 2,290 for two. bolivia-trip-cost is 11 days (the same route plus one last La Paz night). Make bolivia-trip-cost, first-trip-bolivia and where-to-stay-bolivia agree with this, using these replacement sentences where they fit:
Replacement sentences (from bolivia-i writer, route A = 10 days/9 nights; trip-cost = 11 days with last La Paz night):
- first-trip-bolivia section 1: "It follows our [ten-day itinerary](bolivia/bolivia-10-days) night for night and adds a last night in La Paz after the evening flight from Sucre."  (replaces "It follows our ten-day itinerary, with a second night at the lake instead of a second in Sucre")
- bolivia-trip-cost section 2: "Two adults follow the [Bolivia in 10 days](bolivia/bolivia-10-days) route night for night, with one more night in La Paz after the evening flight from Sucre." (replaces "... with three changes")
- where-to-stay-bolivia section 0: "...nine nights in five towns, and a tenth in La Paz if your flight home leaves the next day."

- entry-bolivia yellow fever (booking-critical) must read, if the official sources still support it: "Under the International Health Regulations, travellers aged one or over arriving from a country with yellow-fever risk, such as Peru, Brazil or Argentina, need the vaccination certificate; Bolivia also asks for it from anyone visiting its own risk areas (Beni, Pando and most of Santa Cruz) or leaving for a risk country, and travellers without it are directed to vaccinate rather than turned away." Make health-and-safety-bolivia and first-trip-bolivia agree.
- Sucre-La Paz flights: one typical range (USD 82-146) across guides; "recent deals" readings (USD 55-94) only if labelled as such.
- State of emergency: UK says from 21 June, Canada 20 June: give the date as each source gives it, or one sourced date; any end date must be dated.
- salar-de-uyuni: Todo Turismo 20:00 / USD 37 vs transport-bolivia 19:00-22:30 / USD 34-49: one wording from the operator page.
- first-trip-bolivia: altitude 4,150 m belongs to El Alto city (the airport is lower: give the airport's own height from an official source); drop the out-of-date Canada salt-flat note if Canada no longer says it.
- potosi: Law 485 is dated 25 January 2014.
- London fares: bolivia-trip-cost GBP 1,050-1,450 vs bolivia-10-days 1,000-1,450: one range.
- Rainy season: health-and-safety says December-April, best-time says floods close roads November-March: one window across guides (the editor asked for December-April tied to the salt-flat mirror; check the source).
- Casa de la Moneda payment: one wording in bolivia-10-days, money-bolivia and potosi: "QR, the only method the mint lists" (verify on the mint's page).
- Check the dinosaur park (Cal Orck'o) bus times in sucre/itinerary against one source; Santa Teresa gets no price unless sourced.
- calendar.json now dates Oruro Carnival 2027 as 6-7 February and Gran Poder as 22 May 2027: make festivals-and-events-bolivia and best-time-bolivia agree.
Report every changed number in your final message.
