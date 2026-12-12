# Panama edition log

## Family, day trips and SIM/eSIM · 11 December 2026 · translation-reviewed, unpublished

Branch `codex/panama-translation`, content through `2beda0b8`. Both handover commits are retained.
The reviewed English at `fab39f4c` was combined with main `64ebef86` in `2aed48d0`.
English and registry remain `drafted`. All 42 new overlays are `reviewed`. No release or ready-for-review action is authorized.
The December 8 resume instructions below are historical. Keep this PR in draft pending Yuki's publication decision.

Direct GPT-6.3 Astra translations at medium effort covered 467 stable IDs per language.
A separate reader compared every row with English. A fresh judge then read all 118 eligible
non-source strings of 120+ characters, plus 32 random strings of 60–119 characters and
30 separate short strings. Each sample used the same three guides. A new seed reshuffles
the 118 long rows and redraws the smaller groups. The main limit was 5 errors including at most
1 critical error in 150 rows. Failures received a second full review and a fresh judge.
Counts below are error rows / critical rows. Short counts refer to the final draw.
The [sample records and cross-check](../precheck/panama/family-day-trips-connectivity/phase7-crosscheck.md)
keep the first results, separate cross-check findings and fixes.

| Language | Full read | Seed 61211 | Second full read | Seed 61212 | Short |
| --- | --- | --- | --- | --- | --- |
| de | 12/5 | 2/1 | — | — | 0/0 |
| fr | 13/2 | 2/2 | 6/3 | 3/0 | 0/0 |
| it | 9/2 | 2/2 | 4/1 | 0/0 | 0/0 |
| es | 7/0 | 5/2 | 4/3 | 2/0 | 0/0 |
| sv | 6/0 | 0/0 | — | — | 0/0 |
| nl | 14/9 | 2/1 | — | — | 0/0 |
| da | 8/5 | 3/2 | 2/0 | 1/0 | 0/0 |
| no | 19/13 | 3/1 | — | — | 1/1 |
| fi | 10/2 | 2/0 | — | — | 0/0 |
| pl | 14/6 | 2/0 | — | — | 0/0 |
| pt | 11/5 | 1/1 | — | — | 1/1 |
| cs | 11/8 | 5/4 | 4/3 | 4/1 | 0/0 |
| hu | 18/5 | 2/1 | — | — | 0/0 |
| ro | 14/5 | 1/0 | — | — | 2/1 |

The numbers pass proposed five changes, all in the existing Norwegian 7-day guide. None were applied.
For the three new guides the QA scans found no compressed rows or duplicated long text. Reviewers
checked the register and language candidates against English. They included possessives, proper
names in Spanish and mobile tariffs. The table records the judges' findings separately from
later clarifications, including the wording of the rule on airline connections for unaccompanied minors.

`translation_check.py panama` returned zero errors across 294 overlays. For the 42 new ones,
reviewers checked 41 warnings, 65 register candidates and 4 language candidates. There were no
remaining number patches for these guides. The full build and validation after combining the
branches passed. The final build and validation with `--changed` against `2aed48d0` passed for
4,276 pages (4,156 indexable) with 10 unrelated warnings. The drafts were absent from the site.
An offline Chromium check rendered the 45 draft pages through the site's article renderer
at 390 and 1366 pixels. All 90 checks passed for language, title, short answer, hero image
and horizontal overflow. No live URLs or third-party booking flows were tested.


## Family, day-trip and SIM/eSIM guides — 8 December 2026 (stage `english-reviewed`, PAUSED by Yuki)

**Paused on 2026-12-08 at Yuki's request (all threads stopped). Nothing merged; no PR opened yet.**
Branch `claude/project-thread-276w0k` (from `main` at `5230b58`).

Three new English guides (kind `planning`): `family-panama`, `day-trips-from-panama-city`, `connectivity-panama`.
Written by one worker each, then independently reviewed by a different worker each (fact check, photo check, one
blind score with `briefs/editor.md`, edits to that list, closed by checklist; no re-score).
Review fields set (`factCheckedOn` etc. 2026-12-08) but `review.status` and registry status are still `drafted`
on purpose: Panama is public, so English is flipped to `published` only together with the 14 overlays.

