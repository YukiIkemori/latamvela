# Costa Rica edition log

## Translation draft · 30 November 2026

Branch `codex/costa-rica-translation`. Source English commit `1574c009ddc253a16e8b6fd50ebd6ddf18f4e98f`. Compared all 20 English articles with main at `dd507ca6f0fbed973b6fcee9f702cf3e5c00f1f0`. Each language contains 20 translated article overlays and a country hub. The drafts use the stable-ID source packets. The normal site build retains its English-only publication controls. Local reader previews exercised the production overlay merge and renderer for every article and hub. The English data supplies any costSummary.

The cross-language checks cover CRC and foreign-currency comparisons, the nationality of the passport holder, departure country, destination, regional advisory scope, and per-person and shared prices.

The seven- and ten-day itineraries have six and nine nights respectively. The ten-night cost example prices two consecutive stays for a couple. In the first-trip guide, ‘both coasts’ occurs in a comparison between Tortuguero and the southern Caribbean around Puerto Viejo/Cahuita. Read it as the two Caribbean coastal areas discussed there. The quoted malaria advice is geographic. The English original was left for the independent reviewer. Four guides without source keywords received search terms based on the localised text.

The normal build and validator passed (420 pages; 244 indexable). All 20 English guide URLs were present, and the 280 translated guides were absent from the normal build and sitemaps. All 294 translated guide and hub previews rendered. Final corrections restored the full scope of crime advice in French and German, and clarified in Danish, Norwegian and Romanian that the booked visit must fall on a park opening day.

The structural checker and number-format patch check ran separately for every language. Structural warnings include lexical negation or number-expression candidates. Register and language detections are reported as candidates. Independent review and publication decisions remain pending.

