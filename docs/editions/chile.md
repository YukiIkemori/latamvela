# Chile edition log

## Stage

English drafted on 29 November 2026. The 21 English guides remain hidden and carry no independent approval date. Branch `codex/chile-english` starts at `881e9586d45cf9f634a24c6d6fba4691a3ba6d44`. Use the draft PR head for the writer commit.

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
