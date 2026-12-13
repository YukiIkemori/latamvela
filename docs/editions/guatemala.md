# Guatemala edition log

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 19 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `db1c742`. Merged in [PR #28](https://github.com/YukiIkemori/latamvela/pull/28) as `a6f4b95` (a6f4b95856a37b4e0bb870855295ce52098d612e); translation starts from it.

**Measurement** ([audit](../precheck/guatemala/audit.md)): recheck sample 33/40 agree, 2 minor misses fixed, 5 blocked. Every sentence was then checked in four packets and a cross-guide sweep: 124 string fixes. Ledger 697 claims, 0 problems.

**Fixes:** complete Guatemala City zone lists (Canada, France, UK, Germany), CDC malaria by department and yellow fever, the SAT traveller declaration as required, minors and cash rules, daylight buses and luggage, lake-boat safety, licensed guides for volcanoes and walks, photographing women and children, women's advice in full, US-only and prensa.gob.gt claims re-sourced, wholesale rates labelled, state of siege wording.

**Photos:** the 11 photos flagged for facility permission were opened on Commons: public outdoor ruins, airport exteriors and aircraft with free commercial licences and no restriction notice. Kept.

**Open items:** travel.state.gov, gt.usembassy.gov, prensa.gob.gt, CONAP pages, IGM (USD 25 extension fee), Guatemala Transportation and OX Expeditions (406) could not be read; the Flores causeway vehicle access; the 2027 Antigua procession programme; whether the Zacapa and Izabal state of siege is extended after about 14 December 2026.

## English writing · 30 November 2026

Stage `english-drafted` on `codex/guatemala-english`. The checkout began at `034a717bf46c9013d905e81113e5d1f22441a5ce` (#16). After the country index was saved, a normal merge brought in `ac1bb50f453271e82948bf0cbf3bc3a05a42ad21` (#17). The regional path is `/latin-america/`. None of these guides needs a regional monthly link.

### Booking decisions and remaining checks

| Decision | What the draft establishes | What the traveller still needs |
|---|---|---|
| Entry | Ordinary passport examples for US, British, Canadian, German and French citizens, with each government's own validity wording. Admission uses the CA-4 clock and an extension requires a decision before expiry. | Other nationalities, emergency documents, visa decisions, the operational SAT declaration and current extension fee. Minex, SAT and the IGM fee page returned 403. The Congress decree index also returned 403. Article 81 of the September 2026 law was read in the published text hosted by GO Asociados and the effective date checked against the Guatemalan government news agency. |
| Health and road travel | UK, Canadian, German, French and US guidance was compared, including route-specific cautions. The dated US advisory was readable in one worker’s ordinary first request, while other workers received 403. The lake village of San Marcos La Laguna is in Sololá. Use the advised route through Sololá and daylight for the transfer. | The day’s road and boat conditions, the individual’s insurance and medical advice. The 30-day measures announced in November for Zacapa and Izabal have their own dates. |
| Volcano or town | Pacaya’s day outing and Acatenango’s overnight have distinct costs and demands. Specific risks include Fuego ejecta, ash, closures and the approach road. Antigua remains the alternative. | The 30 November daily bulletin link returned 404. The latest bulletin actually read was 29 November. Obtain current access, guide, route from the pickup point and weather before a climb. A 2026 entry price does not secure a 2027 permit. |
| Semuc Champey | All 19 planned slugs are retained. France strongly discourages secondary roads and reports robberies with bladed weapons at the site. Its advice changes both the approach and the park visit. Give the night to Antigua and visit the Capuchinas museum on an opening day. | No 2027 road, trail, swimming-area or park access is established. There is no referral to a Semuc tour or Lanquín hotel. |
| Petén | A Tikal foreign adult ordinary ticket is Q150. Sunrise or sunset adds Q100 and a guide. Use daylight flights for Flores; the night coach’s hours and its Zone 1 terminal both matter to readers following Canada’s advice. | Guide cost, airline and ground inventory, the pickup point at the Flores causeway and any protected day-ten connection. Separate-ticket travellers should add an airport night when the nine-night schedule cannot protect the connection. |
| Lake and festivals | The San Juan local notice dated April 2025 lists Q25 per passage. Holy Week runs from 21–28 March 2027. Both kite towns exhibit on 1 November; 21 December is Chichicastenango’s patronal feast. The ordinary Thursday/Sunday Panajachel market shuttle does not cover the Tuesday feast in 2027. | Boat departures, final fares, organiser programs, municipal routes, event tickets and holiday room rates. Historical climate reports and earlier festival offers do not establish 2027 bookings. |
| Rooms and meals | Four recommended bases each have three named lodgings. The 7-day route uses 3+3 nights. The 10-day route uses 3+3+1+2. Antigua's menu example is a pair of Q75 plates. | Exact room/date/tax terms, meals and transfers must be priced for the party. The separate trip-cost article models ten paid nights for two and labels price bases and exclusions. |

Sources, their dates, access limits and the decisions each one supports are recorded in the individual article JSON. The [writing brief](../guatemala-writing-brief.md) lists the principal official entry points.

### Images, maps and editorial review

The photo ledger contains 76 distinct Commons files, four per guide. Every original description, author and commercial licence was inspected, and each converted 800px image reviewed visually. There are 76 full-width 1200px WebPs at quality 75 and 76 responsive 800px versions. The source and perceptual-hash comparisons found no reused or near-identical photo across the edition and existing country ledgers. Licences are CC BY, CC BY-SA or CC0.

Both route maps use coordinates for the actual stops; their lines show order and mode. Atitlán's shoreline is absent from the shared base at this scale. Stops and the ferry leg are labelled. The writer's blind editorial reader scored the guidance against the editing rubric before handoff; the writer revised the guides in response. All articles and registry entries remain drafted. The reviewer assigns the independent fact-check date at a later stage.

### Writer checks

Tested article and asset commit `0c87976889945f5133a9a294af859929839e29a1`. The handoff commit adds this log. Branch diff against the merged main contains only Guatemala content, images, documentation and the Guatemala advisory row.

- 19 planned slugs, 19 drafted files and 19 drafted registry rows. The blind editorial read covered every guide; first-pass mean 7.93/10, final mean 8.63/10, final range 8.5–8.9. This is a writer-stage assessment. Independent precheck remains pending.
- The 19 articles contain 282 source references across 124 distinct URLs. Both ordinary edition lint and the URL pass ended with 0 errors, 0 warnings and 0 info. The URL pass separately reported four HTTP 406 responses, for Antigua Tours’ Finca Filadelfia page, OX’s two volcano pages and Guatemala Transportation’s timetable. The pages had been read during writing. Each affected article records the automated result. No source access restriction was bypassed.
- The individual article release checker reported one finding on each of the 19 drafts: missing `review.factCheckedOn`. The writer leaves that field for the independent reviewer. There were no other article-check findings.
- Generate and validate with `--origin https://latamvela.com` passed: 284 production pages, zero indexable, 103 existing published articles sitewide. Guatemala remained hidden, its English country hub carried `noindex,follow`, and no Guatemala draft article appeared in production output, navigation or search.
- Unit discovery ran 343 tests. The standard environment skipped one geometry test because Shapely was absent. A second run with the optional dependency in ignored scratch storage passed all 343, with zero skips.
- In the private reader check, the production country and article templates received the drafted articles in memory. Headless Chromium followed 19/19 country-hub links at both 390px and 1280px. Every page had a heading and noindex, the four photos decoded, every photo credit and article source link was present, both route maps rendered and no page overflowed horizontally. No publication or policy change was needed.
- Mid-range ten-night cost for two: Q20,960 ending in Flores with one domestic sector, or Q22,420 returning to GUA on a protected itinerary. Separate tickets require a return the previous day and an eleventh night: Q23,160 for two. International airfare is extra. The domestic fare basis is a 2026 operator trade benchmark; Iberia's separate April–May 2027 example has different dates and duration. Neither establishes a price or inventory for a bookable whole trip.

## Independent English precheck · 30 November 2026

PR #20 was an open draft from `codex/guatemala-english` to `main`. The independent review started from `ca7e165adf7c8b572559f7ad10bc2fea4f7218a6` (Git tree `7a885fc8475aef7090e7090245896d476fb0cfae`). Its 179-file diff comprised Guatemala content, images, two documents and the Guatemala addition to the shared official sources file. The country plan, registry and English files agreed on all 19 slugs. The amendments and sample record accompany this entry. The articles and registry remain drafted, the country is hidden and Claude’s acceptance is pending.

### Decisions that changed the draft

- **Semuc Champey.** Traced the capital route via CA-9 Norte, El Rancho and CA-14 to Cobán, the highlands route via Los Encuentros and Quiché, and a Flores service via Sayaxché. The approaches still use the secondary road via San Pedro Carchá and El Pajal to Lanquín, with another 12 km to the park. The US, Canada and France have different warnings for Zone 18 on the capital corridor. A departure town does not establish the streets a driver will use. France strongly discourages secondary roads and reports armed robberies at the site. Germany advises against isolated roads. UK guidance also matters on the Petén approach. The article retains the Antigua alternative. The nominal park hours and Q50 foreign entry do not establish access to the trails or pools on a future date. [INGUAT road network, table 13](https://biblioteca.inguat.gob.gt/library/images/a/a0/PDTM_COBAN_2020_2023.pdf) · [France](https://www.diplomatie.gouv.fr/fr/information-par-pays/guatemala/conseils-aux-voyageurs-securite) · [US](https://travel.state.gov/en/international-travel/travel-advisories/guatemala.html) · [Canada](https://travel.gc.ca/destinations/guatemala) · [Germany](https://www.auswaertiges-amt.de/de/service/laender/guatemala-node/guatemalasicherheit-221882) · [UK](https://www.gov.uk/foreign-travel-advice/guatemala/regional-risks)
- **Tikal.** Regular admission is Q150 for a foreign adult, with Q100 extra and a separately hired authorised guide for sunrise or sunset. Bring a valid passport and Form 63A2. Unused tickets have a 30-day window from purchase. A validated ticket is good for that day only. Distinguished going directly to a park hotel from visiting the archaeological site on two days. The same-day Flores return shuttle must be reserved at least 48 hours ahead. The 07:45 departure pairs with a 15:00 return departure. [Ministry FAQ](https://boletos.culturaguate.gob.gt/en/frequently-asked-questions/) · [Park hotel](https://junglelodgetikal.com/en/tikal-entrance-ticket-information/) · [Shuttle operator](https://adrenalinatours.com/product/shuttle-flores-to-tikal-peten/)
- **Flights and budget.** Recomputed all three tiers for two people. The ten-night route ending in Flores comes to Q17,840 / 20,960 / 21,990. Adding return travel to GUA gives domestic estimates of Q19,300 / 22,420 / 23,450. These figures cannot price a protected through-ticket. Separate tickets with an eleventh, airport night give Q19,970 / 23,160 / 24,290 before international airfare. Adding two illustrative EUR745 international tickets to the eleven-night version gives Q32,470 / 35,650 / 36,790. The airfare example is for different dates. The first-trip and ten-day guides now agree on when night nine can move to GUA. The airline must confirm the flights, baggage, connection protection and inventory for the actual dates.
- **Entry, safety and opening times.** Cross-checked five ordinary passports, the shared CA-4 allowance, the extension documents and the cash declaration. The IGM tariff lists USD25 to apply for a tourist extension. The central bank hosts Decree 15-2026, article 81. Corrected the wording on a child’s consent documents, the San Pedro La Laguna ID exception, Canada’s report on tourist-service providers and public health facilities, the tourist-assistance phone number and the scope of the German robbery advisory. The 29 November volcano bulletin names two areas where approaching, staying and camping were prohibited. The Capuchinas museum operator and association give different hours. Tuesday–Friday, 09:00–16:00 falls within both. Dos Lunas also publishes two late airport-pickup cutoffs. [IGM tariff](https://extranjeria.igm.gob.gt/index.php/tarifario) · [Entry regulation, art. 15](https://igm.gob.gt/images/attachtments/02.-ACUERDOS-DE-AUTORIDAD-MIGRATORIA-NACIONAL-001-2023002-2023.pdf) · [INSIVUMEH bulletin](https://insivumeh.gob.gt/wp-content/uploads/2026/11/BVD-2026-11-29.pdf) · [Museum operator](https://cnpag.com/museos/) · [Museum association](https://museosdeguatemala.org/museo/museo-de-capuchinas/)

### Independent measurement

The [sample record](../precheck/guatemala/english-samples.json) gives the integer seeds, algorithm, sampled IDs, source judgments, and ordered eligible IDs for the two evidence-ledger draws. The results below are the judgments on the versions drawn.

| Population and seed | Result |
|---|---|
| All 602 distinct extracted statements at the writer head, 2026113020 | 40 drawn. 19 directly supported facts, 5 derivations, 15 questions or advice, 1 unresolved. The shuttle page did not say a guide had to be booked separately for an ordinary-hours visit. |
| 372 statements initially marked supported at the writer head, 2026113021 | 40 drawn. 32 supported, 7 evidence or classification misses, 1 unresolved author attribution. Rechecked the classification and evidence across the original supported pool and corrected the attribution and short-code wording. |
| 384 statements marked supported after correction, 2026113022 | 40 drawn. 39 supported, 1 evidence-scope miss. Canada attributed staffing and supply shortages to public facilities. The health guide now follows that wording. The automated quotation finder located 33/40 on this draw. The independent judgment included the pages behind the other seven. |

Final extraction after that wording correction yielded 631 distinct statements. The local ledger has 383 supported, 219 editorial, and 29 without a direct whole-statement source, including independently recomputed multi-supplier budget estimates. The ledger format check reported zero problems and warnings on classification ratios. These categories are separate from the date-specific availability of rooms, flights, shuttles, events or park access.

### Images and checks for Claude

- Opened the 76 original Commons records and reviewed all 76 subjects and both sizes of each WebP. Author and commercial copyright terms matched for 20 CC BY, 54 CC BY-SA and two CC0 files. Checked 34,162 image pairs involving Guatemala against this edition and 412 earlier photos. Minimum 64-bit difference-hash distance was 11. Ten independently selected resized images matched their Commons references. To reproduce the image sample, sort Guatemala photo IDs by the SHA-256 hex digest of UTF-8 `Guatemala-photo-review-ca7e165-20261130|<id>` and take the first ten. Full-size widths were 1200 px, responsive widths 800 px. The conversion code specifies quality 75; the original encoder setting cannot be established from the encoded files alone.
- Added visible work titles to the 44 older CC licences. The recorded basis was a creator or import title for 32 and a Commons filename for the other 12, where a separate title was unavailable. Corrected the Antigua washbasins caption and the aircraft caption. The private English render showed 76 credits and all 44 added titles.
- **Facility permissions remain open for 11 photographs.** Four are taken at Tikal (`first-trip-guatemala-3`, `flores-and-tikal-1`, `flores-and-tikal-4`, `guatemala-10-days-1`). A further aerial view (`flores-and-tikal-3`) has a different capture-position question. `antigua-guatemala-2` shows work inside Santa Teresa. Airport photographs are `entry-guatemala-1`, `entry-guatemala-2`, `entry-guatemala-3`, `health-and-safety-guatemala-4` and `transport-guatemala-3`. The Commons records provide no individual facility authorisation. The local rules concern capture, and the application of those rules to reusing these existing images is unresolved. Check provenance and applicable terms or choose cleared replacements before photo acceptance. [MCD application and commercial provisions](https://mcd.gob.gt/wp-content/uploads/2022/04/solicitud-de-autorizacion-para-el-desarrolo-de-filmaciones.pdf) · [Antigua monument rules](https://cnpag.com/wp-content/uploads/2022/11/ReglamentoDeUsoTemporalDeMonumentos.pdf) · [Canada, photography](https://travel.gc.ca/destinations/guatemala#laws)
- Both itinerary maps rendered. The overnight counts are 3+3 and 3+3+1+2. The travel lines show sequence; returns that retrace a leg are not separately drawn. Individual GPS fixes, the final boat departure and specific pickup streets were not established. The production generator and validator returned 284 pages, zero indexable and 103 published articles across the site. The English Guatemala hub had `noindex,follow`, with no draft article in production or search. All 19 hub links, both maps and 304 source placements rendered in the private English check. The regional path remains `/latin-america/`; these guides contain no monthly regional link.
- Regular and URL edition lint reported zero errors and warnings. On the amended draft the URL pass separately returned four 406s (Antigua Tours, two OX pages, Guatemala Transportation), one 403 (INGUAT road plan) and one 522 (Smithsonian). The total OX prices of USD59/119 were not independently reproduced. The SAT declaration, live 2027 availability, date-specific road and trail access, and exact village boat fares remain open. All 343 unit tests passed with the optional geometry dependency. Individual article checks flagged only the unset reviewer-owned fact-check date on each of the 19 drafts.

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.

## 2026-12-01 Translation

The translation branch is `codex/guatemala-translation`, draft [PR #51](https://github.com/YukiIkemori/latamvela/pull/51). The English source was checked out from `origin/main` at `dd507ca6f0fbed973b6fcee9f702cf3e5c00f1f0`, after [English review #28](https://github.com/YukiIkemori/latamvela/pull/28) merged at `a6f4b95856a37b4e0bb870855295ce52098d612e`.

The scope is 19 guides and one country hub per language, covering 1,806 English text fields per language. The working status is `translated`. The best-time, festivals and food guides have no English keyword list. Their translated overlays include three guide-specific search terms, as required by the translation checker. The private preview uses the ordinary hub and article templates with translated overlays enabled in memory. The normal production build uses the existing release settings.

Translation and language-by-language verification are in progress.

## 2026-11-30 Translation completed for review (Claude)

Codex ran out of quota with 33 overlays missing, so Claude finished the translation on the same branch
(`codex/guatemala-translation`, draft PR #51). English source unchanged (`a6f4b95`, PR #28). Statuses stay
`translated`; the independent review is still to come.

- **New translations (translator stamp "Claude"), 4,412 strings in 33 overlays:** sv, da, no
  (guatemala-10-days, guatemala-7-days, guatemala-trip-cost, where-to-stay-guatemala); fi, ro
  (volcano-hikes-near-antigua, where-to-stay-guatemala); pl (the four plus volcano-hikes); cs, hu (the
  five plus antigua-guatemala). Terms and place names follow the existing overlays of each language.
- **Independent fidelity read of the new overlays** (fresh readers, not the translators):

| Lang | Strings read | Real errors fixed | Booking-critical |
| --- | ---: | ---: | ---: |
| sv | 560 | 7 | 0 |
| da | 576 | 5 | 0 |
| no | 563 | 8 | 0 |
| fi | 224 | 5 | 0 |
| pl | 730 | 17 | 0 |
| cs | ~817 | 21 | 1 |
| hu | 765 | 26 | 7 |
| ro | 262 | 2 | 0 |

  Booking-critical examples: hu "USD 20 a seat" read as "in some places"; hu France "advises against
  travel without a compelling reason" read as "opposes travel for no reason" (fixed in 7 hu guides); hu
  "six waters at GTQ 15" read as a total; hu "standard double" and "a two-bed room" made ambiguous; cs
  "a daytime airport transfer" given a direction.
- **Codex overlays, mechanical fixes:** 41 `translation_check` errors in fi, pl, cs, hu and ro (currency
  codes, missing numbers, descriptions over 170 characters, titles over 80) fixed in 31 strings.
  Edition-wide name consistency: no "Atitlánsjøen" and "Guatemala by"; pl "Międzynarodowe lotnisko La
  Aurora"; sv "resemedicinsk mottagning"; cs "hlavní město Guatemaly", "Antigua Guatemala"; cs CDC
  verb agreement. The Codex overlays were not re-read in full.
- **Checks now:** `translation_check.py` 0 errors in all 14 languages (19 overlays each).
  `translation_numbers.py` applied (it skips "Q1,560"-style prices, which were converted by hand to each
  language's style). `translation_qa.py`: 1 short string (cs first-trip `faqs[2].q`, complete); register
  candidates are false positives or plural address to a group or driver in Codex's sv/no overlays (sv
  "ni" 21, no "dere" 33), left for the reviewer. Build and validate with origin pass.
- **For the reviewer:** the English "The Antigua menu at Restaurante del Arco serves two"
  (guatemala-7-days `food[2].whereToLook`) is read as "two pieces" in de, fr, hu and as "a portion for two"
  in cs; the English owner should say which is meant. Sentences misread in at least one language: "a
  weaving visit across Lake Atitlán", "a zone 13 hotel for the flight home", "Give up Sunday's market for
  a morning road transfer" (direction added), "after the transfer" (made a return), "at or near the park
  entrance the afternoon before", "Canada … with avoid-non-essential-travel advice, airport pickups, night
  boating…" (the list after "advice" pulled under "avoid"), "For a hotel pickup".

## 2026-11-30 Translation review (stage `translation-reviewed`)

**Status: all 14 languages `reviewed`** (19 guide overlays each; `reviewedAt` 2026-11-30). Thirteen were merged in PR #55 (`ebfe796`); Finnish followed after a fourth review (below). `liveLanguages` stays `["en"]`, so the translated pages are built noindex until Yuki adds a language. Reviewer: a separate Claude thread that neither translated nor fixed any of these overlays before.

**Exception to "the reviewer is not the translator" (Yuki, 2026-11-30):** Codex ran out of quota, so another Claude session translated 33 overlays (sv, da, no: 10-days, 7-days, trip-cost, where-to-stay; fi, ro: volcano-hikes, where-to-stay; pl: those five; cs, hu: those six plus antigua-guatemala; stamp `translator: "Claude"`). Yuki asked for a separate, fresh Claude session to review them in place of a different agent. To compensate, those 33 overlays were read word by word in every full pass and reported separately, and the residual samples covered every long string (120+ characters) of them, not a random subset; Hungarian got split workers in every round.

**Method:** mechanical checks (`translation_check.py` 0 errors in every language; `translation_qa.py` register candidates read inside the full passes) -> full fidelity review of every string, one fresh worker per language (cs and hu split into Codex and Claude files), with the misreading lists from Peru, Brazil and Colombia -> a second full review by new workers with every misreading found in round 1 (Colombia showed one pass is never enough) -> one fresh sampler per language: 150 long strings (seed `2611`, strict counting: every meaning edit counts), all long strings of the Claude overlays (seed `2612`, same rule, acceptance 3% and at most 1 booking-critical), and a sweep of all 362 short fields (titles, descriptions, searchIntent, answers, FAQ questions, keywords, section titles, country.json). Czech, Norwegian and Finnish failed seed 2611 narrowly (6/150, no booking errors) and got a third full review by new workers and a new sample (seed `3733`; no Claude rows seed `3734`). Czech and Norwegian passed; Finnish failed again (6/150, 0 booking-critical: "disrupted" made "blocked", "lake rooms" made lakefront, "Price" made "Compare", a second name for the Godínez bypass, "For lunch" and "best reason" dropped; all fixed). By the skill a language that fails after its full review is reported, not resampled again, so Finnish was held at `translated` and reported. With the coordinator's go-ahead under Yuki's standing rule, a fourth full review by a new worker fixed 18 more strings (0 booking-critical: France's "advises against" and "discourages" levels made distinct, "tourist assistance" no longer read as tourist information, comparatives restored) and a fresh sample (seed `4844`) found 0/150. Finnish is now `reviewed`.

| Lang | Round 1 fixes (booking) | Round 2 fixes (booking) | Sample 2611 | Claude rows (sample) | Short fields | Round 3 / resample | Result |
| --- | ---: | ---: | --- | --- | ---: | --- | --- |
| de | 52 (10) | 73 (27) | 3 (0) | – | 2 | – | pass |
| fr | 32 (5) | 113 (10)¹ | 2 (0) | – | 7 | – | pass |
| it | 60 (9) | 44 (9) | 5 (0) | – | 2 | – | pass (at limit) |
| es | 23 (5) | 65 (13) | 4 (0) | – | 2 | – | pass |
| sv | 34 (11) | 38 (6) | 1 (0) | 0/109 | 2 | – | pass |
| nl | 46 (17) | 22 (6) | 1 (0) | – | 2 | – | pass |
| da | 30 (3) | 58 (12) | 2 (0) | 1/109 | 0 | – | pass |
| no | 30 (14) | 30 (2) | 6 (0) fail | 5/109 fail² | 2 | 8 (0); 3733: 1 (0), Claude 0/109 | pass |
| fi | 61 (12) | 25 (3) | 6 (0) fail³ | 1/38 | 5 | 22 (2); 3733: 6 (0) fail; 4th review 18 (0); 4844: 0 (0) | pass |
| pl | 12 (2) | 57 (7) | 3 (0) | 1/126 | 1 | – | pass |
| pt | 36 (14) | 31 (5) | 1 (0) | – | 1 | – | pass |
| cs | 32 (6) | 24 (7) | 6 (0) fail⁴ | 1/139 | 2 | 10 (0) Codex files; 3733: 1 (0) | pass |
| hu | 55 (6) | 63 (3) | 4 (0) | 3/139 | 9 | – | pass |
| ro | 30 (9) | 34 (2) | 0 (0) | 0/38 | 4 | – | pass |

¹ 54 meaning/grammar fixes plus 59 strings where the city was a bare "Guatemala" (readable as the country), now "Guatemala Ciudad". ² Four of the five were one term ("oppsøke", seek out, for "approach"), fixed everywhere. ³ 4 counted plus "lake boats" shortened to "boats" in the trip-cost description and searchIntent, counted under the strict rule. ⁴ The health description and searchIntent are one text, counted twice.

**Claude-translated overlays:** fixes in them were 67 in round 1, 109 in round 2 (hu 35, pl 23, da 19, sv 13, no 10, cs 5, fi 3, ro 1) and 2 in round 3; after that every long string of them was re-read in the samples (hu 3/139, cs 1/139, pl 1/126, da 1/109, sv 0/109, no 0/109 after round 3, fi 1/38, ro 0/38; no booking-critical error) and 1 short-field error (hu). Hungarian was the weakest language, as the translator's own read predicted.

**Recurring misreadings (check these in the next country):** "before drinks / payment charges / park admission / an airport night / international airfare / delays / taxes" = excluding, rendered as a time (most languages); "airport night", "Guatemala City airport 1 night", "Guatemala City works as an airport stop" rendered as a night inside the airport or as an added overnight; "Give the hotel the check-in deadline" read as the hotel check-in (it is the flight's); "book accommodation at or near the park entrance the afternoon before" with the time put on the booking; directions added to "For a hotel pickup", "For La Aurora, book … airport pickup", "shared airport shuttles", "The lake is a separate road journey from GUA"; "Depart on day ten", "a daylight return", "the return pickup", "The return to Antigua costs USD 40" (a round trip ending in Antigua) read as going home or the return leg only; "drop-off" as a departure or goods delivery; obligations softened or hardened ("Germany says to declare from USD 10,000", "France says to climb only with an official guide", "France calls for life jackets / vigilance", CDC "lists … as required"); "advises against" as "opposes" (hu "ellenzi", 17 times); CDC "reports no transmission" as "does not mention"; "The Antigua menu … serves two" as two pieces; "six waters at GTQ 15" without "each"; the Canada source list with airport pickups and night boating pulled under "avoid"; "The printed tentative date can change" made something the reader does; "Separate the park ticket, supplement and guide" as "book separately"; "Guatemala's travel advisories" as advisories issued by Guatemala; one name per thing (Godínez bypass, garden room, Mundo Maya airport, ministry names); compressed descriptions dropping "Guatemala", "best", "real", "lake", "airport", "park", "Holy Week", "farmer-led", "Match the date", "compare". Country.json descriptions over 170 characters in eight languages (the checker does not test them): all now 170 or less.

Cross-language checks by the reviewer: "Will the mirador definitely be open" (sv, da had "always"), "Germany reports an increase in robberies" (where-to-stay, all 14 now say increase), Portuguese tu-forms (none: Guatemala pt uses você forms throughout). The English was not changed. Open for the English owner (from the translation log): "The Antigua menu at Restaurante del Arco serves two" is ambiguous; it is translated as a portion for two people in every language.


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/guatemala/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-guatemala | 999 | 2,444 | 9 | 6 | 23 | 8.0 |
| first-trip-guatemala | 960 | 2,359 | 8 | 6 | 43 | 8.0 |
| guatemala-trip-cost | 1,946 | 2,342 | 8 | 5 | 44 | 8.5 |
| where-to-stay-guatemala | 1,176 | 2,532 | 8 | 6 | 52 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/guatemala/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| antigua-guatemala | 796 | 2,323 | 8 | 6 | 33 | 7.5 |
| chichicastenango | 654 | 1,893 | 8 | 6 | 11 | 7.0 |
| flores-and-tikal | 956 | 2,560 | 8 | 6 | 37 | 7.8 |
| lake-atitlan | 723 | 2,392 | 8 | 6 | 36 | 8.0 |
| semuc-champey | 850 | 1,930 | 7 | 6 | 26 | 7.0 |
| volcano-hikes-near-antigua | 990 | 1,972 | 8 | 6 | 20 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): Tikal gate about 20 km; new Chichicastenango and Lanquín bases; ATITRANS zones; Pacaya trail; market hours; no hotel names in first-trip (where-to-stay, first-trip).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/guatemala/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-guatemala | 703 | 2,226 | 8 | 6 | 33 | 8.0 |
| festivals-and-events-guatemala | 706 | 2,076 | 7 | 6 | 31 | 7.5 |
| food-guatemala | 685 | 2,009 | 8 | 6 | 23 | 7.8 |
| guatemala-10-days | 2,068 | 3,580 | 12 | 6 | 56 | 8.3 |
| guatemala-7-days | 1,453 | 3,162 | 12 | 6 | 47 | 8.0 |
| health-and-safety-guatemala | 1,281 | 2,525 | 9 | 6 | 23 | 7.5 |
| money-guatemala | 779 | 2,108 | 8 | 6 | 27 | 7.2 |
| solo-female-travel-guatemala | 967 | 2,224 | 8 | 6 | 27 | 7.0 |
| transport-guatemala | 969 | 2,438 | 8 | 6 | 26 | 7.7 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): trip-cost all-in for the Tuesday start, with the Chichicastenango market lunch out of the totals (no local price): ten days GTQ 6,530 / 9,470 / 15,350 a person, seven days 3,950 / 6,460 / 11,000 (trip-cost, first-trip); the week ends with an evening flight, night 6 by the airport for an earlier one (first-trip, where-to-stay); malaria only in Petén (first-trip); Antigua menu prices re-read (antigua-guatemala, volcano-hikes-near-antigua); airport-Panajachel by ATITRANS shuttle via Antigua from USD 35 (lake-atitlan, where-to-stay).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check guatemala cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 2/0. The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

3 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

6 Hungarian overlays of the current English (antigua-guatemala, first-trip-guatemala, guatemala-10-days, money-guatemala, volcano-hikes-near-antigua, where-to-stay-guatemala) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: antigua-guatemala, first-trip-guatemala, where-to-stay-guatemala.

## Family, day-trip and SIM/eSIM guides · 8 December 2026 (stage `published`)

Four new guides, published in all 15 languages in one PR: `family-guatemala`, `day-trips-from-antigua`,
`day-trips-from-lake-atitlan`, `connectivity-guatemala` (Yuki's handover of 7 December, LatamVela item 4).
Flores day trips stay in `flores-and-tikal` (Tikal and Yaxhá are its subject).

- **Stay22:** family and day-trip guides carry `hotelBases` copied from `where-to-stay-guatemala` (same named
  hotels: Antigua, Panajachel, San Pedro La Laguna, Chichicastenango, Flores island); the SIM guide gets the
  generated first-nights box (`connectivity-` added to `FIRST_NIGHTS_RE`, shared rule for all eleven countries).
- **English:** one writer per guide; one blind score each (family 7, Antigua 8, lake 7.5, SIM 7). The score lists
  were the contract: an independent reviewer fact-checked every guide (about 300 claims, 5 wrong or unsupported
  facts fixed, exchange rate unified to Banguat GTQ 7.64909 of 1 December) and fixed the lists in two rounds; a
  fresh checker closed them by checklist (every booking-critical item fixed or stated as a plain gap). No re-score.
- **Open (no official page readable):** Tigo prepaid packs (tigo.com.gt behind Cloudflare), which foreign cards
  Claro's international top-up takes, a newer official Iximché fee than the 2022 list / 2023 AGN note, Sololá
  market days (hotel directory only), Panajachel–Xela journey time, Fuentes Georginas fee.
- **Translations (Claude Sonnet, one worker per language):** full fidelity read by a second worker per language,
  then an acceptance sample by a third (150 long strings + 30 short items, seeds 92201–92214): 13 languages passed
  first time (0–1 serious); Norwegian failed (5: "often crash" as breakdowns, "over 7 days" validity, the Fuego
  ridge clause), was read again in full and passed on seed 92218. Cross-language fixes: "book by the day before"
  (= at the latest), plan validity "over N days", the San Juan Bautista operator's boats, the Fuego-ridge clause.

## Seven-day highland budget · 12 December 2026 · draft for main

Branch `fix/guatemala-facts-dec12`, based on `64ebef86`. The change covers only the existing
`guatemala-7-days` guide, its 14 overlays and Guatemala's budget records. The seven-day totals in
`guatemala-trip-cost` and `first-trip-guatemala` agree with the reconstruction and stay unchanged.
No publication settings or route changes.

### Reconstructed model

Two foreign adults share a room from Tuesday to Monday. Antigua has three weeknights. Panajachel has
Friday and Saturday at weekend rates and Sunday at the weeknight rate. The model ends with breakfast
on day 7 and the ride to the airport for an evening flight. International flights and the market lunch
are extra. There is no substitution of a Panajachel menu price for lunch in Chichicastenango.

The earlier working ledger is missing. These are reproducible examples using the named menus and the
guide's dated rates. The exact mix of dishes and drinks in the earlier calculation cannot be recovered.
Let **r = 7.64909 GTQ per USD**. All amounts below are GTQ for two, before rounding.

| Item | Budget | Mid-range | Comfort |
|---|---:|---:|---:|
| Rooms | 2302.37609 | 4573.74146 | 11335.95138 |
| Meals and drinks | 2346 | 3640 | 5596 |
| Road transport | 1575.71254 | 1575.71254 | 1721.04525 |
| Sights, tours and boats | 942.45450 | 2151.01072 | 2151.01072 |
| Two data plans | 229.47270 | 229.47270 | 229.47270 |
| 10% on everything except rooms | 509.363974 | 759.619596 | 969.752867 |
| Total | 7905.379804 | 12929.557016 | 22003.232917 |
| Per person | 3952.689902 | 6464.778508 | 11001.6164585 |
| Rounded total for two | 7910 | 12930 | 22000 |
| Rounded per person | 3950 | 6460 | 11000 |

Calculate each subtotal, the party total and the per-person share from unrounded values. Round only for
display to the nearest GTQ 10 or GBP 10. For example, half of the mid-range estimate is 6464.778508.
Doubling the rounded 6460 gives 12920, while the estimate for two rounds to 12930. The same issue affects
the budget total. At the published 1 December 2026 cross rate (r × 1.0907 / 0.83543 GTQ per GBP), the three
estimates are GBP 790 / 1290 / 2200 for two, GBP 400 / 650 / 1100 each.

### Rates and sources

The following operating and menu pages were read on 12 December 2026. Undated prices apply to this
example as displayed, with no guarantee for future dates. Original rate dates remain on the source records.

- Rooms use (3 × 42 + 2 × 57 + 61) × r, 3 × 520 + (2 × 151 + 92) × r,
  and (3 × 306 + 2 × 202 + 160) × r. [Las Marías](https://hotellasmariasantigua.com/es/precios-y-tarifas/)
  lists GTQ 520 per standard double with taxes and breakfast. The remaining hotel inputs are the
  2 and 5 December KAYAK averages in `guatemala-trip-cost` (Don Valentino, Casa Santo Domingo, Utz Jay,
  Regis and Porta), retained as dated examples. The [Banco de Guatemala](https://www.banguat.gob.gt/tipo_cambio)
  page displayed a later rate. The 1 December historical query and ECB CSVs could not be replayed.
  The ledger retains the original 1 December rates read on 2 December.
- [Guatemala Transportation](https://www.guatemalatransportation.com/shuttle-schedule/) and
  [ATITRANS](https://www.atitrans.net/shuttle/panajachel/to-guatemala-city-pgc/) give USD 18 airport–Antigua,
  20 Antigua–Panajachel, 30 return to the market and from 35 to the airport, per person. Comfort replaces
  only the first 2 × 18 with [GuateTur](https://guatetur.com/traslados/) from USD 55 per car for 1–4.
- Each adult pays GTQ 40 at [Las Capuchinas](https://museosdeguatemala.org/museo/museo-de-capuchinas/)
  at the ordinary foreign visitor rate, GTQ 90 at [the reserve](https://www.atitlanreserva.com/en/atracciones),
  GTQ 25 twice for [boat passages](https://www.sanjuanlalaguna.com.gt/en/articles/recommendations-and-information-for-transportation-to-san-juan-via-the-lake)
  (4 April 2025 notice) and GTQ 100 park admission at Pacaya. Budget adds
  [Pacaya Tours](https://pacayatours.com/product/pacaya-group-tour-from-antigua-guatemala/) from USD 25.
  Mid-range and comfort add [OX](https://oxexpeditions.com/tour-category/pacaya-volcano/) USD 59
  ([USD 29 deposit](https://oxexpeditions.com/tours/pacaya-volcano-hike-day-trip/)) and
  [De La Gente](https://www.dlgcoffee.org/coffee-tour) USD 45 each for two adults. Each person gets a
  [Nomad](https://www.nomadesim.com/guatemala-eSIM) 3 GB plan valid for 30 days at USD 15.
- Meals per person in GTQ use [Del Arco](https://www.restaurantedelarcoantigua.com/ordenaenlinea),
  [ITZAM](https://www.itzam.com.gt/es/fullmenu) and [Atitlán Rest y Café](https://www.atitlanrestaurantes.com/carta/restaurante/).
  Count three lunches and dinners in Antigua and three breakfasts there (included at Las Marías),
  then three breakfasts, two lunches and three dinners at the lake. These are price examples for the meals,
  using the same dishes as the cost guide.
  - Budget 1173 = 3 × (39 oats + 12 coffee + 45 enchiladas + 12 water + 69 estofado + 19 lemonade)
    + 3 × (50 eggs + 80 chicken sandwich + 15 water) + 2 × (60 soup + 15 water).
  - Mid-range 1820 = 3 × (75 pepián + 135 churrasquito + 35 herbal drink) + 2 × 19 lemonade + 12 coffee
    + 3 × (70 eggs with sausage + 125 mojarra + 30 orangeade + 30 lemonade) + 2 × (100 burger + 35 mint lemonade).
  - Comfort 2798 = 3 × (85 huevos montados + 12 coffee + 75 jocón + 29 Gallo + 165 pork tamal + 90 cocktail)
    + 3 × (105 special breakfast + 170 tenderloin + 40 orangeade + 35 mint lemonade)
    + 2 × (140 fish ceviche + 30 lemonade) + 40 fruit drink.

### Checks

Seven stable IDs per language (three budget paragraphs including the table and two source label/description
pairs). An independent reader compared all 98 translations, found no booking-critical errors and
recalculated all 360 numeric table cells across 15 languages. This was a complete review of the changed
strings. The existing publication status and original publication history remain intact.

- `translation_numbers.py` suggested no edits in the guide. `translation_check.py guatemala` had zero errors
  over 322 overlays. Reviewed the changed strings for international airfare, the park fee, round trips,
  per-car and per-person pricing, and independent rounding. No short, language or duplicate findings
  on changed strings. Danish and Hungarian register matches were false positives.
- Article check OK. Edition lint had no errors and five existing SuperPack spelling warnings in the
  connectivity guide. The claims check passed with its existing high share of editorial statements.
- Production-origin generation and PR-mode validation passed for 4,276 pages, 4,156 indexable.
  All 15 local country hubs led to the itinerary and the cost guide in headless Chromium. The table
  matched the cost guide and the page fit 390 px and 1280 px widths. No live deployment.
