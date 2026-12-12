# Chile edition log

## Stage

`translation-reviewed` (30 November 2026, PR #33). English live since 30 November 2026; the 14 translations are reviewed but stay noindex because `liveLanguages` is still `["en"]`. Earlier: English drafted 29 November 2026 on `codex/chile-english` (`881e9586d45cf9f634a24c6d6fba4691a3ba6d44`).

## Review materials

- [Writing plan](../chile-plan.md)
- [Source brief](../chile-writing-brief.md)
- [Per-guide scores, fixes, open questions, advisory record and local checks](../runbooks/chile-handoff-english.md)
- [Full claims ledger](../precheck/chile/english-claims.json)

## Writer’s booking-sensitive items (before stage 2)

Confirm the 2027 Torres del Paine tariff, the Rapa Nui foreign-adult fee and any site-specific guide exceptions. Recheck Australian visits of exactly 90 days with the Sydney consulate. The ten-day mid-range in-country model is CLP 931,788 per person or CLP 1,863,576 for two, with 10% buffer. Irish, Japanese and other ordinary-passport rows are explicitly distinguished from the actual stay granted. Future travel needs date-specific rooms, baggage, links between flights and any local festival programme.

Independent source sample: 39 of 40 booking-sensitive claims confirmed against the original wording. The ferry fare-unit qualifier was removed after the fortieth check.


## English acceptance — 29 November 2026 (stage `english-reviewed`)

**Status: all 21 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `db437e2a`. Merged in [PR #8](https://github.com/YukiIkemori/latamvela/pull/8) as `8f72a13` (8f72a136c0aff8e3b33c746361a35104e8ddb560); translation starts from it.

**Measured first** ([audit](../precheck/chile/audit.md)): verify 60 quotes (seed 9191), 40-claim recheck (seed 4242) 38/40, both misses fixed.

**Full-text fact check of all 21 guides**, booking-critical guides (entry, transport, health and safety, money, first trip, Torres del Paine, Rapa Nui, San Pedro, cost, 7 and 10 days) a second time at depth. About 60 strings fixed: safety advice aligned with the strictest advisory (Canada) in eight guides; minors' documents, SAG penalties, fire-related tourist-card revocation and conditional proof of funds in entry; Las Torres / Vértice booking, closed CONAF campsites and no-refund rules for Torres del Paine; Rapa Nui ticket refund and date-change terms; Valle de la Luna and La Sebastiana concessions; Precolombino holiday closures; Santiago funicular Monday hours; Chiloé ferry runs 24 h; CONAF winter season normally from 1 May; lodging VAT exemption in money; two "N days" titles matched to their durations; 4 unused sources removed. Arithmetic of all three cost models and the 7/10-day night counts recomputed: correct. The 35 changed sentences have ledger verdicts (33 ok, 2 general): 435 claims, 299 ok, 117 general, 19 unverifiable, 0 problems.

**Photos and offers.** Photos rely on the precheck's opening of all 84 Commons pages and licences (3 replaced there). Viator offers checked by product URL and title only (viator.com blocks scripts); live inventory and minimum party sizes not checked.

**Open items (check before booking stays in the text):** 2027 Torres del Paine tariff (Pases Parques says December 2026); Rapa Nui foreign-adult fee page renders by script; Ckary lookout closure rests on the precheck read (valledelaluna.com blocks scripts); US advisory not readable by script (403) — Canada used as the strictest; Australian stays of exactly 90 days; the 19 budget rows need a date-matched purchasable basket; bus contactless payment in Santiago may have changed since March 2026.

## English precheck — stage 2

**Status: drafted, open booking questions.** The second independent sample met the numerical threshold. The edition still has unresolved booking conditions and live prices. Final acceptance remains pending.

The checkout for [draft PR #3](https://github.com/YukiIkemori/latamvela/pull/3) started from `7cc57676ff50dd58fc88c57af454f24ffa2a22c5` on `codex/chile-english`, targeting `main`. The checked content, photo assets and renderer are in `316da36bf150800a71ce041bd67ec44fc44d6d24`. The edition log and sealed sample records are in the following documentation commit.

All 377 current sentences from the writer ledger were reassessed. After revision and re-extraction, the ledger contains **414** current sentences: **279 supported by primary sources**, **116 editorial** and **19 marked unverifiable**. All 19 in the last category are component-based travel budgets. Their arithmetic was independently reproduced, and a matched supplier quote for the complete basket remains outstanding. Eighteen are in the cost guide and one in the ten-day itinerary. The cost guide exceeds the ledger’s 15% warning threshold. This stage recorded 120 corrected or rewritten entries and 57 removed or consolidated entries, with no separate softened verdicts. The ledger retains one earlier resolved entry.

| Guide | Current | Supported | Editorial | Unverifiable |
|---|---:|---:|---:|---:|
| best-time-chile | 19 | 13 | 6 | 0 |
| chile-10-days | 34 | 18 | 15 | 1 |
| chile-7-days | 28 | 12 | 16 | 0 |
| chile-trip-cost | 60 | 30 | 12 | 18 |
| chilean-wine-valleys | 10 | 6 | 4 | 0 |
| chiloe | 10 | 6 | 4 | 0 |
| entry-chile | 26 | 22 | 4 | 0 |
| festivals-and-events-chile | 21 | 13 | 8 | 0 |
| first-trip-chile | 16 | 10 | 6 | 0 |
| food-chile | 5 | 3 | 2 | 0 |
| health-and-safety-chile | 9 | 8 | 1 | 0 |
| money-chile | 14 | 10 | 4 | 0 |
| puerto-natales-and-torres-del-paine | 25 | 20 | 5 | 0 |
| puerto-varas-and-frutillar | 6 | 3 | 3 | 0 |
| rapa-nui | 22 | 18 | 4 | 0 |
| san-pedro-de-atacama | 20 | 16 | 4 | 0 |
| santiago | 15 | 11 | 4 | 0 |
| solo-female-travel-chile | 12 | 11 | 1 | 0 |
| transport-chile | 28 | 24 | 4 | 0 |
| valparaiso | 11 | 6 | 5 | 0 |
| where-to-stay-chile | 23 | 19 | 4 | 0 |

### Independent samples

- Seed **681913** on 407 current claims: **38 agreed, 2 misses** out of 40 sampled from 272 supported claims. Automatic excerpt matching found 39. The human check caught an incorrect legal day count and an ambiguous description of the beds in a two-person room. Entry and island documents, the lodging guide and corresponding cost and itinerary fields were revised. The two affected guides received another source pass. [First sample](../precheck/chile/english-sample-681913.json)
- Seed **395270** on the revised ledger: **40 agreed, 0 misses, 0 unresolved** out of 40 sampled from 279 supported claims. The independent judge checked the claims, conditions and units. Automatic excerpt matching located 33. The other seven required the current official legal text, the seller’s published price and age fields or PDF tables. Of 31 distinct cited URLs, 30 were reopened. An earlier ChileAtiende PDF returned 403. Its short first-read record and the independently reopened regulation, article 4, corroborated that claim. [Second sample](../precheck/chile/english-sample-395270.json)
- A separate random read of 30 editorial verdicts (seed **80261**) covered questions, cross-references, itinerary choices and advice. Day labels and overnight allocations account for many of the ledger’s editorial-share warnings.

### Booking decisions

| Topic | What the primary sources support | What still depends on the booking |
|---|---|---|
| Mainland entry | All 24 listed ordinary-passport rows were checked individually. Immigration sets the stay granted. The consular table and SERNATUR include day 90 for Australia. Decree 359 removes Australia from the prior-visa list. The Sydney consulate describes the exemption as shorter than 90 days. | Ask the consulate about an Australian return on day 90 before committing to that flight. |
| Island entry | Decree 1546, article 3 bis, starts the ordinary 30-day count the day after arrival. Chile Travel counts both flight dates for the return booking. The guides use the shorter window for flight planning. The official documents specify the passenger’s personal return ticket, identity document, 48-hour FUI and the required guest, dates and property details or eligible host’s invitation and folio. | Article 11 provides a written application for an exceptional extension. Its outcome is individual. |
| Rapa Nui National Park | The designated seller displayed foreign admission from CLP 95,000 at ages 13–99 and CLP 38,000 at ages 7–12. The guide costs extra. Rano Raraku and Orongo each allow one visit. The park's sales terms start the ten days at island arrival, its FAQ at first entry. The visitor guide mentions a Rapa Nui host, while the seller specifies an accredited guide. | Establish the actual price for the date and the office’s ruling for a later final entry or host-only visit. |
| Patagonia | SKY displayed Santiago–Natales fares for November 2026 through July 2027. The government runway notice closes 29–31 March 2027, including dates LATAM advertised. The park distinguishes one day from 2–10 consecutive days. For the O circuit, registration, ticket and campsite reservations are separate. | No full 2027 air schedule or firm 2027 park tariff was established. The park seller paused 2027 sales for November’s tariff adjustment and announced a December reopening. |
| Chiloé | Cruz del Sur’s Pargua–Chacao 2026 list gives CLP 16,000 including VAT for a car/SUV/station wagon and about 25 minutes. The posted daytime example runs 09:00 from Pargua and 17:15 from Chacao. On the separate Dalcahue–Quinchao crossing, Puelche lists passengers free and cars at CLP 3,500 including VAT. Daytime service runs about every ten minutes, weather permitting. | The mainland vehicle list does not specify the trip unit. Both timetables are planned departures. Availability, weather, queues and a particular onward connection need the actual date. |
| Calama and San Pedro | LATAM lists directional starting prices. Transfer Pampa’s shared fares require arrival from 06:25 to before 21:15. The higher night transfer requires availability. The park’s closure of the Ckary lookout takes precedence over its appearance in a tour itinerary. | Reprice flights with bags, select both transfers and establish whether the Valle de la Luna outing includes the admission. |
| Ten-day cost | Five Santiago nights, four San Pedro nights and two domestic air sectors. Two people including the 10% reserve come to CLP 1,576,916 budget, CLP 1,863,576 mid-range and CLP 3,104,354 comfort. The comfort room includes breakfast. Cumbres’s refundable USD 200 guarantee for four nights is separate from spending. | The prices are component-based estimates. A matched room and flight basket, airline cabin and bags, tax eligibility, physical SIM purchase and long-haul fare for the nine-night itinerary remain open. The Iberia example uses different trip dates. |
| City and events | The Santiago museum lists two galleries as temporarily closed. The San Cristóbal funicular’s first-Monday exception changes a city day. La Sebastiana’s published CLP 11,000 applies to 2026. Tapati has 2027 dates. | The 2027 house-museum tariff, individual festival programmes, the payable Casas del Bosque tasting price and a late bus after a Frutillar performance require current venue or operator confirmation. |

The four advisories were read in their original languages. The UK names four provinces under emergency measures. Chile’s Decree 168, published 20 November 2026, renewed the measure for 30 days. Germany’s night-road advice applies in and around regions VIII and IX. France specifies parts of Araucanía, Biobío and Los Lagos and separately addresses access on Rapa Nui. Canada’s national caution and advice on border roads are recorded separately. Check the next decree and local conditions for later travel. [Chilean decree](https://www.diariooficial.interior.gob.cl/publicaciones/2026/11/20/44604-B/01/2907837.pdf)

### Reader copy, maps and photographs

The itinerary summaries now render the return to Santiago as an overnight stop. The six-night route displays 3 + 2 + 1 nights and the nine-night route displays 4 + 4 + 1. Cross-guide edits distinguish room from per-person prices, single from return fares, the direction of each coach journey, and the island-stay clock from the park-pass clock. In translation, preserve the bed choice, the shared-transfer cutoff at 21:15, the first-Monday exception and the words “from” and “per person” beside prices. The article review notes carry additional local conditions.

The final 84 Commons originals were checked against the local images, source identifiers, author, licence and location. All 168 derivative files were checked. Three images and their responsive copies were replaced: an overlapping Casablanca view and two food photographs whose capture locations could not be established. Each of the 84 final original-source hashes and each primary WebP hash is distinct. The final hero images for San Pedro and Natales were changed. The full credits carry 34 supplied work titles and 13 source-specific credit lines. Credit display and structured creator information were checked separately. The four Rapa Nui gallery images depict Hanga Roa or the airport. The park requires prior permission for commercial photography inside its boundary. The image review established the reuse licences. Capture permissions would require separate evidence for a park-site image.

### Reader-path checks

Generation and validation used origin `https://latamvela.com`. The ordinary build produced 91 pages, zero indexable pages and zero published articles. Chile is hidden, all 21 English files are drafted, the global hosting header specifies noindex, and the build omits Chile guide URLs and the sitemap. The private check sent all 21 drafts through the article renderer. It checked headings, sources, working fragment links, image credits, robots metadata and both maps. At a 390 px viewport, all 21 pages loaded their hero images and the source and credit panels could be opened without horizontal overflow.

All 343 unit tests ran, with one skipped. Edition lint, including its link pass, returned zero errors and zero warnings in the article content. The individual release checker returned exit 1 on every draft solely because independent `factCheckedOn` was empty. That gate remains with the acceptor.

The final link pass reported 12 HTTP 403 responses (nine Nominatim lookups, the ChileAtiende PDF, SAG’s form and SKY), 4 HTTP 406 responses (Fundación Pablo Neruda, Terrantai and two Forestal pages), and one HTTP 503 response (SernamEG). These link-check results are separate from the direct source reads. Source records and guide notes distinguish confirmed contents, access limits and facts that still require a booking. The claims validator reported zero problems.

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.

## 2026-11-30 Translation (stage `translated`)

Branch `claude/clever-wright-jufgf6` (started from `origin/main` `e1e280c`), draft [PR #33](https://github.com/YukiIkemori/latamvela/pull/33). All 14 languages (de fr it es sv nl da no fi pl pt cs hu ro) of all 21 guides are applied and stamped `translated` (translator: Claude, written directly; one commit per language). English untouched; `liveLanguages` still `["en"]`. Not yet prechecked or reviewed: the next stage is `latamvela-precheck-translation` in a separate session.

`translation_check.py` result (ERROR / WARNING): de 0/3, fr 0/0, it 0/29, es 0/10, sv 0/5, nl 0/0, da 0/0, no 0/0, fi 0/0, pl 0/3, pt 0/12, cs 0/6, hu 0/4, ro 0/24. `translation_qa.py short`: 0 in every language.

Remaining WARNINGs are "extra numbers" (24, 4, 10, 2027 written as digits where English spells them out or states them once) and a few negation cues read by hand. `translation_numbers.py` wrongly proposes `21,070` / `19,913` for Law 21.070 / 19.913; not applied.

For the precheck: the seven MenaVela error classes (lines/border, "Pass" names, per-person vs total, return = round trip, "book first", comma decimals/times/deadlines/nights, CLP separators) were checked by each translator and grep-swept across the 14 languages; they still need the independent read.

English observations (not changed): lowercase "punta arenas" in a best-time source label; the Australian "day 90 ... return flight" sentence in entry-chile is awkward; "Conservation and improvement works" (transport) vs "Runway works" (best-time) for the same Natales closure; the Metro "low band" fare is vague.

## 2026-11-30 Translation precheck and review (stage `translation-reviewed`)

Done in one session that did not translate (skills `latamvela-precheck-translation` then `latamvela-review-translation`), on the PR #33 branch. Every check and fix went through `patch_strings.py`; English, photos and code unchanged.

- Mechanical: `translation_check.py` 0 errors in all 14 languages; `translation_qa.py short` 0; 71 pt number formats fixed. `translation_numbers.py` proposals for Law 21.070 / 19.913 rejected (dot kept, as in the official names) and restored where earlier steps had changed them.
- Full fidelity review of every string (about 1,790 per language) by fresh workers in two groups (A: country.json + planning/itineraries/cost/entry/money/transport/health; B: destinations, food, stays, solo, festivals).
- Residual samples: 150 of the 231 long strings, precheck seed 5501, reviewer seed 9090; languages that failed got a second full review by new workers and a new sample (nl 6603 at precheck; da 7704, sv 7705, cs 7706 at review).

| Lang | Full review A / B (real fixes, booking) | Precheck sample 5501 | Reviewer sample 9090 | After second review |
|---|---|---|---|---|
| de | 43 (5) / 40 (4) | 5/150, 1 | 3/150, 1 | |
| fr | 35 (8) / 41 (4) | 1/150, 0 | 5/150, 1 | |
| it | 16 (1) / 42 (4) | 3/150, 0 | 2/150, 1 | |
| es | 36 (8) / 30 (2) | 3/150, 0 | 2/150, 0 | |
| sv | 30 (2) / 45 (2) | 4/150, 1 | 7/150, 0 FAIL | A3 50 (2) / B3 131 (3); 7705: 0/150 |
| nl | 31 (8) / 36 (4) | 4/150, 2 FAIL | 5/150, 0 | A2 34 (5) / B2 30 (4) before 9090; 6603: 0/150 |
| da | 48 (6) / 41 (4) | 2/150, 0 | 8/150, 2 FAIL | A3 25 (2) / B3 20 (3); 7704: 2/150, 0 |
| no | 33 (8) / 27 (2) | 2/150, 0 | 4/150, 0 | |
| fi | 94 (9) / 84 (8) | 5/150, 0 | 3/150, 0 | |
| pl | 57 (13) / 40 (4) | 1/150, 0 | 4/150, 1 | |
| pt | 32 (5) / 60 (0) | 3/150, 0 | 2/150, 0 | |
| cs | 63 (10) / 61 (2) | 1/150, 0 | 8/150, 1 FAIL | A3 134 (8) / B3 165 (1); 7706: 2/150, 0 |
| hu | 71 (12) / 147 (25) | 2/150, 1 | 5/150, 1 | |
| ro | 68 (19) / 118 (12) | 1/150, 0 | 4/150, 1 | |

Cross-language sweeps (each pattern found in one language checked in all 14): airport and transfer direction (neutral "airport transfer", "Calama transfer", "airport journeys in both cities", 33 fixes), money-chile intro, "Price the road as well as the flight" (7), Centropuerto "Airport stops" = the airport bus's stops, "a mainland flight" = to or from the mainland, Valparaíso "overnight stay" (two nights), "exposed tidal shore", "qualifying invitation", the Rapa Nui 30-day count, Sincro's El Tatio trip, rapa-nui `sources[2].supports` (10 languages). hu now uses Rapa Nui throughout (not Húsvét-sziget).

Recurring error classes (for the next countries' translators): "from 06:25 to before 21:15" ranges; "complete the form from one day before arrival" = at the earliest; conditions moved ("only if you feel well"); "superior twin" left in English or read as a double; "savoury" as spicy; drink spiking; funicular/ascensor as lift or cable car; "shore excursion"; "local service times" read as church services; Chilean street addresses reordered; dash date ranges; "gateway" literal; calques of "price/allow for the road".

Open English items (not changed; English edits are outside this stage):
- rapa-nui `sources[2].supports` "no refunds, date or name changes" can be read as "no changes" against the body (changes allowed within a year); translations follow the body.
- chiloe `sections[2].paragraphs[0]` "Achao is one of the sixteen wooden churches" should say the church at Achao (translations already do).
- chiloe "Look up local service times" is ambiguous (transport or church services).
- Most languages keep official body names in source labels in English; pl localises some ("Gmina").
- Earlier list above (punta arenas lowercase, Natales closure wording, Metro "low band").

`liveLanguages` stays `["en"]` (coordinator instruction): the reviewed translations are built noindex until a language is added there.


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/chile/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-chile | 760 | 2,473 | 9 | 6 | 46 | 8.5 |
| first-trip-chile | 510 | 2,513 | 8 | 6 | 44 | 8.0 |
| chile-trip-cost | 1,015 | 2,342 | 7 | 6 | 44 | 8.0 |
| where-to-stay-chile | 458 | 3,098 | 8 | 5 | 55 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/chile/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| chilean-wine-valleys | 397 | 2,278 | 7 | 6 | 25 | 6.5 |
| chiloe | 430 | 2,324 | 9 | 6 | 27 | 6.5 |
| puerto-natales-and-torres-del-paine | 559 | 2,872 | 8 | 6 | 30 | 7.0 |
| puerto-varas-and-frutillar | 341 | 2,327 | 9 | 6 | 35 | 6.5 |
| rapa-nui | 562 | 2,245 | 8 | 6 | 33 | 7.0 |
| san-pedro-de-atacama | 510 | 2,587 | 8 | 6 | 41 | 8.0 |
| santiago | 525 | 2,352 | 8 | 6 | 42 | 7.5 |
| valparaiso | 522 | 2,134 | 8 | 6 | 32 | 7.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): Puerto Natales nights (three or four by bus, or either side of a W trek); new Castro (Chiloé) base; Torres del Paine bus timing; Rapa Nui ticket validity from the first site visit (where-to-stay, first-trip).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/chile/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-chile | 488 | 2,237 | 8 | 5 | 40 | 8.0 |
| chile-10-days | 637 | 3,461 | 12 | 5 | 60 | 8.3 |
| chile-7-days | 560 | 3,139 | 10 | 6 | 60 | 8.0 |
| festivals-and-events-chile | 425 | 2,227 | 8 | 5 | 34 | 7.8 |
| food-chile | 375 | 2,191 | 8 | 5 | 39 | 7.9 |
| health-and-safety-chile | 557 | 2,431 | 8 | 6 | 21 | 7.5 |
| money-chile | 360 | 1,880 | 8 | 6 | 34 | 7.0 |
| solo-female-travel-chile | 430 | 2,213 | 8 | 5 | 24 | 7.0 |
| transport-chile | 590 | 2,502 | 8 | 6 | 50 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): seven-day totals CLP 360,000 / 570,000 / 1,300,000 a person (trip-cost, first-trip); SKY's dated Basic return of 16-20 December at CLP 83,980 in place of 'from' fares no longer on SKY's page (first-trip, san-pedro-de-atacama); FlixBus Santiago-Valparaíso CLP 3,999 (valparaiso, where-to-stay, first-trip, trip-cost); Bus-Sur's last Punta Arenas-Natales bus 21:00 from October to April, 19:00 from May to September (puerto-natales-and-torres-del-paine, where-to-stay); Puñihuil 25 km from Ancud (chiloe); Pargua kept at 60 km from Puerto Montt, sourced to Chile Travel (first-trip).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check chile cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 2/0 (puerto-varas-and-frutillar held). The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.
- Held guide: `chile/puerto-varas-and-frutillar` keeps the earlier published overlay; the new translation is on branch `claude/cs-held-overlays` (translation_check misreads the English "1,050 km" as 1 and 50). Publish it after the checker is fixed.

## Romanian wave 2 (2026-12-06)

3 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

1 Hungarian overlays of the current English (puerto-varas-and-frutillar) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: puerto-varas-and-frutillar.
- `chile/puerto-varas-and-frutillar` (cs): the new translation of the current English was read in full against the English by an independent reviewer on 2026-12-06 (2 wording fixes: "ručně dělané dorty", sailing on yachts), `translation_check chile cs` 0 errors, marked reviewed and published through `--mark`. `docs/handover-cs-held-overlays.md` is closed.

Czech post-publish sample (2026-12-06, seed 88213, 150 rows from all 11 countries, 85 from trip-cost, where-to-stay, itinerary and first-trip guides): 3 rows with a real error, 0 booking-critical (pass). Fixed: brazil/pantanal "skotskými farmami" (Scottish) to "farmami na chov skotu", two case/agreement slips in colombia/first-trip-colombia and mexico/cancun.

## French wave 2 (2026-12-06, claude/fr-wave2)

2 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check chile fr` 0 errors; marked reviewed, then published.

## Family, SIM/eSIM and day-trip guides (2026-12-08, branch claude/project-thread-bjjyft)

Four new guides, published in 15 languages: `family-chile`, `connectivity-chile`, `day-trips-from-santiago`,
`day-trips-from-puerto-varas` (all `kind: planning`).
- Stay22: family and day-trip guides keep `hotelBases` with the same named hotels as `where-to-stay-chile`
  (shared 11-country rule of 2026-12-08: edition_lint and `answer_booking_allowed` accept `family-` and `day-trips-`);
  the SIM guide gets the generated first-nights box (`connectivity-` added to `FIRST_NIGHTS_RE`).
- English: written by one agent per guide; independent fact-check by other agents (17 fixes); one blind editor
  score as the contract (SIM 8, family 7, Santiago 7, Puerto Varas 6); one fix round; closed by checklist.
  Every booking-critical item is fixed or stated in one sentence as unpublished. Open (no official figure online):
  Transvip fares, child fares on LATAM/SKY/JetSMART/FlixBus, Entel's passport activation step (ayuda.entel.cl behind
  Cloudflare), chip prices, bus fares to Isla Negra/Pomaire/Frutillar/Puerto Montt/Chiloé, El Yeso ticket and closure
  months, Osorno volcano chairlift and transfer prices (volcanosorno.com unreachable), Puñihuil boat fare.
- Translations: Claude Sonnet, one translator per language; a different agent read every string of each language
  and drew a 150-row sample (seeds 81201-81214, de..ro in site order): 0 serious errors left in every language (pass);
  cs/hu/ro also read once more for naturalness. Cross-language pass on 14 risky sentences (86 strings fixed; main
  patterns: "in as little as" read as "only", midday read as dinner in da/no, "community boats", "drive yourself back"
  read as "alone", cs "dvoulůžkový" for a double room). English clarified afterwards: ski-road hours and the
  Concha y Toro ticket rule (both retranslated in 14 languages).
- Found in older guides, not changed here: `puerto-varas-and-frutillar` gives the Vicente Pérez Rosales summer last
  entry as 17:30 (Pases Parques now says 17:00); `chilean-wine-valleys` says Concha y Toro dates move "free with 24 hours'
  notice" (the current FAQ has no 24-hour rule); `first-trip-chile` could link the SIM guide for the 30-day IMEI rule;
  `san-pedro-de-atacama` does not say El Tatio refuses pregnant visitors; `where-to-stay-chile` Hostal Forestal
  "from CLP 50,000" vs its rate CLP 25,000 per person.

## 2026-12-12 — five existing Chile guides, [draft PR #133](https://github.com/YukiIkemori/latamvela/pull/133)

Branch `fix/chile-facts-dec12` from `origin/main` `64ebef86`, content commit `77cbc581`. This supersedes the five December 8 follow-ups above. All sources below were read on 12 December 2026.

- `puerto-varas-and-frutillar` — [Pases Parques](https://www.pasesparques.cl/es/puerto-varas-270/parque-nacional-vicente-perez-rosales-3600) lists 17:00 last admission and 18:00 closing in summer. March appears in both schedules, with no changeover date. The ticket prices keep their earlier check date as the public timetable did not show the amounts.
- `chilean-wine-valleys` — [Concha y Toro FAQ](https://enoturismo.conchaytoro.com/en/faq/) (updated 20 October 2026) expressly allows free changes of date or time with at least 24 hours’ notice if space permits. A customer cancellation does not qualify for a refund.
- `san-pedro-de-atacama` — the [El Tatio rules](https://eltatio.net/) exclude pregnant visitors and children aged 0–7. All 15 versions already included pregnancy. Clarified the full age range and the separate advice against visits for people over 70.
- `where-to-stay-chile` — [Hostal Forestal](https://www.hostalforestal.com/habitaciones/) quotes doubles with shared bathrooms from CLP 25,000 per person per night, hence CLP 50,000 for two. No live inventory check.
- `first-trip-chile` — linked the SIM guide for the 30-day registration window from activation with a Chilean SIM in a phone bought abroad. [SUBTEL](https://www.subtel.gob.cl/subtel-llama-a-registrar-los-dispositivos-moviles-comprados-en-el-extranjero-y-activados-desde-hoy-segun-la-normativa-multibanda-sae/) describes the rule from 11 February 2019. The Multibanda foreign-visitor page was unavailable.

English and 14 overlays per guide. Existing publication settings and review history preserved. Independent review covered all 168 translated changes (12 IDs per language). No booking-critical errors found. Clarified the foreign-visitor ticket labels in sv and no. No external translation service. No full-edition sampling for this targeted refresh.

All five article checks passed. Edition lint returned 0 errors and 8 existing warnings. Translation checks returned 0 errors for all 350 overlays. The 11 new warning lines concern valid wording of prohibitions, advice and non-refundability. No number-format proposals, short strings, duplicate translations or language mismatches on the changed IDs. Both hu register flags are false positives. Generated 4,276 pages (4,156 indexable). Chromium at 390 px loaded the 75 pages and followed the in-paragraph SIM link in each language.

PR-mode validation with `--origin https://latamvela.com --changed` passed for the 5 changed guides and the whole generated site (249 published articles in all 15 languages, 148 translation warnings). The additional run without `--changed` was stopped before completion. No production deployment or external booking test.