Shared code change on this branch (same lines proposed to all 11 country threads so merges do not conflict):
`FIRST_NIGHTS_RE` gains `connectivity`; `answer_booking_allowed` and edition_lint 5a allow hotel boxes on
`family-` and `day-trips-` guides (hotels copied from `where-to-stay-panama`).

| Guide | Blind score | Contract | Open items |
| --- | --- | --- | --- |
| family-panama | 7.5 | 5/5 critical, 7/8 other | no Pacific beach/Taboga/Gamboa family option; Punta Culebra out (stri.si.edu blocked); no child rates for Guna Yala/Bocas boats; Miraflores photo licence re-check |
| day-trips-from-panama-city | 7.5 | 6/6 critical, 5/8 other | no Soberanía fee or El Valle/Portobelo bus fares published; lunch outside totals; one tour operator only; Canal Railway and Pacific beach day missing; UNESCO 403 |
| connectivity-panama | 7.0 (scored by the reviewer itself, no fresh worker available) | 4/4 critical, 4/6 other | Tigo prices from La Estrella de Panamá 28 Apr 2026 (tigo.com.pa 403); SIM card price unpublished; no coverage maps for Bocas/Boquete |

**Next steps to resume:** (1) build+validate, commit; (2) translate the three guides into the 14 languages
(skill `latamvela-translate`, one Sonnet worker per language), then `translation_numbers.py` (only these
slugs' lines) and `translation_check.py`; (3) independent check per `10-translation-check-prompt.md`
(about 150 sampled sentences per language, known traps: one-way/return, "within 24 h" vs "24 h before",
pl lodża, sv middagstid, "the night of"); (4) set English and all overlays to `published`, registry
`published`; (5) merge `main` in, open the PR (draft, then ready), CI, merge, check the live pages.

## Translation review — 30 November 2026 (stage `translation-reviewed`)

**Status: all 14 languages reviewed** (de fr it es sv nl da no fi pl pt cs hu ro), 18 overlays each, every overlay `review.status: reviewed` (252). `liveLanguages` stays `["en"]`: translated pages are built noindex until Yuki adds the languages. Branch `claude/project-thread-h3c7h5` (the #57 translation commits plus the review fixes).

**Exception approved by Yuki (2026-11-30):** the translation was made by Claude and the review was also done by Claude, in a separate, fresh session that never translated these strings (the agent that checks a stage never produced it).

**Method (strict, as asked).** (1) Two full fidelity reviews of every string from the start, each by a fresh worker per language and half (groups A and B, 56 workers in all). (2) A cross-language check: every string misread in at least one language in either review (about 290–344 rows per language) was read again in every language. (3) A strict-count 150-row residual sample per language (seed 6101, every meaning change counts; pass = at most 5 rows with an error and at most 1 booking-critical). (4) A short-field sweep of every title, description, searchIntent, heading, FAQ question, keyword, section/table title, caption and country.json field (about 400 rows per language).

| | de | fr | it | es | sv | nl | da | no | fi | pl | pt | cs | hu | ro |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Review 1: strings fixed | 33 | 19 | 10 | 31 | 21 | 18 | 28 | 16 | 45 | 25 | 25 | 14 | 54 | 26 |
| Review 2: strings fixed | 30 | 26 | 26 | 31 | 39 | 34 | 42 | 22 | 26 | 39 | 22 | 16 | 44 | 30 |
| Cross-language: strings fixed | 15 | 20 | 21 | 14 | 14 | 30 | 16 | 6 | 19 | 23 | 22 | 16 | 20 | 13 |
| Short fields: strings fixed | 2 | 2 | 2 | 5 | 2 | 4 | 6 | 9 | 9 | 12 | 3 | 12 | 7 | 5 |
| Sample 6101: rows with an error / booking-critical (of 150) | 1/0 | 2/0 | 2/1 | 0/0 | 1/0 | 1/0 | 2/0 | 1/0 | 0/0 | 4/1 | 1/0 | 1/0 | 1/0 | 2/0 |

All 14 pass the acceptance rule. The two booking-critical sample rows: it "A late private transfer costs extra" (read as late evening; checked in all languages, the rest are right) and pl "shared city road transfer" (a direction "from the city and back" added). `translation_check.py`: 0 errors in all languages. Build and validate pass (420 pages, 244 indexable); unit tests 345 OK.

**English sentences misread by the translator (added to the list above; check them first in future countries):** price "before X" still read as a time in several languages; "specifies / calls for / urges / says to" hardened to "requires" or softened to "recommends"; "with the appropriate ID" attached to residents only (it covers citizens too); "your own travel advice" (= your government's advice); "It lists no sockets" (= there are none); "quotes" (= states a price); "Keeping the room on Isla Colón" (= with the room there); "The Wailidub operator quotes" (the package's operator, not one on the island); "Look for the local civic programme" (official programme, not bourgeois or festive); "land visit" at the canal (from the shore, not mainland); "stay on the town side of the outing" calqued; "respectively" in the drink tiers lost; "may" dropped from "mobile coverage may be unreliable"; "What does the island come to" (= the island stay costs).

**Correction to the brief:** "the return boat" / "return boats" / "shared return 4×4 transport" in the Guna Yala packages means the round trip (there and back), not the boat back. One round-2 brief said otherwise for a short time; every language was re-checked and these strings now say round trip.

**Left as is:** country.json titles over 80 characters with the "| LatamVela" suffix (the English is 82–84; Mexico's precedent); several hu/es searchIntent strings over 170 (searchIntent has no limit). `translation_qa.py` register candidates (hu 96, da 22, es 10) are pattern false positives.

## Translation — 30 November 2026 (stage `translated`)

**Status: 18 guides + country.json translated into all 14 languages** (de fr it es sv nl da no fi pl pt cs hu ro), 1,541 strings per language, every overlay `review.status: translated`, translator stamp "Claude". Not reviewed: an independent reviewer (a different session, not the translator) does `latamvela-review-translation` next. Started from `main` at `ad9e2fa` (English merged in #25 as `fd69b1b`). Branch `claude/project-thread-80iqxg`.

**How it was made.** Each language was translated in two halves by two fresh workers (brief `latamvela-translate/briefs/translator.md` plus the LatamVela error list: dropped modifiers in short fields, added directions on neutral transfers, dropped before / only / unless, pt você forms). Then a different worker read all 1,541 strings of the language against the English (`latamvela-precheck-translation/briefs/fidelity.md`), and every misreading found in one language went onto a shared list of hard English sentences (about 60) that one more worker per language checked (two rounds for de fr it es sv nl). Last, the price sentences where "before" means "excluding" were checked by hand in every language, and number formats were converted (`translation_numbers.py`; B/. amounts by hand, which the tool skips).

| | de | fr | it | es | sv | nl | da | no | fi | pl | pt | cs | hu | ro |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full fidelity read: real errors fixed | 41 | 52 | 45 | 46 | 52 | 38 | 38 | 66 | 84 | 66 | 59 | 56 | 49 | 61 |
| Hard-sentence sweeps: strings fixed | 52 | 39 | 38 | 32 | 24 | 49 | 21 | 11 | 7 | 15 | 7 | 15 | 15 | 26 |

`translation_check.py`: 0 errors in all 14 languages. `translation_qa.py`: 0 short strings; register candidates (es 10, da 22, no 5, cs 2, it 1, sv 1, hu 96) were read and are false positives (the hu pattern matches -ed/-od word endings); pt has no tu forms or Brazilian words. Build and validate pass (420 pages); unit tests 345 OK. The fix lists are in `.work/qa/panama/` (not committed).

**English sentences most often misread (check these first in the review):** "before the road transfer / before drinks / before 8.5% local taxes" (= excluding); "Price both flight seats" (seats, not airfields); "restricts visits to Zapatilla 1" (on, not only to); "Land at the dock" (go ashore); "move the canal visit forward" (earlier); "quotes US$23" (states, not charges); "land cabin / above-ground cabin" (on the island, not overwater, not mainland); "a charge on the card deposit" (surcharge for paying the deposit by card); "US$416 ... for the balance and the two fees" (416 covers both); neutral "airport transfer", "David airport shuttle", "Tocumen sedan fares", "mainland transfers", "city transfers" given a direction; "scheduled services by day" (depending on the day); "rideshares" (ride-hailing apps); "Early / Dawn bands" (marching bands); "the baskets" (price estimate); "proof of funds requested at the border" (may be requested); "nine-night" read as nine-day; "Local events are not booked by the liturgical calendar" (dates not fixed by it).

**Open for the reviewer:** a few long descriptions were cut to fit 170 characters and read tersely (fr health, it where-to-stay, es festivals). Names follow one form per language (e.g. de Panama-Stadt, fr Panama City, es Ciudad de Panamá, no Panama by, hu Panamaváros).

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 18 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `d0fa82f`. Merged in [PR #25](https://github.com/YukiIkemori/latamvela/pull/25) as `fd69b1b` (fd69b1b23f46fb3ab15e7d30ee5e3663290fd775); translation starts from it.

**No ledger to measure** ([audit](../precheck/panama/audit.md)): the precheck left no claims ledger, so the acceptance checked every concrete sentence of all 18 guides against official pages instead of sampling.

**Fixes (about 54 strings):** CDC malaria provinces, Canada's night road and boat warnings, Panama City district advice from France and Canada, the customs threshold wording, water-taxi payment, Zapatilla rules and refund terms, guides for Barú and the Quetzal trail as safety advice, the Guna Yala extra departure, partial-transit dates, MiAmbiente fees re-sourced, Copa's Tocumen–David flights; three photo captions (no Atlantic Bridge or altarpiece in the images; Albrook metro station); the Palmira coffee offer no longer names a farm the listing does not name.

**Photos and offers.** Photos rely on the precheck's check of all 72 Commons pages; 10 re-sampled (seed 5101), all licences and places match. Viator offers 127626P84, 142023P1, 127626P12, 32283P1 and 31465P1 found by product code in search results (viator.com blocks scripts).

**Open items:** travel.state.gov, tourismpanama.com, gacetaoficial.gob.pa, ihg.com, iberia.com and mupa.gob.pa block scripts (US advisory lines rest on the writer's reading; Holiday Inn Obarrio details; the €645 Iberia fare); no official Panama City–David coach fare page opened (US$20 kept as an estimate from a reseller listing); Barú summit road reopening after the July 2026 landslip; Air Panamá seat prices; whether the fish-market walk lies in a listed township.

## English writing · 30 November 2026

Stage `english-drafted` on `codex/panama-english`. The isolated checkout began at `034a717bf46c9013d905e81113e5d1f22441a5ce`, the merge of #16. While writing was in progress the branch incorporated #17 by fast-forward to `ac1bb50f453271e82948bf0cbf3bc3a05a42ad21`. The article, image and itinerary snapshot is `83b238992eb03de5dc508f8840016eddf90673e2`. The country is hidden and all article and registry statuses are drafted. The 18 slugs match the [approved plan](../panama-plan.md). [Writing brief and primary sources](../panama-writing-brief.md)

### The two itineraries and the budget

The seven-day route uses Panama City (3 nights), western Guna Yala via Cartí (2) and Panama City (1). The nine-night route uses Panama City (2), Boquete (3), Bocas Town (3) and Panama City (1). The westbound domestic flight leaves Tocumen for David; the flight back from Bocas lands at Albrook. The road to Almirante and the water taxi are separate sections of the map. The two city stays appear on one marker with both night counts. Port and road positions are schematic; readers should use the landing named on their reservation.

The separate 30 March–9 April 2027 cost example buys ten nights and one domestic flight per traveller. It uses five city nights in three stays, two nights at Wailidub and three in Boquete, then a daytime coach back from David. Approximate totals for two are US$3,050 / US$3,430 / US$4,390. Full dated seating, rooms, taxes and transfer conditions were unavailable. Air Panamá’s checkout returned a TLS error. The guide identifies the local school’s US$150 one-way estimate per person; the Iberia comparison returns on 6 April. Neither is represented as a held ticket. Wailidub’s quoted two-person package plus separate comarca and port charges comes to US$786. The price does not establish which islands the crew may visit that day.

### Route decisions and remaining checks

- All five national advisories were readable, including the US advisory. Advice differs over remote eastern Guna Yala, Darién and the Caribbean coast, the city and province of Colón, and city districts. Both routes omit the Darién and Colombia. For those following France’s restrictions, use the financial district and Amador in place of San Felipe; Miraflores replaces an unwanted Colón leg. See the distinctions between tourist admission, arrival funds, the customs declaration and the regional checkpoint in the [entry article](../../content/panama/en/entry-panama.json).
- Ask the host for the driver and boat’s current permits, child access charges, weather cancellations, lifeguard provision and the particular landing. The Guna Congress closure of Uggubsibudub takes precedence over a generic operator offer. A disrupted trip can stay on the mainland. For Bocas, use activities on the island where the traveller already is; the marine park rules distinguish Zapatilla 1 and 2.
- For Barú and the Quetzal trail, recheck each entrance, guide/vehicle price and same-day capacity before booking. Closure and reopening announcements refer to particular dates and approaches. The itinerary still works with the coffee farm and a day in town.
- The 2027 Carnival window and traditional Corpus Christi Thursday are calendar calculations. The city and Las Tablas have separate programmes. Local performances, seats and access after the Azuero earthquake need confirmation. The November commemorations have fixed dates and locally set routes.
- The hotel guide compares six areas and provides three named properties for each of the five recommended overnight areas. Its historic-quarter properties provide context for the city comparison. Several properties provide rates only after the visitor enters dates. Package availability, flight baggage and live affiliate inventory remain open. The guide lineup and overnight counts were retained.

### Author checks

| Check | Result |
| --- | --- |
| Guides | 11 planning, 5 destinations, 2 itineraries. A reader who did not write each guide scored the copy at 8.5–9.0/10 after editing. This was writing-stage editing. Independent Stage 2 and acceptance remain pending. |
| Photographs | 72 distinct images for the 18 guides. Four each, with 1200px and 800px WebPs. The converted images were visually checked and all 144 decoded in the file check. The credits preserve creator, original URL, licence and changes. Distribution: CC BY-SA 4.0 ×32, CC BY 3.0 ×14, CC BY 2.0 ×9, CC BY-SA 3.0 ×9, CC BY-SA 2.0 ×5, CC0 ×3. [Photo ledger](../../content/panama/photos.json) |
| Canonical generation and validation | Origin `https://latamvela.com`. Passed with 284 pages, zero indexable, and 103 existing published articles in the repository. No Panama draft article is served by the normal build. The hosting-wide noindex header remains. |
| Normal unit tests | 343 tests, 342 passed and one skipped. |
| Editorial and link lint | 18 guides, zero errors, warnings or info. Article sources included 141 distinct URLs. The final URL sweep returned 115 successful responses and 26 exceptions (15 HTTP 403, two 406, eight 503 and one 520). Each affected article’s notes name the source and status; the original research and any unresolved conditions are identified separately. |
| Article release simulation | All 18 reported only the acceptance-owned `review.factCheckedOn`. All other release checks passed. Article sections and fact-source entries carry 30 November dates. |
| Reader rendering | The private preview used the production country and article renderers with draft data supplied in memory. Chromium followed each of 18 links from the country hub at 390 and 1280 pixels. The noindex directive, photo decode, credits, source sections, budget table, two itinerary SVGs and horizontal extent passed. Both itinerary maps were visually inspected. |

The three supplementary regional overview maps were built from five OpenStreetMap features and Natural Earth administrative regions. Their English and German previews passed at desktop and mobile widths. The canonical validator rejects active area-map files for unpublished guides. The [Panama map specification](../research/area-maps/regions-panama.json) retains the inputs; the comparison articles and both itinerary maps can be read at the writing stage. Once the three guides qualify, run `python3 tools/area_map_build.py docs/research/area-maps/regions-panama.json` with Shapely 2, then `python3 tools/area_map_labels.py panama SLUG` for `first-trip-panama`, `best-time-panama` and `where-to-stay-panama`. No publication flag or validator was changed to enable a map.

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/panama/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-panama | 920 | 1,949 | 8 | 6 | 19 | 7.5 |
| first-trip-panama | 762 | 2,524 | 7 | 5 | 44 | 7.5 |
| panama-trip-cost | 1,325 | 2,373 | 7 | 5 | 49 | 8.0 |
| where-to-stay-panama | 788 | 2,519 | 7 | 6 | 43 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/panama/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| bocas-del-toro | 776 | 2,649 | 8 | 6 | 34 | 7.0 |
| boquete | 799 | 2,655 | 8 | 5 | 46 | 7.5 |
| guna-yala-san-blas | 842 | 2,362 | 7 | 6 | 23 | 7.0 |
| panama-canal | 707 | 2,246 | 7 | 6 | 27 | 7.5 |
| panama-city | 656 | 2,443 | 7 | 6 | 28 | 8.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): Casco Antiguo and France's advice as in panama-city; Copa fare about US$80 one way; Old Bank boat; Bocas arrivals by water taxi; US$ instead of B/. in entry (all four guides).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/panama/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-panama | 695 | 2,208 | 7 | 6 | 35 | 8.3 |
| festivals-and-events-panama | 620 | 2,246 | 8 | 6 | 37 | 7.6 |
| food-panama | 566 | 2,240 | 8 | 5 | 35 | 8.2 |
| health-and-safety-panama | 960 | 2,441 | 9 | 6 | 18 | 8.2 |
| money-panama | 650 | 1,946 | 8 | 6 | 40 | 7.5 |
| panama-10-days | 859 | 3,380 | 12 | 5 | 79 | 8.0 |
| panama-7-days | 854 | 3,064 | 11 | 5 | 48 | 7.4 |
| solo-female-travel-panama | 663 | 2,016 | 8 | 6 | 28 | 7.4 |
| transport-panama | 783 | 2,512 | 8 | 6 | 41 | 8.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): France's advice on Casco Antiguo in one shared wording (San Felipe and Santa Ana, by day; panama-city, first-trip, where-to-stay); operator fares of 5 December: Boquete-Bocas van US$40.95, Old Bank boat US$9, Bocas airport taxi US$6, David van US$25.95, Playa Estrella and Zapatilla boats (bocas-del-toro, boquete, first-trip, where-to-stay, trip-cost); Bocas flight 50 minutes with Copa, 45 with Air Panamá; trip-cost totals re-run (US$2,330 / 3,300 / 5,240 for two).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check panama cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 6/0 FAIL, then seed 62: 1/0 PASS (global fixes between). The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

5 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

2 Hungarian overlays of the current English (first-trip-panama, panama-trip-cost) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: first-trip-panama, panama-trip-cost, where-to-stay-panama.
## French wave 2 (2026-12-06, claude/fr-wave2)

2 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check panama fr` 0 errors; marked reviewed, then published.

## Family, connectivity and day-trip guides published, 2026-12-12 (Claude, integration branch claude/project-thread-l0h8xq)

Accepted independently of the writers (Yuki, 12 December 2026: publish every existing guide). Booking-critical claims were re-read on their official or operator pages (entry and minors' rules, admission and child bands, fares, airport taxis, SIM/eSIM plans); unconfirmable items stay written as "not published, ask the operator". `translation_check` 0 ERROR in all 14 languages. English, registry and all 14 overlays set to published in one go (15 languages at once).
No fixes needed. Not re-read: +Móvil price list (JavaScript page) and tigo.com.pa (403); left as read on 8 December.
