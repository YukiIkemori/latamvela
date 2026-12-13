# Peru English edition

## Translation draft · 30 November 2026

Branch `codex/peru-translation`. Source English commit `e1e280c76ca859bdd6021f732f59c7290f5537ad`. Compared all 18 English articles with main at `1a2a01172c3e3a968160a2178101e9a532ea037c`. Each language contains 18 translated article overlays and a country hub. The drafts use the stable-ID source packets. The normal site build retains its English-only publication controls. Local reader previews exercised the production overlay merge and renderer for every article and hub. The English data supplies any costSummary.

The merged English travel budget gives 10 days (9 nights), including eight hotel nights and one overnight coach. Each language keeps the distinction between a per-person price when two share and the total for two.

The structural checker and number-format patch check ran separately for every language. Structural warnings include lexical negation or number-expression candidates. Register and language detections are reported as candidates. Independent review and publication decisions remain pending.

| Language | Guides | Errors | Structural warnings | Number patches | Short | Register candidates | Other-language candidates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 18 | 0 | 25 | 0 | 0 | 0 | 0 |
| fr | 18 | 0 | 14 | 0 | 0 | 0 | 0 |
| it | 18 | 0 | 13 | 0 | 0 | 2 | 0 |
| es | 18 | 0 | 2 | 0 | 0 | 7 | 0 |
| sv | 18 | 0 | 10 | 0 | 0 | 0 | 0 |
| nl | 18 | 0 | 12 | 0 | 0 | 0 | 2 |
| da | 18 | 0 | 12 | 0 | 0 | 42 | 0 |
| no | 18 | 0 | 12 | 0 | 0 | 0 | 0 |
| fi | 18 | 0 | 23 | 0 | 0 | 0 | 0 |
| pl | 18 | 0 | 14 | 0 | 0 | 0 | 0 |
| pt | 18 | 0 | 5 | 0 | 0 | 0 | 0 |
| cs | 18 | 0 | 25 | 0 | 0 | 0 | 0 |
| hu | 18 | 0 | 16 | 0 | 0 | 62 | 0 |
| ro | 18 | 0 | 8 | 0 | 0 | 0 | 1 |

## English acceptance — 29 November 2026 (stage `english-reviewed`)

