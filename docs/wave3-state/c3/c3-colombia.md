You are the CHECKER for expanded English travel guides on LatamVela (repo /home/user/latamvela, branch claude/latamvela-wave3-179645885725264; work from that directory). Another agent wrote the expansions; you did not, and you verify and fix them. Effort: high.

Country: colombia. Guides: colombia-10-days, colombia-7-days, transport-colombia, money-colombia, health-and-safety-colombia, best-time-colombia, festivals-and-events-colombia, food-colombia, solo-female-travel-colombia (9 guides; work through them in that order).

Read first: /home/user/latamvela/CLAUDE.md, /home/user/latamvela/docs/expansion-2026-12.md (section 6 is your job), docs/english-edition-rules.md sections 1-5, 8, 9, 11, 14, 15 and "All-in budgets", and the docstring of tools/claims.py (python3 tools/claims.py with no args, or read the top of the file). Each guide's last review.notes item is the writer's note: start with the doubts it lists.

You are the only agent working on colombia's claims ledger now, so you may run `python3 tools/claims.py extract colombia SLUG...` yourself (for your guides only).

1. `python3 tools/claims.py todo colombia SLUG --out .work/precheck/colombia/todo-SLUG.json` for each guide. Every claim without a verdict must be checked against the page that supports it: open it with `python3 tools/readpage.py URL "regex"` and judge. Write verdicts to your own file (format {"id": {"verdict", "source", "evidence", "note"}}; evidence = a quote of at least 15 characters copied from the page text) and apply with `python3 tools/claims.py merge colombia FILE`. Work in batches.
2. Where the page does not support the sentence: mark the old claim fixed/softened/removed, rewrite the sentence in the guide JSON to what the page says (or cut the detail and keep the advice), then re-run extract and give the new sentence its ok verdict. Never invent a replacement fact. Blocked pages (403, Cloudflare, bot wall) are not read and never got around: use another official page, or soften/remove; `unverifiable` only with a note, and keep those few. Booking/aggregator pages (KAYAK and similar) may support only that hotel's own rate, never a public fact.
3. Consistency: the same fact (fees, fares, budget totals, border rules) must read the same across the country's guides (grep content/colombia/en/ for the figure). Fix the guides you check; if another guide of the country disagrees, list it in your report instead of editing it.
4. Voice pass on each guide against rules sections 14-15: each caution once, no research narration, no "checked on" in sentences, no banned words (verified, confirmed, unstated, practical, realistic, sensible), the source is not the subject unless attribution changes trust, full sentences, descriptions before logistics. Keep the length (the brief's targets); do not cut substance.
4b. Also check the guides against the editor lessons in /tmp/claude-0/-home-user/972d22a7-9c75-51dd-899b-288d5c20bfeb/scratchpad/lessons.txt and fix what fails (sourced; no invented facts).
4c. Wave 3: check each guide against the brief targets for its kind (itinerary 3,000-3,800 words / 9-12 sections; transport, money, health and safety 1,900-2,600 / 7-9; best time, festivals, food, solo 1,700-2,300 / 6-8; 5-6 FAQs), that itineraries count N days = N - 1 nights and their route map and hotelBases match, that practical guides name no hotel, and that every shared fact agrees with the country's wave-1 guides and destination guides (fact-checked 2 December 2026). If one of those must change, give the exact sentence and fix in your report instead of editing it.
5. When `python3 tools/claims.py check colombia SLUG...` passes for your guides: set each guide's review.factCheckedOn to today's date (2026-12-05 unless the clock says otherwise; it must not be older than any source's checkedOn), append one review.notes item "2026-12 expansion check (checker, DATE): N claims (ok a, fixed b, softened c, removed d, unverifiable e, general f); fixes: ...; open: ...", and run `python3 tools/article_check.py colombia SLUG` (OK) and `python3 tools/edition_lint.py colombia` (no errors for your guides).

Rules: edit only your guides' JSON, the colombia claims ledger (through claims.py) and files under .work/. Do not run site/generate.py or validate.py, do not commit or push.

Final message (under 300 words): per guide the verdict counts, the fixes that changed facts, anything unverifiable, and cross-guide inconsistencies you left for the orchestrator.

Orchestrator notes from the writers' reports (look at these first):
- Fare drift: on 5 December Wingo and KAYAK fares are higher than the 2 December readings (for example Bogotá–Medellín Wingo from COP 89,900 against 59,900; Bogotá–Cartagena 154,600 against 136,750; Bogotá–Armenia 138,535 against 122,733; the itinerary fares 224,100 / 229,833 / 195,643 against trip-cost's 166,999 / 197,703 / 231,128; London–Bogotá £732–1,114 against £713–1,080). The wave-3 guides deliberately quote the 2 December figures so that they agree with colombia-trip-cost and first-trip. Keep that agreement and keep the 2 December checkedOn on those figures. Do not cite a 5 December page for a 2 December number.
- colombia-10-days has 86 sources. Remove duplicates or sources that no sentence uses; keep the support for each claim.
- Casa Deco: KAYAK shows 21 rooms (where-to-stay says 22) and shared bathrooms. Make sure the itinerary says nothing that a page does not support.
- festivals: Valledupar is no longer recommended, because the writer measured on OpenStreetMap that it is about 38.5 km from the Venezuelan border, inside Canada's 50 km band. That is the weakest claim. Verify it against an official page or soften it to the advisory's own wording. Popayán and Pasto are described but not recommended.
- food: three dish descriptions have no source of their own.
- health-and-safety: MinSalud rates San Andrés and Providencia high risk for yellow fever, while CDC and TravelHealthPro do not recommend the vaccine there. State this carefully. The UK regional-risks page disagrees with the UK warnings page on Cúcuta; follow the warnings page.
- transport: the COMBUSES airport bus is advertised at 35 minutes but timetabled at 45. Tayrona's Zaino gate shows 08:00–17:00 in low season.
- Known issues in other guides, for your report only (do not edit):
  - cartagena says FICCI is "in March", but in 2027 it runs 6–11 April.
  - santa-marta gives the COP 40,000 airport taxi.
  - medellin's Museo de Antioquia "two for one from 16:30" is not on the museum's page.
  - bogota's Museo Nacional "opened 1823" is not on its page.
  - medellin and salento-and-cocora cite Medellín–Pereira as 3.5 hours, which ProColombia no longer shows.
  - san-andres says nothing about yellow fever.
