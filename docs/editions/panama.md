# Panama edition log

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
