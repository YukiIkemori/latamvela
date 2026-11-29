# Peru English draft handover

As at 29 November 2026, `codex/peru-english` contains an English route for a first visit to the Pacific coast and southern Andes. Peru is hidden in `site/country-policy.json`. Keep the 18 registry entries at `drafted` for the independent acceptance stage. The `checkedOn` entries record source visits by writers. The independent reviewers supply `review.factCheckedOn`.

## What to read

The planning guides cover the first trip, entry, transport, seasons, hotels in Lima, events, food, money, health and safety, solo female travel and trip cost. Six place guides cover Lima, Cusco, the Sacred Valley, Machu Picchu, Arequipa and Puno. The ten-day itinerary allocates three Lima nights, four Arequipa nights, one overnight coach and one final Lima night. Its map displays eight hotel nights. Pachacamac is an optional day trip costing S/30 for two adult admissions plus return transport beyond the two-admission budget.

Country copy, English article files, registry, photo credits and map are under `content/peru/`. Each of the 18 guides has four pictures. The 72 pictures have 144 local WebP derivatives under `site/assets/photos/peru/`. Attribution and alteration records travel with the manifest. The edition plan and writing brief describe the coverage. There was no previous Peru edition to redirect.

## Outstanding booking and editorial questions

| Topic | Evidence to check at acceptance |
|---|---|
| Entry | Peru’s ordinary-passport matrix and UK advice describe the British stay differently. Check the current row, footnote and actual grant. Treat a planned extension as a separate migration decision. The guide covers selected ordinary tourist passports. |
| Machu Picchu | The 2027 site-wide cap windows, ten routes, November–December 2026 tariff example and tourist pass are separately sourced. Recheck the combined Ministry and SERNANP admission price for the exact 2027 route, route opening, guide rules and ticket inventory. PROMPERÚ gives two town bus companies and the one-hour advance reporting recommendation. A current ascent fare needs a surviving operator quotation. |
| Pachacamac | Two culture-ministry pages agree on Tuesday–Sunday and S/15 adult admission but differ on the afternoon sales cutoff. The Lima and itinerary drafts give the earlier time on each day and identify the discrepancy. |
| Hotels and tours | Two Lima properties show their named room rates. Four require a date-specific two-person quote. Viator products were identified by public search. Recheck exact departure point, availability, party minimum and inclusions for each linked product before release. |
| Ground budget and flights | Compare room categories, breakfast inclusions, starting fares and transport quotes for the model route. The London £699 figure is a fare illustration. A dated ten-day economy return with baggage conditions and corresponding bills for two remains outstanding. Some city-transfer costs are estimates, and the quoted airport transfer applies to the provider’s property. |
| Food and events | Cusco’s chiri uchu has a festival association. Use the published menu and date rather than promising a dish at every service. Recurring festival dates do not confirm specific 2027 performance times, prices or venues. |
| Blocked or inconclusive sources | An airport-bus PDF returned HTTP 503. Other inaccessible or non-text restaurant and transport pages were excluded. No tour-listing extraction past a block was used. Preserve the associated booking and fare gaps. |

## Advisory boundaries

Canada advises against all travel to the VRAEM and named surrounding areas, including Abancay province. France strongly advises against travel to the VRAEM and the Colombian Amazon border zone, particularly along the Putumayo. The UK advises against all but essential travel within its defined 20 km Loreto zone, with exceptions for the Amazon River and the specified Caballococha–Santa Rosa de Yavarí triple-border area. Its warning applies to the Peruvian bank of the Putumayo. Canada advises against non-essential travel within 20 km of the Ecuador border except at Tumbes and on the Pan-American Highway, and has a separate warning for Upper Huallaga and surroundings. France advises against travel to the Cordillera Azul area of Huánuco except for compelling reasons. Reopen the four advisories and their maps for the precise boundaries and any emergency measures affecting the transfer. The articles name the relevant Cusco-region districts individually. The itinerary runs through Lima and Arequipa.

## What the checks establish

| Check | Result and next use |
|---|---|
| Local reader preview | All 18 English drafts rendered. The ten-day map was rendered through the production map function in English, German and Polish. Labels, stages and legends fit in each. The regular route-preview command found no published page for the hidden drafts and its browser-image dependency was unavailable. The Lima hotel comparison renders three column headers and nine data cells. |
| Edition lint and unit suite | Edition lint reported 0 errors, two warnings for genuine brand spellings (TuBoleto and AeroDirecto), and one editorial information item. The URL sweep received HTTP 406 on the Hotel Panamericano reservation page and San Isidro Inn room page. Earlier source reads are recorded in the drafts. Check the two URLs manually before acceptance. The local unit suite ran 343 tests with one skip. |
| Draft release checks | The independent acceptance field is deliberately pending. An article release check that gives “published without review.factCheckedOn” requires the reviewer’s work before publication. |
| Blind editorial read | All 18 original drafts received a first independent score of 6–8/10. Puno scored 6. Changes added Puno port and speedboat timings, included fees, hotel transfer quotes and a restaurant menu. Other revisions addressed ticket sales and approach legs, regional meals, hotel rates, the cost model and core travel guidance. Independent rescoring against the 8.5 target remains open. |
| Independent source sample | Of 40 claims sampled across the original 18 drafts, 37 passed, two failed and one was unverifiable. The money article now allows for a merchant or ATM conversion. French advice about informal taxis is correctly scoped to women travelling alone. The Puno article removed the unverified airfare-search generalisation and cites an airport directory for JUL. The original sample did not evaluate subsequent edits. |
| Full claims ledger | `docs/precheck/peru/english-claims.json` contains the extracted claims, awaiting independent source-by-source verdicts. Refresh extraction against the handover revision and adjudicate each current claim. A 40-claim sample does not clear a full-ledger gate. |

[Edition status](../editions/peru.md) · [Country plan](../peru-plan.md) · [Writing brief](../peru-writing-brief.md)