| Language | Guides | Errors | Structural warnings | Number patches | Short | Register candidates | Other-language candidates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 20 | 0 | 7 | 0 | 0 | 0 | 0 |
| fr | 20 | 0 | 11 | 0 | 0 | 0 | 0 |
| it | 20 | 0 | 36 | 0 | 0 | 0 | 0 |
| es | 20 | 0 | 37 | 0 | 0 | 22 | 0 |
| sv | 20 | 0 | 28 | 0 | 0 | 0 | 0 |
| nl | 20 | 0 | 22 | 0 | 0 | 0 | 2 |
| da | 20 | 0 | 13 | 0 | 0 | 39 | 0 |
| no | 20 | 0 | 30 | 0 | 0 | 0 | 0 |
| fi | 20 | 0 | 33 | 0 | 0 | 0 | 0 |
| pl | 20 | 0 | 24 | 0 | 0 | 1 | 0 |
| pt | 20 | 0 | 34 | 0 | 0 | 0 | 0 |
| cs | 20 | 0 | 37 | 0 | 0 | 0 | 0 |
| hu | 20 | 0 | 12 | 0 | 0 | 136 | 0 |
| ro | 20 | 0 | 18 | 0 | 0 | 0 | 1 |

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 20 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `7a90767`. Merged in [PR #27](https://github.com/YukiIkemori/latamvela/pull/27) as `9d45a45` (9d45a45ab39769d0cec5c3e40f8dc7afc7059e5e); translation starts from it.

**Measurement** ([audit](../precheck/costa-rica/audit.md)): recheck sample 37/40 agree, 1 minor miss fixed, 2 blocked (travel.state.gov). Every sentence was then checked in four packets and a cross-guide sweep: 97 string fixes. Ledger 710 claims, 0 problems.

**Fixes:** San José risk areas (Canada, France, Germany), CDC malaria for Alajuela and Limón, bus terminal and on-board thefts, small-boat safety and life jackets, rip currents and few lifeguards, accredited-guide advice for self-guided walks, Manuel Antonio/Quepos and Puerto Viejo warnings, Manuel Antonio hours, sale rates labelled, US-only claims re-sourced, Zapote fair unconfirmed, Corcovado floods and Puerto Jiménez access, Route 142 directions.

**Open items:** travel.state.gov, sjoairport.com (orange-taxi line rests on Canada and the UK) and the ARESEP route-fare pages (script-rendered) could not be read; SANSA's Tortuguero flight time; Bajo del Tigre 2027 rates; exact Sierpe boarding point; how the 125009P1 canoe is powered (resellers disagree); the Gold Museum's further maintenance days in Nov–Dec 2026.

## English writing · 30 November 2026

Stage `english-drafted` on `codex/costa-rica-english`. The tested content commit is `16ba14ff2ed11fd953b421d59dcc0fe24316f0b6`. The following handoff commit updates this log. The checkout started from `034a717bf46c9013d905e81113e5d1f22441a5ce`. After the setup checkpoint, normal merge `8f7b8ce4cebb03906e7a0ff542e6412811256737` brought in main at `ac1bb50f453271e82948bf0cbf3bc3a05a42ad21` (PR #17). No regional monthly links occur in this edition.

All 20 planned slugs are drafted, with 11 planning guides, 7 destinations and 2 itineraries. The country is hidden. The five national advisories were readable and the plan required no replacement. The seven- and ten-day itineraries have six and nine nights respectively. The separate ten-night cost guide uses five nights in La Fortuna and five in Santa Elena. [Writing brief and primary sources](../costa-rica-writing-brief.md) · [Country plan](../costa-rica-plan.md)

### Writing-stage checks

- The production-origin generate and validate commands passed with 284 pages, zero indexable pages, 103 previously published articles elsewhere, and zero translations. The English country placeholder carries `noindex,follow`; the normal build emits zero Costa Rica article paths.
- Unit discovery ran 343 tests (342 passed, one skipped).
- All 20 individual `article_check` invocations returned exit 1 solely for missing `review.factCheckedOn`. The independent reviewer owns this field. File, link-target, photo, schema and other article checks reported no additional errors.
- `edition_lint costa-rica --urls` reported 20 articles: 0 errors, 0 warnings, 1 info. The advisory attribution in the Cahuita guide identifies which authority gives the disputed entrance information. The URL probe reported 7 non-2xx results, listed below. Source-specific notes identify the writing-time reads.
- In a local Chromium preview the ordinary country-hub link opened each draft through the site's English article renderer at 390 and 1280 px. The noindex tag, answer, working hero, four credits, source URLs, table rendering and page width were checked for every guide. Both maps were also drawn with the existing English, Polish and German map keys and inspected at both widths. This used in-memory draft records and created no language overlays.
- The photo ledger has 80 distinct originals (four per guide) checked against the source credit, location, commercial licence and the existing 412-photo collection. All 160 output WebPs decoded at their specified widths.
- 277 dated source cards refer to 164 distinct URLs. Full independent factual precheck and acceptance are pending.

### Editorial first read and changes

One editor read all 20 guides and checked the revisions against the initial findings. The scores below are from the first read. No new score was assigned after repairs.

| Guide | First score / 10 | Change checked or limitation |
|---|---:|---|
| [first-trip-costa-rica](../../content/costa-rica/en/first-trip-costa-rica.json) | 8 | Added the four-hour return from Monteverde and the early-flight change of base. |
| [entry-costa-rica](../../content/costa-rica/en/entry-costa-rica.json) | 8.5 | Distinguished the stay granted from the passport rules, the onward ticket, the funds test and US$29 air departure tax. |
| [transport-costa-rica](../../content/costa-rica/en/transport-costa-rica.json) | 8 | Added the bus connection to La Pavona and separated the regulated boat fare from the example sold by Smith. |
| [best-time-costa-rica](../../content/costa-rica/en/best-time-costa-rica.json) | 8.5 | Added the first turtle booking and kept station periods and species-specific seasons visible. |
| [where-to-stay-costa-rica](../../content/costa-rica/en/where-to-stay-costa-rica.json) | 7.5 | Six bases and 18 named properties. 9 hotel entries include a numeric room rate; every base has an example. |
| [festivals-and-events-costa-rica](../../content/costa-rica/en/festivals-and-events-costa-rica.json) | 8.5 | Separated the Palmares horse-rider reporting time, public programme and spectator tickets. |
| [food-costa-rica](../../content/costa-rica/en/food-costa-rica.json) | 8.5 | Named a patí maker in Playa Negra and kept restaurant extras distinct from menu subtotals. |
| [money-costa-rica](../../content/costa-rica/en/money-costa-rica.json) | 8 | Added an actual park card payment and distinguished fees from currency conversion. |
| [health-and-safety-costa-rica](../../content/costa-rica/en/health-and-safety-costa-rica.json) | 8 | Moved the coastal advice to the booking it affects and added the clinic and medication decisions. |
| [solo-female-travel-costa-rica](../../content/costa-rica/en/solo-female-travel-costa-rica.json) | 8 | Matched a group night walk with its minimum party size and a daytime alternative. |
| [costa-rica-trip-cost](../../content/costa-rica/en/costa-rica-trip-cost.json) | 8 | Three rounded ten-night budgets, a worked day for two and an unmatched spring airfare kept separate. |
| [san-jose](../../content/costa-rica/en/san-jose.json) | 8.5 | Separated museum price channels, added the airport distance and qualified the Monday theatre visit. |
| [la-fortuna-and-arenal](../../content/costa-rica/en/la-fortuna-and-arenal.json) | 8 | Qualified and calculated park VAT. Separated public trails, private bridges and hot springs. |
| [monteverde](../../content/costa-rica/en/monteverde.json) | 8.5 | Added the live daytime booking route and the time-limited walk tariff and minimum group. |
| [manuel-antonio](../../content/costa-rica/en/manuel-antonio.json) | 8 | Gave the Tuesday closure, regulated local bus fare and the final walk to the entrance. |
| [corcovado-and-drake-bay](../../content/costa-rica/en/corcovado-and-drake-bay.json) | 7.5 | Added the Sirena day-trip starting price and inclusions. Selected the brighter station photograph. |
| [tortuguero](../../content/costa-rica/en/tortuguero.json) | 8 | Aligned turtle months with the park brochure; distinguished access fares, canals and nesting walks. |
| [puerto-viejo-and-cahuita](../../content/costa-rica/en/puerto-viejo-and-cahuita.json) | 8.5 | Specified both coach fares, the different park entrances and the geographical scope of the advice. |
| [costa-rica-7-days](../../content/costa-rica/en/costa-rica-7-days.json) | 8 | Six nights and SJO on day seven. The documented portion for two comes to US$381.90. |
| [costa-rica-10-days](../../content/costa-rica/en/costa-rica-10-days.json) | 8 | Nine nights and SJO on day ten. The US$977.98 subtotal for two includes three coastal nights. |

### Items for independent review

- Booking dates matter for the direct flight fare, rooms, transfers and live park inventory. The ten-night ground budget uses locally sourced rates and menus. Its December air fare for two remains unquoted. The £657 London comparison is for a separate 23-night spring trip. Of the 18 hotels in the stay guide, 9 still require a date-specific room quote; named rate floors and seasonal tariffs are not held inventory.
- Confirm individual passport or residence-document exceptions, the exact stay granted and yellow-fever evidence for the traveller’s route. Check new government travel advice before fixing a remote arrival or water activity.
- Verify Cahuita hours and the final Puerto Vargas charge at the applicable gate. The ICT guide gives US$5 plus VAT for a foreign nonresident; the Playa Blanca contribution is voluntary. The main SINAC information pages for several parks returned 503 or timed out. The readable sales site, conservation offices, government regulations and official tourism material support the narrower details used.
- Recheck 2027 Santa Elena and Bajo del Tigre rates, the Monteverde daytime date-specific ticket and the Sierpe meeting point/boat terms for the booked provider. Tour product identifiers do not establish availability or a checkout price.
- The Zapote and Limón programmes for 2027, Palmares spectator tickets, exact theatre Monday access and the relationship between the Gold Museum's visitor-page and checkout figures remain open. Hotel and flight prices quoted for other seasons do not fill these gaps.
- The two itinerary route maps are included. The shared area-map validator requires a published guide for planning-page regional maps. Revisit these maps with the publisher when guide status permits them.

### Source-link probe

- HTTP 406 · <https://acmcr.org/en/rates-and-reservations/>
- HTTP 406 · <https://fincaparaisocr.com/costa-rican-cheese/>
- HTTP 406 · <https://mepe.co.cr/>
- HTTP 406 · <https://mepe.co.cr/HorarioS_C.html>
- HTTP 406 · <https://mepe.co.cr/HorarioS_P.html>
- HTTP 406 · <https://mepe.co.cr/TerminalSJ.html>
- HTTP 406 · <https://presidencia.gobiernocarlosalvarado.cr/comunicados/2022/02/presidente-alvarado-anuncia-eliminacion-de-la-restriccion-sanitaria-vehicular-a-partir-del-7-de-marzo/>

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.

## 2026-11-30 Translation review (Claude)

**Status: all 14 languages `reviewed`** (20 guide overlays each; `reviewedAt` 2026-11-30). `liveLanguages` stays `["en"]`, so the translated pages are built noindex until Yuki adds a language. Translator: ChatGPT (Codex), draft PR #47, from English source `1574c009` (unchanged on main). Reviewer: Claude (main account), with the strict counting rule from the start (Colombia lesson).

Method: mechanical checks (translation_check 0 errors in every language; translation_numbers proposed no patches) -> round 1: two full-fidelity reviewers per language (group A: planning, entry, transport, money, health, solo, cost, itineraries, best time, country.json; group B: stay, festivals, food and the seven destinations) -> round 2: one fresh reviewer per language over all 20 guides and country.json, starting with a grep of every misreading found in round 1 -> one fresh sampler per language: 150-row residual sample (seed `3391`; acceptance at most 5 real errors and at most 1 booking-critical; every meaning change counted) plus a sweep of every title, description, searchIntent, answer and FAQ question. Languages that failed on the error count (ro, da, hu, pt) got a third full review and a new sample (seed `5527`); de and fi failed on the booking-critical limit only and passed a new sample (`5527`). A last cross-language check of 28 hard sentences in 13 languages fixed 18 strings (9 booking-critical; de fr it es cs pl nl ro); pt's third reviewer read the same sentences.

Portuguese register: Codex wrote the whole pt edition with tu forms (Escolhe, podes, teu). Every other LatamVela pt edition uses European Portuguese with você verb forms, so all 20 guides and country.json were converted (about 535 strings) before the second review.

| Language | Round 1 fixes | Round 2 fixes | Round 3 fixes | Samples: errors (booking) | Result |
| --- | ---: | ---: | ---: | --- | --- |
| de | 64 | 34 | – | 3391: 4 (2) fail; 5527: 3 (0) | pass |
| fr | 58 | 14 | – | 3391: 5 (1) | pass (at limit) |
| it | 60 | 44 | – | 3391: 4 (1) | pass |
| es | 55 | 62 | – | 3391: 5 (1) | pass (at limit) |
| sv | 51 | 29 | – | 3391: 5 (0) | pass (at limit) |
| nl | 57 | 28 | – | 3391: 3 (0) | pass |
| da | 39 | 32 | 38 | 3391: 8 (1) fail; 5527: 4 (0) | pass |
| no | 59 | 34 | – | 3391: 2 (0), 5 counting close calls | pass |
| fi | 62 | 25 | – | 3391: 3 (2) fail; 5527: 2 (1) | pass |
| pl | 47 | 33 | – | 3391: 3 (1) | pass |
| pt | 52 + register | 89 | 15 | 3391: 6 (0) fail; 5527: 3 (0) | pass |
| cs | 68 | 22 | – | 3391: 3 (1) | pass |
| hu | 82 | 28 | 24 | 3391: 7 (1) fail; 5527: 4 (1) | pass |
| ro | 86 | 21 | 39 | 3391: 7 (1) fail; 5527: 1 (0) | pass |

Fix counts include name-consistency fixes (tourism board, SJO airport, park and preserve names) and keyword fixes. Short-field sweeps fixed 1-6 more strings per language.

Recurring misreadings (check these in the next country): "US$15 before 13% VAT", "before tax", "before waiting time / contingency / any out-of-zone charge / road delays", "3½ hours, before airport check-in" rendered as a time instead of "excluding"; "robberies by taxis waiting there" read as robberies inside taxis; "Crossing in either direction" / "shared service in either direction starts at US$45 ... or US$50 at 2 pm" read as a round trip, with "from" lost on the second price; "the Tuesday closure also applies when it is a public holiday" widened to every holiday; "two adults sharing" / "Ten shared room nights" read as a dorm; "after dark" as sunset; "night walk" as an evening walk; "the afternoon before the flight" left on the flight day; "UK guidance asks for", "Costa Rica requires", "says to pay by card" softened to recommendations or options; "unless explicitly included" reversed; "The daytime preserve has its own booking" garbled into a "day reserve"; "Its public breakfast service" (also non-guests); "an open day" read as opening day; "if your journey includes Peru" read as transit; Canada's "high degree of caution" merged with the US "increased caution"; "advance-booked hotel transfers" read as transfers between hotels; "noon" as a vague midday; invented bird names in captions (use the scientific name); keywords replaced with unrelated local terms; dropped qualifiers in short fields and noun phrases ("any guided nesting walk", "park permit", "Arenal park admission", "Santa Elena Reserve", "March holiday closures", "London airfare example", "nonresident child tariff", "scheduled shared shuttle").

Open: the English caption `photos.corcovado-and-drake-bay-4.caption` says "Río Aguajitas" (as the Wikimedia file title does) while the body says Agujitas; translations use either spelling. Check the river's name before publication. In the San José FAQ "Can two people share the Jade Museum discount online?", "share" is dropped in some languages' question; the answer is correct everywhere.


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/costa-rica/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-costa-rica | 997 | 2,389 | 9 | 6 | 28 | 8.0 |
| first-trip-costa-rica | 1,226 | 2,307 | 9 | 6 | 53 | 8.0 |
| costa-rica-trip-cost | 1,375 | 2,370 | 7 | 5 | 53 | 8.0 |
| where-to-stay-costa-rica | 848 | 2,522 | 9 | 6 | 57 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/costa-rica/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| corcovado-and-drake-bay | 864 | 2,350 | 8 | 6 | 37 | 7.2 |
| la-fortuna-and-arenal | 737 | 2,235 | 8 | 6 | 32 | 7.5 |
| manuel-antonio | 744 | 2,325 | 8 | 6 | 27 | 7.8 |
| monteverde | 743 | 2,265 | 8 | 6 | 35 | 7.0 |
| puerto-viejo-and-cahuita | 1,162 | 2,548 | 9 | 6 | 35 | 7.0 |
| san-jose | 927 | 2,331 | 7 | 6 | 37 | 7.5 |
| tortuguero | 843 | 2,385 | 8 | 6 | 30 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): MOPT plate rule; Paradise rates to 15 December 2026; La Fortuna and Monteverde plans as in the destination guides; new Tortuguero and Drake Bay bases; Místico added to the budget (where-to-stay, first-trip, trip-cost).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/costa-rica/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-costa-rica | 1,040 | 2,242 | 8 | 6 | 34 | 8.0 |
| costa-rica-10-days | 1,371 | 3,549 | 12 | 6 | 62 | 8.5 |
| costa-rica-7-days | 1,039 | 3,330 | 11 | 6 | 55 | 8.0 |
| festivals-and-events-costa-rica | 947 | 1,922 | 7 | 6 | 29 | 7.5 |
| food-costa-rica | 850 | 2,089 | 8 | 6 | 39 | 7.5 |
| health-and-safety-costa-rica | 1,197 | 2,381 | 9 | 6 | 13 | 7.5 |
| money-costa-rica | 731 | 1,855 | 8 | 6 | 31 | 7.5 |
| solo-female-travel-costa-rica | 984 | 1,927 | 7 | 6 | 19 | 7.5 |
| transport-costa-rica | 1,608 | 2,527 | 8 | 6 | 48 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): metered taxi to Místico added at every level, so totals are US$1,350 / 1,860 / 3,070 a person and seven days 950 / 1,260 / 2,050 (trip-cost, first-trip); Tracopa fares name the route (₡6,160 by Route 27, ₡4,750 by way of Puriscal, ₡5,740 by the coastal highway; first-trip, manuel-antonio); La Casona hours from both its pages (la-fortuna-and-arenal); Route 735 operator Empresarios Guapileños only (tortuguero).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check costa-rica cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 3/0. The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

