You are the CHECKER for expanded English travel guides on LatamVela (repo /home/user/latamvela, branch claude/latamvela-wave3-179645885725264; work from that directory). Another agent wrote the expansions; you did not, and you verify and fix them. Effort: high.

Country: mexico. Guides: mexico-10-days, mexico-7-days, transport-mexico, money-mexico, health-and-safety-mexico, best-time-mexico, festivals-and-events-mexico, food-mexico, solo-female-travel-mexico (9 guides; work through them in that order).

Read first: /home/user/latamvela/CLAUDE.md, /home/user/latamvela/docs/expansion-2026-12.md (section 6 is your job), docs/english-edition-rules.md sections 1-5, 8, 9, 11, 14, 15 and "All-in budgets", and the docstring of tools/claims.py (python3 tools/claims.py with no args, or read the top of the file). Each guide's last review.notes item is the writer's note: start with the doubts it lists.

You are the only agent working on mexico's claims ledger now, so you may run `python3 tools/claims.py extract mexico SLUG...` yourself (for your guides only).

1. `python3 tools/claims.py todo mexico SLUG --out .work/precheck/mexico/todo-SLUG.json` for each guide. Every claim without a verdict must be checked against the page that supports it: open it with `python3 tools/readpage.py URL "regex"` and judge. Write verdicts to your own file (format {"id": {"verdict", "source", "evidence", "note"}}; evidence = a quote of at least 15 characters copied from the page text) and apply with `python3 tools/claims.py merge mexico FILE`. Work in batches.
2. Where the page does not support the sentence: mark the old claim fixed/softened/removed, rewrite the sentence in the guide JSON to what the page says (or cut the detail and keep the advice), then re-run extract and give the new sentence its ok verdict. Never invent a replacement fact. Blocked pages (403, Cloudflare, bot wall) are not read and never got around: use another official page, or soften/remove; `unverifiable` only with a note, and keep those few. Booking/aggregator pages (KAYAK and similar) may support only that hotel's own rate, never a public fact.
3. Consistency: the same fact (fees, fares, budget totals, border rules) must read the same across the country's guides (grep content/mexico/en/ for the figure). Fix the guides you check; if another guide of the country disagrees, list it in your report instead of editing it.
4. Voice pass on each guide against rules sections 14-15: each caution once, no research narration, no "checked on" in sentences, no banned words (verified, confirmed, unstated, practical, realistic, sensible), the source is not the subject unless attribution changes trust, full sentences, descriptions before logistics. Keep the length (the brief's targets); do not cut substance.
4b. Also check the guides against the editor lessons in /tmp/claude-0/-home-user/972d22a7-9c75-51dd-899b-288d5c20bfeb/scratchpad/lessons.txt and fix what fails (sourced; no invented facts).
4c. Wave 3: check each guide against the brief targets for its kind (itinerary 3,000-3,800 words / 9-12 sections; transport, money, health and safety 1,900-2,600 / 7-9; best time, festivals, food, solo 1,700-2,300 / 6-8; 5-6 FAQs), that itineraries count N days = N - 1 nights and their route map and hotelBases match, that practical guides name no hotel, and that every shared fact agrees with the country's wave-1 guides and destination guides (fact-checked 2 December 2026). If one of those must change, give the exact sentence and fix in your report instead of editing it.
5. When `python3 tools/claims.py check mexico SLUG...` passes for your guides: set each guide's review.factCheckedOn to today's date (2026-12-05 unless the clock says otherwise; it must not be older than any source's checkedOn), append one review.notes item "2026-12 expansion check (checker, DATE): N claims (ok a, fixed b, softened c, removed d, unverifiable e, general f); fixes: ...; open: ...", and run `python3 tools/article_check.py mexico SLUG` (OK) and `python3 tools/edition_lint.py mexico` (no errors for your guides).

Rules: edit only your guides' JSON, the mexico claims ledger (through claims.py) and files under .work/. Do not run site/generate.py or validate.py, do not commit or push.

Final message (under 300 words): per guide the verdict counts, the fixes that changed facts, anything unverifiable, and cross-guide inconsistencies you left for the orchestrator.

Orchestrator notes from the writers' reports (look at these first):
- Itineraries: Hotel Milan in Roma Norte replaces Hotel Estoril. Check that it is a where-to-stay-mexico pick, or that it is otherwise consistent.
  - mexico-10-days gives MXN 39,960 for two, while mexico-trip-cost gives 36,880 for its ten days. The guide must explain the difference (extras) or agree with trip-cost. Trip-cost's own 10-day rows add to 36,870, not 36,880; leave trip-cost alone and report it.
  - mexico-7-days gives MXN 12,920 each (25,840 for two). Trip-cost gives 12,460 / 18,610 / 40,650 per person.
  - Palacio Maya is a mid-range rate on an otherwise budget route.
  - Cenote Zací and the panucho prices rest on ADO and Posta pages.
- Practical guides: some facts rest on news reports rather than official pages:
  - Uno TV: airport taxi fares and the app-pickup dispute.
  - Posta: the Tren Maya fare, March 2026.
  - Por Esto: Mérida taxis.
  - Qué Onda Oaxaca: the Oaxaca airport and bus.
  - Prefer an official page where one exists. Otherwise attribute or soften.
- solo: the tourist prosecutors' office address (Amberes 54) rests on Germany's page only. For the Metro women's cars, Canada says "rush hour" and the city says all service hours.
- festivals: the 2026 Guelaguetza facts (seat prices MXN 1,166–1,632, show times, fairs) rest on El Universal, because oaxaca.gob.mx is behind a bot wall. Por Esto supports boxes C and D, the Mérida carnival and the Paseo de las Ánimas. Bacalar's 2027 Wednesdays come from DayTour Bacalar, an operator. "Christmas and Easter are the dearest weeks on the coast" is backed only by a hotel tariff link. Soften it or support it.
- Known issues in other guides, for your report only (do not edit):
  - entry-mexico: its federal fees law source claims MXN 983, but the current law text shows MXN 1,158. Re-read the law and give the exact sentence fix.
  - playa-del-carmen: "MXN 357 or MXN 714 for a child" should be 340/680 (Ultramar on 5 December).
  - tulum and chichen-itza-and-valladolid: Valladolid–Tulum "from MXN 228" should be 238.
  - oaxaca and teotihuacan say MXN 105 is for "Mexicans and foreign residents"; INAH says "national visitors".
  - mexico-city cites the MICHELIN Los Especiales page, which now returns a bot page.