**Status: all 18 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `f06f0662`. Merged in [PR #7](https://github.com/YukiIkemori/latamvela/pull/7) as `3c4fd5b` (3c4fd5b5587e37e8aae5282df06b054f102ee96c); translation starts from it.

**Measured first** ([audit](../precheck/peru/audit.md)): verify 60 quotes (seed 7713) all found, 40-claim recheck (seed 20261129) 40/40.

**Full-text fact check of all 18 guides**, booking-critical guides (entry, health and safety, transport, first trip, Machu Picchu, Cusco, cost, 10 days) a second time at depth. About 95 strings fixed: US advisory added (health, festivals; the guide no longer recommends staying in Ayacucho); night-bus advice wherever the overnight coach appears; overstay fines, missing entry stamp, animal products and export bans in entry; Machu Picchu mountain-route closure to 29 Dec 2026, SERNANP S/11 from 2027, payment and refund rules, Cusco ticket offices; concession and child rates in five guides; Lima taxi and night-walking advice; cash limits apply on leaving too; Candelaria programme dates from MINCETUR; regional states of emergency; dated fare sentences softened. Arithmetic of the cost table (PEN 4,500 / 5,500 / 7,940) and the 9-night route recomputed: correct. The 42 changed sentences have ledger verdicts: 423 claims, 305 ok, 107 general, 11 unverifiable, 0 problems.

**Photos and offers.** Photos rely on the precheck's opening of all 72 Commons pages and licences. Viator offers checked by product URL and title only (viator.com blocks scripts); live inventory and minimum party sizes not checked.

**Open items (check before booking stays in the text):** US advisory wording read through the state.gov mirror only (travel.state.gov returns 403 to scripts) — reread in a browser before launch; combined 2027 Machu Picchu price per route (Culture Ministry share not yet published); Cruz del Sur 16 h 35 vs 16 h 50; Lima hotel and international airfare totals for real dates; LATAM fare page renders by script.

## English precheck — 29 November 2026

**Status.** Stage 2 reviewed all 18 English drafts. Four budget statements still lack a date-matched, purchasable total. The booking questions below and Claude’s independent acceptance remain open. Peru is hidden and all 18 registry and article records are drafted.

**Revision.** Existing draft [PR #2](https://github.com/YukiIkemori/latamvela/pull/2), `codex/peru-english` → `main`. The clean checkout matched the [writer’s head](https://github.com/YukiIkemori/latamvela/commit/0e98cb28f9300ff5e78164e20aaf8c94708798da). The tested articles, photos and final ledger are at [954088e](https://github.com/YukiIkemori/latamvela/commit/954088e464c59ef8e5ad928c7210d7accdf9c0da). The next commit adds this report only.

### Sentence decisions

The 415 original entries were accounted for. After edits, the extractor produced 402 distinct current claims. The 293 source-backed entries have 82 distinct lead URLs. Additional sources and calculations are identified in the notes where a sentence uses more than one. The longest evidence fragment across current and archived entries is 67 characters. The 192 archived entries include two intermediate sentences corrected after sampling. “Fixed” includes clarified conditions. “Removed” includes merged or superseded wording.

| Guide | Active | Confirmed | Editorial | Unverifiable | Fixed | Softened | Removed |
|---|---:|---:|---:|---:|---:|---:|---:|
| arequipa | 15 | 13 | 2 | 0 | 3 | 0 | 3 |
| best-time-peru | 28 | 22 | 6 | 0 | 6 | 0 | 1 |
| cusco | 23 | 18 | 5 | 0 | 5 | 0 | 1 |
| entry-peru | 22 | 18 | 4 | 0 | 12 | 0 | 5 |
| festivals-and-events-peru | 16 | 15 | 1 | 0 | 6 | 0 | 14 |
| first-trip-peru | 17 | 12 | 5 | 0 | 5 | 0 | 0 |
| food-peru | 11 | 9 | 2 | 0 | 4 | 0 | 1 |
| health-and-safety-peru | 17 | 14 | 3 | 0 | 6 | 0 | 1 |
| lima | 23 | 17 | 6 | 0 | 5 | 0 | 4 |
| machu-picchu | 32 | 26 | 6 | 0 | 5 | 0 | 10 |
| money-peru | 19 | 13 | 6 | 0 | 4 | 0 | 2 |
| peru-10-days | 50 | 22 | 28 | 0 | 11 | 0 | 1 |
| peru-trip-cost | 38 | 27 | 7 | 4 | 26 | 1 | 4 |
| puno-and-lake-titicaca | 17 | 15 | 2 | 0 | 5 | 1 | 3 |
| sacred-valley | 20 | 13 | 7 | 0 | 4 | 0 | 3 |
| solo-female-travel-peru | 10 | 4 | 6 | 0 | 3 | 0 | 6 |
| transport-peru | 24 | 23 | 1 | 0 | 12 | 2 | 4 |
| where-to-stay-lima | 20 | 12 | 8 | 0 | 3 | 0 | 0 |
| **Total** | **402** | **293** | **105** | **4** | **125** | **4** | **63** |

The four unverifiable rows are the opening per-person estimate, the tier summary, the component table and the sterling illustration. Their arithmetic was independently reproduced from the itemised assumptions. The open question in each case is what two people would actually pay on the same travel dates. Seven guides triggered the ledger’s advisory threshold for editorial rows. Those rows include questions, recommended nights, itinerary day numbers and explicit budget assumptions. The [claims ledger](../precheck/peru/english-claims.json) preserves the sentence, verdict, source, excerpt and rationale.

### Independent samples

Each draw used the official sampler on the then-current source-backed population. A reviewer outside the article verification team opened the primary material and judged the complete sentences, including qualifiers and multi-source statements.

| Random seed | Original human result | Finding and follow-up |
|---|---|---|
| `845148404` | 39 agreed, 1 classification miss, 0 blocked. 31 distinct source pages. | `best-time-peru:2d7f00d65700` treated a preference for February as a sourced fact. Replaced it with Lima’s mean daily high of 26.5°C in February and reopened the WMO station record. The automated evidence search found 33/40. The reviewer read the PDF tables and text for the other seven. |
| `1638312239` | 39 agreed, 1 factual miss, 0 blocked. 33 distinct source pages. | `first-trip-peru:ffad67d46baf` confused the notice date with the closure month. SERNANP issued its notice on 26 January 2026 for five trail routes closed throughout February. After correction and re-extraction, this seed returned the same other 39 IDs. The reviewer reopened SERNANP for replacement #11, `first-trip-peru:e730dcef822f`, and confirmed the sentence and both articles’ source descriptions. The final automated evidence search found 36/40. The other four are PDFs independently checked against the originals. |

### Booking and reader decisions

- **Entry and advisories.** The comparison covers 25 ordinary tourist passports. Peru’s table and footnotes, the UK’s usual 90-in-180 guidance and discretionary ceiling, and Canada’s strictly-under-90-in-365 advice are identified separately. A British traveller planning 100 days still needs an individual decision. Check the actual grant through Migraciones. For US$30,000 exactly the declaration is required. A higher amount cannot be brought in. The safety guide distinguishes the four governments’ VRAEM, Upper Huallaga and border warnings, including named Cusco districts, Abancay, the Putumayo and the UK and Canadian exceptions. It separates yellow-fever entry requirements from the CDC’s route-specific recommendation.
- **Machu Picchu and Cusco.** The 2027 capacity order and its annex distinguish the six regular-season routes and four additional high-season routes. Site entry, mountain checkpoints, ID, the recommended guide, rail, final bus and the Cusco sightseeing pass are separate booking decisions. The full-rate foreign adult’s 2027 SERNANP share is S/11 for one day on the town approach. The combined Culture Ministry and SERNANP price for a specific 2027 route and its live inventory remain open. PeruRail’s published CONSETTUR reference is US$12 one way or US$24 return per foreign adult. A travel-date operator quote remains open. The February 2026 Inca Trail closure is specific to its year and listed routes. [Culture Ministry’s route annex](https://transparencia.cultura.gob.pe/sites/default/files/transparencia/2026/10/resoluciones-ministeriales/rm-408-2026-mc-anexo.pdf) · [SERNANP trail notice](https://www.gob.pe/institucion/sernanp/noticias/1340984-comunicado-red-de-caminos-inka-suspension-temporal-por-conservacion-y-mantenimiento-anual)
- **Ten days for two.** Three Lima nights, four Arequipa nights, one overnight coach and one last Lima night agree across the itinerary, accommodation buttons and route map. The revised transport allowance includes four Lima taxi rides. Ground totals with the 10% buffer round to PEN 4,500 / 5,500 / 7,940 for two. Transfer benchmarks belong to the quoted properties. Two Lima stay-guide tariffs are posted and four other named properties need comparable two-person quotes. None of the advertised room prices establishes availability for the whole route. Iberia’s £699 example covers 13 January–7 February 2027. A ten-day international return with matching dates, baggage and available seats is still open. The fare pages for Air France and KLM returned 403.
- **Other booking conditions.** Cruz del Sur’s return-route narrative and FAQ give a minimum of 16 h 35 min, while its summary card gives 16 h 50 min. Use the purchased departure. Pachacamac’s two official pages give different sales cutoffs. Both affected guides use the earlier cutoff for each day. Puno’s boat timing, hotel pickup supplements, optional reed-boat charge and currencies are distinguished. Private-tour live inventory, party minima and the exact product inclusions still require an offer-by-offer date check. Annual festival anchors have separate programme and seating advice. The four WMO stations support all 48 monthly rainfall figures and leave their averaging period blank.
- **Wording and consistency.** Split the passport-table footnote from the stay actually granted, the site entry from mountain check-in, and the room-night count from the coach night. The transport and Machu Picchu articles use the same per-person bus benchmark. Site names on a ticket are paired with the spelling readers see elsewhere. The Lima food guide describes the operator’s private-car tour across several districts. The Lima destination box now draws from two kitchens.

### Photos and reader rendering

Opened all 72 Commons file pages and all seven applicable Creative Commons deeds. Checked the locations, credits, commercial use, adaptation and ShareAlike conditions as applicable, and the captions against the 800-pixel images. All 144 WebP derivatives opened. Each source SHA-1 matched the Commons record and each larger WebP matched its recorded SHA-256. Each image is used once across the edition. The smallest perceptual-hash distance was 16, above the project’s rejection threshold. Seven Diego Delso credits now include the requested domain, one Puno creator credit was corrected, and eleven author links now use the original file credit. Corrected two visual descriptions and moved the brighter market image to the money guide’s lead position. [Photo manifest](../../content/peru/photos.json)

### Mechanical checks

| Check | Result on the content revision |
|---|---|
| Standard generation and validation, origin `https://latamvela.com` | Passed. 91 generated pages, 0 indexable, 0 published articles. All 92 HTML files including the separate 404 carry noindex. Peru article paths and the sitemap are absent from the normal build. The hosting configuration still has the site-wide noindex header. |
| Per-article release check | All 18 returned exit 1 solely for the pending `review.factCheckedOn`. This is the final reviewer’s field. No other article error was reported. |
| Edition lint with URLs | 18 guides, 0 errors, 0 warnings, 0 informational items. The URL sweep reported 406 for Hotel Panamericano and San Isidro Inn, and 503 for the El Peruano tariff summary. The independent source reads returned the hotel tariffs and the gazette’s dated rate table. Live reservation totals remain open. |
| Claims and unit tests | `claims.py check peru` exited 0 with 0 problems. Unit suite ran 343 tests, including one skip. |
| Reader path | Rendered each draft with the production article renderer, with draft articles supplied in memory. At both 390 px and 1280 px the 18 titles and hero images loaded, all source and photo-credit disclosures opened, and no page overflowed horizontally. Checked noindex, related targets, all 72 photo credits, on-page anchors, the Lima hotel comparison and the eight hotel nights on the itinerary map. |

## Original writing handover

**Stage** — English drafted on 29 November 2026 on `codex/peru-english`, based on main at `881e9586d45cf9f634a24c6d6fba4691a3ba6d44`. The draft PR head identifies the handover revision. Peru is hidden, and all 18 English registry rows are drafted. Independent editorial and factual acceptance are pending.

| Coverage | Guides |
|---|---|
| Planning (11) | First trip, entry, transport, best time, where to stay in Lima, festivals and events, food, money, health and safety, solo female travel, ten-day trip cost |
| Destinations (6) | Lima, Cusco, Sacred Valley, Machu Picchu, Arequipa, Puno and Lake Titicaca |
| Itinerary (1) | Ten days through Lima and Arequipa, with an overnight coach and a final Lima night. Route map included. |

The 72 distinct pictures have source and credit records in `content/peru/photos.json` and two WebP sizes each. The writers reopened sources on 29 November 2026. Each article carries the associated source descriptions and dates. The original ten research files in `YukiIkemori/others/research/south-america/peru/` were leads.

The first independent read scored the 18 drafts between 6 and 8 out of 10. Authors revised the drafts. An independent 40-claim sample returned 37 passes, two failures and one unverifiable claim before corrections. The follow-up checklist found 33 of 54 items fixed, 18 partly fixed and three open. The claims ledger contains 28 verified claims, six editorial recommendations and 381 claims awaiting a verdict. The reader preview rendered all 18 articles. Edition lint reported zero errors and two brand-name warnings. The unit suite ran 343 tests, with one skip.

Current gaps include the UK stay-duration discrepancy, 2027 Machu Picchu pricing and seasonal route availability, four date-specific Lima hotel quotes, dated international airfare and live tour availability. The route omits the VRAEM. The northern border warnings have country-specific boundaries and exceptions.

[Verification, warnings and outstanding items](../runbooks/peru-english-handoff.md) · [Edition plan](../peru-plan.md) · [Writing brief](../peru-writing-brief.md) · [Claims ledger](../precheck/peru/english-claims.json)

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.

## 2026-11-30 Translation precheck and review (Claude)

Stage: **translation-reviewed**. The 14 languages (de fr it es sv nl da no fi pl pt cs hu ro, 18 guides each plus `country.json`), translated by Codex in PR #32, were checked by Claude, which did not translate them. All overlays are now `reviewed` (not `published`). `liveLanguages` stays `["en"]`, so these pages remain noindex until the language is live for all public countries.

Method (lighter than Chile because of usage limits; each step by fresh workers that had not touched that language):
1. Mechanical: `translation_check` 0 errors in all 14; `translation_qa short/lang/dup` no real issues (the flagged rows are names and addresses); `translation_numbers` 0 proposals.
2. Full fidelity review of every string, one worker per language, with the Chile error patterns as a checklist.
3. Residual sample, 150 long strings per language, seed **4417** (used as both the precheck and the review sample). French failed (8/150, 0 booking-critical: qualifiers and names dropped in the paired `description`/`searchIntent` strings); after a sweep of those fields French was resampled with seed **5518**: 0/150.
4. Cross-language: ten sentences misread in several languages were checked in all 14 (list below), and the short fields (title, description, searchIntent, answer, duration, base, season) were swept in every language, because the dropped-qualifier pattern appeared in several.

| Lang | Full review: fixed (booking) | Sample 4417 (booking) | Hard paths fixed | Short-field sweep fixed (booking) |
|---|---|---|---|---|
| de | 7 (1) | 2 (0) PASS | 2 | 16 (5) |
| fr | 8 (2) | 8 (0) FAIL; 5518: 0 (0) PASS | 4 | 11 (2) |
| it | 16 (3) | 3 (0) PASS | 0 | 12 (4) |
| es | 17 (5) | 1 (0) PASS | 2 | 5 (0) |
| sv | 19 (5) | 1 (1) PASS | 2 | 8 (2) |
| nl | 19 (6) | 2 (1) PASS | 4 | 11 (2) |
| da | 5 (2) | 1 (1) PASS | 4 | 7 (1) |
| no | 13 (2) | 2 (1) PASS | see sample | 3 (1) |
| fi | 10 (1) | 2 (0) PASS | see sample | 8 (2) |
| pl | 7 (2) | 1 (1) PASS | see sample | 7 (2) |
| pt | 8 (2) | 1 (0) PASS | see sample | 6 (2) |
| cs | 9 (2) | 1 (0) PASS | see sample | 4 (0) |
| hu | 8 (2) | 1 (0) PASS | see sample | 12 (4) |
| ro | 4 (1) | 3 (1) PASS | see sample | 13 (2) |

Sentences misread in several languages (check them first in future languages and when the English changes):
- machu-picchu#offers[0].fit "excludes admission" (not included, not "forbidden")
- entry-peru#sections[2].paragraphs[0] "If you leave without a stamp" (the checkpoint, not the country)
- health-and-safety-peru#faqs[1].a "Other governments draw different boundaries" (advisory areas, not national borders)
- cusco#sections[2].paragraphs[2] "A return vehicle" (there and back)
- machu-picchu#answer, transport-peru#faqs[1].a "final bus" (the last leg, not the last departure)
- transport-peru#answer, first-trip-peru#sections[1].paragraphs[0] coach durations read as clock times
- where-to-stay-lima#sections[2].paragraphs[0] "a basic twin" (not a single room)
- first-trip-peru#sections[4].paragraphs[0] "regular Machu Picchu routes" (train routes, not site circuits)
- money-peru description "when cash and negotiable instruments must be declared" (a condition, not always)
- descriptions: "timed" entry, "and back", "a full night", "extended" opening, city names

Open: it where-to-stay-lima#hotelBases[1].hotels[2].note keeps "anni 1920" (the patch tool refuses to drop the number). No English errors were found.


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/peru/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-peru | 697 | 2,521 | 9 | 5 | 35 | 8.0 |
| first-trip-peru | 834 | 2,545 | 8 | 6 | 37 | 7.0 |
| peru-trip-cost | 1,103 | 2,343 | 7 | 5 | 57 | 7.5 |
| where-to-stay-lima | 602 | 2,271 | 7 | 6 | 41 | 8.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/peru/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| arequipa | 666 | 2,315 | 8 | 6 | 29 | 7.5 |
| cusco | 697 | 2,263 | 8 | 6 | 21 | 7.5 |
| lima | 710 | 2,302 | 8 | 6 | 40 | 7.5 |
| machu-picchu | 835 | 2,393 | 8 | 6 | 35 | 8.0 |
| puno-and-lake-titicaca | 651 | 2,353 | 8 | 6 | 39 | 8.0 |
| sacred-valley | 650 | 2,067 | 8 | 6 | 23 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): Machu Picchu ticket sale points and route closures; First Class fare includes the bus up (about S/1,480); Arequipa lower route five nights flying both ways; Metropolitano S/3.20; totals recomputed (first-trip, trip-cost).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/peru/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-peru | 684 | 2,233 | 7 | 6 | 28 | 8.5 |
| festivals-and-events-peru | 685 | 2,224 | 8 | 5 | 35 | 8.0 |
| food-peru | 625 | 2,063 | 7 | 5 | 38 | 7.5 |
| health-and-safety-peru | 869 | 2,529 | 9 | 5 | 18 | 7.5 |
| money-peru | 583 | 2,071 | 9 | 6 | 31 | 7.0 |
| peru-10-days | 929 | 3,630 | 12 | 6 | 62 | 8.0 |
| solo-female-travel-peru | 692 | 2,166 | 8 | 5 | 25 | 7.0 |
| transport-peru | 733 | 2,526 | 9 | 6 | 63 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): Arequipa's plan as in the itinerary (three nights in the centre, Puno Tours' two-day Colca trip with a night in Chivay, a last night in the centre; Colca ticket S/70, S/40 for South Americans, also in first-trip); Lima-Arequipa mid-range total S/3,330 -> S/3,210, since Hotel Santa Marta's rate includes breakfast (trip-cost, first-trip); La Red's causa at its menu price and El Chinito's unconfirmed address cut (lima); Candelaria 2027 from 30 January to 9 February (puno-and-lake-titicaca).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check peru cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 2/0. The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

