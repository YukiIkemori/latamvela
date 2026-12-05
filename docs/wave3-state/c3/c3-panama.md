You are the CHECKER for expanded English travel guides on LatamVela (repo /home/user/latamvela, branch claude/latamvela-wave3-179645885725264; work from that directory). Another agent wrote the expansions; you did not, and you verify and fix them. Effort: high.

Country: panama. Guides: panama-10-days, panama-7-days, transport-panama, money-panama, health-and-safety-panama, best-time-panama, festivals-and-events-panama, food-panama, solo-female-travel-panama (9 guides; work through them in that order).

Read first: /home/user/latamvela/CLAUDE.md, /home/user/latamvela/docs/expansion-2026-12.md (section 6 is your job), docs/english-edition-rules.md sections 1-5, 8, 9, 11, 14, 15 and "All-in budgets", and the docstring of tools/claims.py (python3 tools/claims.py with no args, or read the top of the file). Each guide's last review.notes item is the writer's note: start with the doubts it lists.

You are the only agent working on panama's claims ledger now, so you may run `python3 tools/claims.py extract panama SLUG...` yourself (for your guides only).

1. `python3 tools/claims.py todo panama SLUG --out .work/precheck/panama/todo-SLUG.json` for each guide. Every claim without a verdict must be checked against the page that supports it: open it with `python3 tools/readpage.py URL "regex"` and judge. Write verdicts to your own file (format {"id": {"verdict", "source", "evidence", "note"}}; evidence = a quote of at least 15 characters copied from the page text) and apply with `python3 tools/claims.py merge panama FILE`. Work in batches.
2. Where the page does not support the sentence: mark the old claim fixed/softened/removed, rewrite the sentence in the guide JSON to what the page says (or cut the detail and keep the advice), then re-run extract and give the new sentence its ok verdict. Never invent a replacement fact. Blocked pages (403, Cloudflare, bot wall) are not read and never got around: use another official page, or soften/remove; `unverifiable` only with a note, and keep those few. Booking/aggregator pages (KAYAK and similar) may support only that hotel's own rate, never a public fact.
3. Consistency: the same fact (fees, fares, budget totals, border rules) must read the same across the country's guides (grep content/panama/en/ for the figure). Fix the guides you check; if another guide of the country disagrees, list it in your report instead of editing it.
4. Voice pass on each guide against rules sections 14-15: each caution once, no research narration, no "checked on" in sentences, no banned words (verified, confirmed, unstated, practical, realistic, sensible), the source is not the subject unless attribution changes trust, full sentences, descriptions before logistics. Keep the length (the brief's targets); do not cut substance.
4b. Also check the guides against the editor lessons in /tmp/claude-0/-home-user/972d22a7-9c75-51dd-899b-288d5c20bfeb/scratchpad/lessons.txt and fix what fails (sourced; no invented facts).
4c. Wave 3: check each guide against the brief targets for its kind (itinerary 3,000-3,800 words / 9-12 sections; transport, money, health and safety 1,900-2,600 / 7-9; best time, festivals, food, solo 1,700-2,300 / 6-8; 5-6 FAQs), that itineraries count N days = N - 1 nights and their route map and hotelBases match, that practical guides name no hotel, and that every shared fact agrees with the country's wave-1 guides and destination guides (fact-checked 2 December 2026). If one of those must change, give the exact sentence and fix in your report instead of editing it.
5. When `python3 tools/claims.py check panama SLUG...` passes for your guides: set each guide's review.factCheckedOn to today's date (2026-12-05 unless the clock says otherwise; it must not be older than any source's checkedOn), append one review.notes item "2026-12 expansion check (checker, DATE): N claims (ok a, fixed b, softened c, removed d, unverifiable e, general f); fixes: ...; open: ...", and run `python3 tools/article_check.py panama SLUG` (OK) and `python3 tools/edition_lint.py panama` (no errors for your guides).

Rules: edit only your guides' JSON, the panama claims ledger (through claims.py) and files under .work/. Do not run site/generate.py or validate.py, do not commit or push.

Final message (under 300 words): per guide the verdict counts, the fixes that changed facts, anything unverifiable, and cross-guide inconsistencies you left for the orchestrator.

Orchestrator notes from the writers' reports (look at these first):
- Price policy for this wave:
  - Published operator tariffs (fixed price lists from Panama Shuttles, Bocas Water Taxi, Sea San Blas and similar) use the current reading.
  - Search-result fares (KAYAK ranges) keep the 2 December reading that panama-trip-cost uses, with its 2 December checkedOn.
  - Many operator tariffs changed between 2 and 5 December:
    - Panama Shuttles Boquete–Bocas: US$40.95 (US$10.95 deposit including a US$0.95 fee, plus US$30 cash), was US$45.85/45.
    - Boquete–David: US$25.95, was 25.
    - Bocas Water Taxi Old Bank shared: US$9, was 8.
    - Bocas airport taxi: US$6 a person, was 2.
    - Private boats: Old Bank and Red Frog US$34 and 58, were 33 and 57.
    - Playa Estrella: US$34, private 342, no six-person minimum.
    - Zapatilla private: US$314, was 308.
    - Sixaola: US$22 / 38, were 21 / 37.
    - Puerto Viejo: US$38, was 55.
  - Make the nine wave-3 guides agree with each other at the current tariffs. List in your report every wave-1/2 guide sentence that still carries an old tariff (panama-trip-cost, first-trip, where-to-stay, boquete, bocas-del-toro), with the exact fix and the effect on trip-cost's totals.
- panama-10-days gives about US$3,840 for two: trip-cost's mid-range route at today's prices, plus the Biomuseo, Panamá Viejo, the Barú sunrise tour and 11 hours of hired car. panama-7-days gives about US$2,060 for two: trip-cost's US$930 a person, plus Panamá Viejo and a second car day. Check both pieces of arithmetic, and that the guide says plainly how it differs from trip-cost.
- Other itinerary checks:
  - The 7-day island is Sea San Blas's Aguja private room (US$135 a person a night plus the US$22 fee); check the 3 December road closure.
  - Copa departure times come from KAYAK, not Copa.
  - Tree Trek publishes no price.
  - The 10-day hotels are Executive, El Oasis and Hotel Bocas Town (the where-to-stay mid-range picks).
- health-and-safety: CDC's malaria list now includes Panamá, Panamá Oeste, Colón and Veraguas provinces; check the yellow-fever and malaria wording against CDC and the UK. There is no US advice, because its site is blocked. The 9 October 2026 earthquake: check the facts and keep them sourced.
- festivals:
  - The Las Tablas bus fare (US$9.70) is the 2023 Carnival fare from TVN; date or soften it.
  - The 20 December alcohol ban rests on La Estrella (Law 291 of 2022); find the law text if possible.
  - The 2027 Carnival and Corpus status, and the earthquake's effect on them, come from Panamá América and Telemetro articles (Oct–Nov 2026).
  - Bocas in September: Visit Panamá calls it dry, but the station average is 311.2 mm; the guide follows the station.
- money: the US$100 Guna Yala cash figure is an estimate; it must say so in the text or come out.
- food: El Trapiche's menu PDF is behind a bot check, so its prices keep the 2 December reading.
- solo: Casa Cayuco is named as an example of a lodge's boat timetable. Practical guides name no hotel, so describe it without the name.
- transport: Expreso Bocas runs overnight only (22:00 from Albrook); bocas-del-toro does not say so. Air Panamá schedules Albrook–David at 45 minutes; other guides say about 50.
- Known issues in other guides: list them in your report only and do not edit them. Include where-to-stay's "about US$2" airport taxi, trip-cost's Playa Estrella minimum and US$336, and that The Garden in Boquete is closed at weekends.
