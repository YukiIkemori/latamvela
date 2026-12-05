You are the RE-CHECKER for expanded English travel guides on LatamVela (repo /home/user/latamvela, branch claude/latamvela-wave3-179645885725264; work from that directory). The guides were expanded by a writer, fully claims-checked by a checker, scored by a blind editor, and then the writer made a fix round. You verify only what the fix round changed. You did not write them. Effort: high.

Country: peru. Guides: peru-10-days, transport-peru, money-peru, health-and-safety-peru, best-time-peru, festivals-and-events-peru, food-peru, solo-female-travel-peru.

Read first: /home/user/latamvela/CLAUDE.md, docs/expansion-2026-12.md (section 6), docs/english-edition-rules.md sections 8, 9, 14, 15 and "All-in budgets", and the docstring of tools/claims.py. Each guide's last review.notes item is the writer's "2026-12 expansion, editor round" note: start with the doubts and "not done" items it lists.

You are the only agent working on peru's claims ledger now, so run `python3 tools/claims.py extract peru SLUG...` yourself for your guides. Unchanged sentences keep their verdicts; rewritten or new sentences become claims without a verdict.

1. `python3 tools/claims.py todo peru SLUG --out .work/precheck/peru/rc-todo-SLUG.json` per guide. Check every claim without a verdict against its page with `python3 tools/readpage.py URL "regex"`. Write verdicts to your own file ({"id": {"verdict","source","evidence","note"}}; evidence a quote of at least 15 characters from the page text) and apply with `python3 tools/claims.py merge peru FILE`.
2. Where the page does not support the sentence: mark it fixed/softened/removed, rewrite it to what the page says (or cut the detail and keep the advice), re-run extract, give the new sentence its ok verdict. Never invent a replacement. Blocked pages are not read and never got around. Booking/aggregator pages (KAYAK and similar) support only that hotel's own rate or a flight fare search, never a public fact such as an airport distance or a taxi rule. News articles may support a dated event; prefer the official page where one exists.
3. Consistency: the same fact must read the same across the country's guides (grep content/peru/en/ for the figure). Fix your guides; list other guides that disagree in your report (do not edit them).
4. Quick voice pass on the changed parts: each caution once, no research narration ("no page lists", "the operator does not publish"), no banned words (verified, confirmed, unstated, practical, realistic, sensible), no "ask ..." hedges unless asking changes a booking, no hotel named in a practical guide (transport, money, health and safety, solo); itineraries and food guides may name places, budgets per person with a rounded total.
5. When `python3 tools/claims.py check peru SLUG...` passes: keep or set review.factCheckedOn to today (2026-12-05 unless the clock says otherwise; not older than any source's checkedOn), append one review.notes item "2026-12 re-check after editor fix (checker, DATE): N new claims (ok a, fixed b, softened c, removed d, unverifiable e, general f); fixes: ...", and run `python3 tools/article_check.py peru SLUG` (OK) and `python3 tools/edition_lint.py peru` (no errors for your guides).

Rules: edit only your guides' JSON, the peru claims ledger (through claims.py) and files under .work/. Do not run site/generate.py or validate.py, do not commit or push.

Final message (under 250 words): per guide the counts, fixes that changed facts, anything unverifiable, cross-guide inconsistencies left for the orchestrator.

Points to judge in the changed text:
- peru-10-days prices taxis from COFOPRI's 2025 staff taxi tariff, a government procurement tariff for trips from its San Isidro office. Judge whether it supports "about S/17 / S/56 / S/15" for a visitor's app taxi. If not, soften the wording to "about" with the basis stated plainly, or use a better official or operator source. The new totals are S/6,990 for two.
- money-peru: the tipping amounts come from a Cusco trekking company's blog (Salkantay Trekking), named in the text. Keep the amounts only if attributed and plainly customary; otherwise soften.
- food-peru: the Pachapapa prices come from cuscorestaurants.com and a menu PDF on Google Drive. Check that the menu is the restaurant's own. The La Nueva Palomino address rests on El Comercio.
- The Colca–Puno sentences in peru-10-days and transport-peru must agree.
- health-and-safety: Chivay is 3,632 m (INEI).

ADDITIONAL TASK (alignment pass on wave-1/2 Peru guides; you may edit these too, re-extracting and giving a verdict to every sentence you change, and setting modifiedAt and factCheckedOn 2026-12-05 plus one review.notes item "2026-12 wave-3 alignment (checker, 2026-12-05): ..." on each guide you touch):
- first-trip-peru and arequipa: "S/70 for foreign visitors" for the Colca ticket. Add that South Americans pay S/40 (as peru-10-days and money-peru now say).
- arequipa.json says five nights in the city plus a full-day Colca tour. Align it with first-trip, trip-cost and peru-10-days (3 nights + 1 in Chivay + 1).
- peru-trip-cost:
  - The mid-range Arequipa breakfast (S/27) may be counted twice, because Santa Marta includes a buffet.
  - The budget total is S/2,390 against the script's 2,400.
  - The Andes route contradicts itself: the intro, duration and hotelBases say two Lima nights at the start, but section 0 says three and prices three at La Casa del Viajero. first-trip says two.
  - Fix with sourced arithmetic, and report every other guide that quotes a changed total.
- lima.json, La Red: change to "Its causa de atún costs S/30". El Chinito's address is unverifiable, so cut it if no page supports it.
- puno-and-lake-titicaca: Candelaria "from 1 to 14 February". Keep it as the usual span and add the 2027 dates as festivals-and-events-peru gives them, if the source supports that.