8 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

6 Hungarian overlays of the current English (corcovado-and-drake-bay, first-trip-costa-rica, health-and-safety-costa-rica, san-jose, transport-costa-rica, where-to-stay-costa-rica) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: corcovado-and-drake-bay, health-and-safety-costa-rica, where-to-stay-costa-rica.
## French wave 2 (2026-12-06, claude/fr-wave2)

3 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check costa-rica fr` 0 errors; marked reviewed, then published.

## New guides: family, SIM/eSIM and day trips (2026-12-08, published in 15 languages)

Four new `planning` guides (Yuki, 8 December 2026, handover item 4): `family-costa-rica`, `connectivity-costa-rica`,
`day-trips-from-san-jose`, `day-trips-from-la-fortuna`. Stay22: family and day-trip guides carry `hotelBases` copied
from `where-to-stay-costa-rica` (same real hotels); the SIM guide gets the generated first-nights box (shared rule for
all eleven countries: `FIRST_NIGHTS_RE` + `connectivity`, lint and `answer_booking_allowed` allow `family-`/`day-trips-`).

- English: written by four writers; independent fact-check (32 fixes, Decree 38239-MOPT for car seats); one blind score
  (7.0-7.5); two editing rounds to that list; closed by checklist. Open after two rounds: Braulio Carrillo aerial tram
  not covered (operator 403); Poás and Carara non-resident fees and Poás bus times from Alajuela not published;
  Caño Negro drive time and boat hire not published; Kölbi prices (kolbi.cr TLS); Tenorio staircase status (sinac.go.cr
  TLS); physical SIM card price not published.
- Clashes with older guides, not changed (their translations are published): `la-fortuna-and-arenal` gives the
  Río Celeste waterfall as about 18 m (ICT Northern Plains guide p.27: about 30 m); Saily prices US$18/26/36 in
  trip-cost and the 7/10-day itineraries (Saily shows US$18.99/26.99/36.99 on 8 December); `san-jose` Poás hours
  (ICT pages say 15:30 and 16:00) and Jacó bus terminal (now Terminal Atlántico Norte); the itineraries could link
  Río Celeste to `day-trips-from-la-fortuna`.
- Translations: Claude Sonnet, one worker per language; full fidelity read by a different Sonnet worker per language
  (about 25 meaning fixes, none booking-critical); cross-language check of the error sentences (quad bikes "ride",
  "know how to swim", age boundaries, "weekdays" = Monday-Friday in it/pl/no/fi/sv/de/es, "tropical gar", "lodge");
  acceptance sample 150 rows per language, seed 80812: 0 real errors in 13 languages; it failed on one systematic
  error ("giorni feriali"), fixed, resampled with seed 41093: 0 real errors. All overlays marked reviewed, then published.
- Seen outside scope: pl "dni robocze" in other Costa Rica overlays (entry, first-trip, food, money, transport,
  san-jose); cs "lanovky" for ziplines in monteverde.

## 2026-12-12 · Published-guide corrections, draft only

Branch `fix/costa-rica-facts-dec12`, based on `64ebef86`. Four existing guides in English and 14 overlays each.
No change to publication or review status. Sources below were consulted on 12 December 2026. These are
listed terms on that date, with no separate effective date stated or guarantee of inventory.

- `la-fortuna-and-arenal`: [ICT Northern Plains p. 27](https://www.ict.go.cr/flipbook/guias/flip-en/GUIA_LLANURAS_DEL_NORTE/files/basic-html/page27.html)
  gives the Río Celeste waterfall as about 30 m. [Page 28](https://www.ict.go.cr/flipbook/guias/flip-en/GUIA_LLANURAS_DEL_NORTE/files/basic-html/page28.html)
  distinguishes admission (08:00–14:00 daily) from departure (16:00). The old paragraph and its source
  card relied on [Volcano Travel](https://volcanotravelcostarica.com/rio-celeste-hike-tenorio-national-park/)
  for the 60 ft estimate and gave the same price for adults and children. The operator's actual tour
  rates are US$120 per adult and US$84 per child aged 8–11, including transport, guide, admission and lunch.
  The seven- and ten-day itineraries retain the Arenal guide link and link Río Celeste to the day trips guide.
- `san-jose`: [ICT park page](https://www.visitcostarica.com/where-to-go/protected-areas/poas-volcano-national-park)
  and [volcanoes page](https://www.visitcostarica.com/things-to-do/volcanoes) agree on 08:00 but give
  15:30 and 16:00 respectively for closing. Follow the morning booking through [SINAC](https://serviciosenlinea.sinac.go.cr/).
  No last entry inferred. The SINAC park page's 14:00 cutoff was visible only in search results.
  [Transportes Jacó](https://www.transportesjacoruta655.com/rutas-y-horarios/) confirms Terminal Atlántico Norte in San José.
  The existing Terminal 7-10 reference concerns La Fortuna and remains in place.
- No edits for [Saily](https://saily.com/esim-costa-rica/). The cost guide already has US$18.99/26.99/36.99
  per 30-day 3/5/10 GB plan, and both itineraries use the 5 GB price, in all 15 languages. Rounded totals stand.
  The [ACTO brochure](https://www.acto.go.cr/wp-content/uploads/2023/01/BrochPNTEng.pdf) could not be opened.
  Indexed extracts from ACTO and SINAC agree with the existing Tortuguero nesting and hatching months.
  Full-text recheck remains open. No new check date or change to `best-time-costa-rica`.
- Stable IDs only, 11 per language. A separate reviewer compared all 154 translations and found no
  booking-critical errors. Standardised the Hungarian Río Celestét link. No external translation service.
  Translation checker zero errors, no number proposals for these guides, no short, wrong-language or
  duplicate flags on changed strings. Five Hungarian register matches are false positives.
  Article checks pass. Edition lint has three unrelated brand-name warnings. Local Chromium exercised
  all 60 generated pages and followed both new links in each language. No live changes.