9 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.

## Hungarian (hu) held overlays, 2026-12-06

2 Hungarian overlays of the current English (best-time-peru, puno-and-lake-titicaca) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## French wave 2 (2026-12-06, claude/fr-wave2)

1 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check peru fr` 0 errors; marked reviewed, then published.

## Family, SIM/eSIM and day-trip guides (2026-12-08, branch claude/project-thread-n0ul3z)

Four new practical guides, live in 15 languages: `family-peru`, `connectivity-peru`, `day-trips-from-cusco`, `day-trips-from-lima`.

- English: one writer per guide -> independent fact and photo check (every cited page re-read on 2026-12-08) -> one blind score
  (family 7, SIM 6, Cusco 7, Lima 7; 12 findings each as the contract) -> one editing pass, closed by checklist (no re-score).
  Partial items (no official source) are recorded in each guide's `review.notes`.
- Stay22: family and day-trip guides keep `hotelBases` of the hotels already picked in `where-to-stay-lima` and `peru-trip-cost`
  (family: Miraflores, Ollantaytambo, Machu Picchu Pueblo, Cusco; Cusco trips: Cusco, Ollantaytambo; Lima trips: Miraflores, Barranco, plus
  plain Paracas and Huacachina bases). The SIM guide gets the generated first-nights box. Shared code (all countries, same text):
  `FIRST_NIGHTS_RE` + `connectivity`, `answer_booking_allowed` and edition_lint 5a allow `family-` and `day-trips-`.
- Translation: Sonnet, one worker per language -> full fidelity read by a different worker per language -> cross-language check of 8 hard
  sentences (32 strings fixed) -> acceptance sample, seed 81208, 150 long strings per language from the four guides. Rows with a real error /
  serious: de 3/0, fr 0/0, it 1/0, es 0/0, sv 0/0, nl 3/0, da 1/0, no 1/0, fi 5/0, pl 4/0, pt 1/0, cs 3/0, hu 0/0, ro 2/0: all pass.

Open items (other guides, not edited here):
- `peru-trip-cost` and `peru-10-days` budget two Claro prepaid chips (S/70). Since 22 November 2025 a foreigner opens a line only in person with
  a fingerprint check against Migraciones (OSIPTEL Res. 000024-2026-CD, tied to the Lima/Callao emergency; Claro sells to CE/CPP holders only).
  `connectivity-peru` recommends a travel eSIM or roaming; the two budgets should follow it. Re-check the rule when the emergency (DS 142-2026-PCM,
  to about 26 December 2026) lapses or is extended.
- `machu-picchu`: CONSETTUR bus hours 05:30-15:30 vs PeruRail's planning page (every 20 minutes 05:00-22:00); 2027 tickets on sale from
  15 December 2026 up to 365 days ahead (not yet in `machu-picchu` / `first-trip-peru`).
- Codex review on PR #126 (fixed before merge): `day-trips-from-cusco` no longer offers Palccoyo (4,900 m) to readers still feeling the altitude,
  and the ticket advice counts circuits (Sacred Valley + Maras/Moray within two days = one Circuit III, S/70). Five strings updated in 14 languages.

## Published guide corrections (2026-12-12, codex/peru-prices-20261212)

Based on main `64ebef86`. Seven existing guides, 49 English text slots and the same 49 per overlay (686 translations).
Published status, URLs and the founder’s October 2009 account stay as they were. All sources below read on 12 December 2026.

- **Local lines.** [Congress](https://comunicaciones.congreso.gob.pe/noticias/pleno-del-senado-vera-este-sabado-el-dictamen-que-propone-la-ley-de-la-pequena-mineria-y-mineria-artesanal/)
  gives 26 December 2026 for Lima Metropolitana and Callao under DS 142-2026-PCM. A further extension was requested.
  [OSIPTEL art. 8 and final provision](https://www.osiptel.gob.pe/media/gtypnqrl/resol024-2026-cd.pdf) name DS 027 and its extensions.
  The August declaration was new. [OSIPTEL FAQ 12](https://www.osiptel.gob.pe/portal-del-usuario/preguntas-frecuentes/medidas-temporales-para-seguridad-en-servicio-movil/)
  still specifies in-person biometrics against Migraciones or verification of a Foreign Ministry card.
  [Claro](https://www.claro.com.pe/institucional/centro-de-prensa/venta-lineas-moviles-a-extranjeros/) describes fingerprint checks at service centres.
  Recheck the legal basis and any new decree on expiry. Passport-only activation remains unconfirmed.
- **Two ten-day budgets.** The planning allowance for two is still about S/70. Use a travel eSIM or price home roaming.
  [Saily Peru](https://saily.com/esim-peru/) lists USD 4.99 for 1 GB over 7 days. Two consecutive plans per phone on two phones cost USD 19.96,
  or S/69.41 at the guide’s S/3.4776. [Saily explains consecutive plans](https://support.saily.com/hc/en-us/articles/32149116610844-Which-Saily-data-plan-activates-first-on-the-same-eSIM).
  Heavy users may need more data.
- **Machu Picchu.** [Cusco Culture Directorate, 9 December](https://www.culturacusco.gob.pe/noticia/imagen/desde-el-15-de-diciembre-se-inicia-la-venta-de-boletos-de-ingreso-a-machupicchu-y-camino-inka-para-el-2027-segun-cronograma/)
  read via its official news listing (individual article inaccessible). [Article 15.8 and transition](https://busquedas.elperuano.pe/dispositivo/EX/2581609-1)
  and [Andina’s full schedule](https://andina.pe/agencia/noticia-planeas-visitar-machu-picchu-2027-conoce-cuando-empieza-venta-boletos-1103129.aspx)
  support a planned phased release starting 15 December 2026, then a rolling window of up to 365 days from 1 January 2027.
  Recheck actual TuBoleto availability on release. [PeruRail](https://www.perurail.com/es/como-armar-tu-viaje-a-machu-picchu-por-tu-cuenta/)
  gives both 05:00–22:00 every 20 minutes and 05:30–15:30 up / 06:30–18:00 down every 5–15 minutes.
  CONSETTUR and its booking site were inaccessible. Removed current hours and frequencies and any promise of arrival by 06:00.
  [PROMPERÚ](https://www.peru.travel/es/noticias/como-comprar-boletos-para-visitar-el-santuario-historico-de-machupicchu)
  advises arriving at the bus stop one hour ahead, or setting off on foot two hours ahead.
- **SKY Basic.** Recent calendar minima per passenger, round trip with one small personal bag.
  [Lima–Arequipa](https://www.skyairline.com/flights/es-pe/vuelos-desde-lima-a-arequipa) USD 96 in January–April 2027 (USD 129 in May).
  The live Spanish calendar supersedes the older English USD 92 snapshot. Arequipa’s subtotal is S/334 + 50 + 278 + 70 + 15 = S/747, about S/750.
  [Lima–Cusco](https://www.skyairline.com/flights/en-pe/flights-from-lima-to-cusco) USD 116 in January–May 2027.
  These prices vary. The trip models retain the explicitly dated 2 December KAYAK ranges, USD 104–156 and USD 89–128 respectively.
  On 12 December the [Arequipa](https://www.kayak.com/flight-routes/Lima-LIM/Arequipa-AQP) and
  [Cusco](https://www.kayak.com/flight-routes/Lima-LIM/Cusco-CUZ) pages showed USD 102–153 and USD 90–129 respectively.
  Neither a model nor a monthly minimum proves seat availability for specific dates.
