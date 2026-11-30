# Mexico edition log

## Translation draft · 30 November 2026

Branch `codex/mexico-translation`. Source English commit `1574c009ddc253a16e8b6fd50ebd6ddf18f4e98f`. Compared all 23 English articles with main at `dd507ca6f0fbed973b6fcee9f702cf3e5c00f1f0`. Each language contains 23 translated article overlays and a country hub. The drafts use the stable-ID source packets. The normal site build retains its English-only publication controls. Local reader previews exercised the production overlay merge and renderer for every article and hub. The English data supplies any costSummary.

The cross-language checks cover MXN and foreign-currency comparisons, the nationality of the passport holder, departure country, destination, regional advisory scope, and per-person and shared prices.

The two itinerary models use six nights in the highlands and nine nights from Mexico City to the Caribbean. The optional tenth night is priced separately. Search terms were supplied from the translated copy for the trip-cost and accommodation guides, which lacked English keyword lists. The English customs source note in the money guide repeats the declaration requirement. The underlying threshold remains a combined sum, and the direction of travel matters.

The normal build and validator passed (420 pages, 244 indexable). All 23 English guide URLs were present. The 322 translated articles were absent from the normal output and sitemaps. All 336 translated article and hub previews rendered. The unit suite ran 345 tests with one skip and no failures. The final edits restored Cozumel in a Danish title and clarified the ferry day and mainland night before the return flight in Spanish, Italian and Norwegian itinerary summaries.

The structural checker and number-format patch check ran separately for every language. Structural warnings include lexical negation or number-expression candidates. Register and language detections are reported as candidates. Independent review and publication decisions remain pending.

| Language | Guides | Errors | Structural warnings | Number patches | Short | Register candidates | Other-language candidates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 23 | 0 | 11 | 0 | 0 | 0 | 0 |
| fr | 23 | 0 | 18 | 0 | 0 | 0 | 1 |
| it | 23 | 0 | 24 | 0 | 0 | 0 | 0 |
| es | 23 | 0 | 31 | 0 | 0 | 26 | 0 |
| sv | 23 | 0 | 19 | 0 | 0 | 0 | 0 |
| nl | 23 | 0 | 8 | 0 | 0 | 0 | 7 |
| da | 23 | 0 | 14 | 0 | 0 | 41 | 0 |
| no | 23 | 0 | 13 | 0 | 0 | 0 | 0 |
| fi | 23 | 0 | 33 | 0 | 0 | 0 | 0 |
| pl | 23 | 0 | 17 | 0 | 0 | 0 | 0 |
| pt | 23 | 0 | 12 | 0 | 0 | 0 | 0 |
| cs | 23 | 0 | 33 | 0 | 0 | 0 | 0 |
| hu | 23 | 0 | 8 | 0 | 0 | 92 | 0 |
| ro | 23 | 0 | 13 | 0 | 0 | 0 | 1 |

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 23 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `84bb800`. Merged in [PR #30](https://github.com/YukiIkemori/latamvela/pull/30) as `405ee98`; translation starts from it.

**Measurement** ([audit](../precheck/mexico/audit.md)): recheck sample 37/40 agree, 3 misses re-sourced. Every sentence was then checked in five packets and a cross-guide sweep: 110 string fixes. Ledger 850 claims, 0 problems.

**Fixes:** Mexico City colonias and after-dark advice, the Teotihuacán attack and Moon Pyramid closure, Visitax as mandatory, Riviera Maya after-dark, nightlife and beach safety, coach advice, the compulsory customs declaration, minors' documents, malaria by state, US-only claims rebuilt, live fares removed, exact hotel rates, and one replaced photo (cancun-2, Mercado 28).

**Open items:** travel.state.gov (403); INAH lugares pages reset intermittently; no official notice yet of the Moon Pyramid reopening; the 2027 Visitax amount depends on the 2027 UMA (from 1 February 2027); Xbalamqué's MXN 85.40 room charge and Posada 06's street are not on readable pages; the El Atrio menu is image-only; the route maps overlap at Oaxaca–Monte Albán and Playa–Cozumel (cosmetic).

## English draft · 30 November 2026

Stage `english-drafted`, branch `codex/mexico-english`. The branch started at the merge of #16 (`034a717`) and fast-forwarded to the merge of #17 (`ac1bb50`) before the writing commit. The [branch history](https://github.com/YukiIkemori/latamvela/commits/codex/mexico-english/) identifies the handoff commit. Mexico remains hidden. The registry and all 23 English articles are drafted.

The edition includes 11 planning guides, 10 destination guides and two itineraries with route maps. Each guide has four individually credited photographs. The [writer handoff](../runbooks/mexico-handoff-english.md) lists every slug, writer-stage editorial checks and open items. The [writing brief](../mexico-writing-brief.md) records the official-source choices.

### Booking decisions and departures from the plan

- Use the approved alternate, Bacalar, for the Chiapas slot. Canada’s exception for San Cristóbal and its specified approach does not cover the planned surrounding village excursion. The UK and France also identify specific affected sections of Highway 199. The two regional groups have guides in the central highlands and on the Yucatán Peninsula.
- In Oaxaca, substitute the western Atzompa pottery and archaeology outing for the suggested eastern valley options. France advises against non-essential travel on Highway 190 between Oaxaca and Santo Domingo Tehuantepec. In Puebla keep the Cholula outing distinct from the warned Puebla–Orizaba section of 150D. In Mexico City select the street and approach near the Zócalo. Use a tourist coach for Teotihuacán.
- Seven days mean three nights in Mexico City and three in Oaxaca. Ten days mean three nights in Mexico City, two in Mérida, one in Valladolid and three in Playa del Carmen, leaving from CUN. The ten-night budget adds one more night in Playa and a day of meals.
- Use the published private-vehicle return to Chichén Itzá in all three budget tiers. The operator’s available price for a cheaper return coach did not match the practicable departure. Nine nights at mid-range come to approximately MXN 20,830 each or 41,660 for two, including the domestic flight and 10% allowance. London airfare is separate. The longer version comes to about MXN 22,170 per person.

### Checks and open items

All five foreign ministries were consulted for regional safety. Recheck geographic boundaries, actual routes and the traveller’s passport at booking. The electronic arrival record, Visitax collection and indexed municipal charges require separate checks. The trip-cost guide gives the legally based charge as a dated estimate. The payment portal did not establish a final 2027 checkout amount.

The current Chichén visitor profile and an older official page disagree on closing time. Plan around 15:00 last entry and 16:00 closing. Reconfirm partial Moon Pyramid access, Bacalar operator-specific Wednesdays and lagoon conditions, dynamic hotel prices, domestic flight and baggage charges and 2027 event schedules. Product offers were identified through public search. Seat inventory, private-party terms and departure-day availability remain booking checks.

The site build omits articles with drafted status. A writer-side preview exercised all 23 through the production renderer without changing that status. Independent claim sampling, the article-level reviewer stamp and publication decisions belong to subsequent stages.

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.
