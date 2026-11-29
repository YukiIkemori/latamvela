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
| Blind editorial read | All 18 original drafts received a first independent score of 6–8/10. Puno scored 6. Changes added Puno port and speedboat timings, included fees, hotel transfer quotes and a restaurant menu. Other revisions addressed ticket sales and approach legs, regional meals, hotel rates, the cost model and core travel guidance. The follow-up checklist found 33 items fixed, 18 partly fixed and three open. The original scores are retained. |
| Independent source sample | Of 40 claims sampled across the original 18 drafts, 37 passed, two failed and one was unverifiable. The money article now allows for a merchant or ATM conversion. French advice about informal taxis is correctly scoped to women travelling alone. The Puno article removed the unverified airfare-search generalisation and cites an airport directory for JUL. The original sample did not evaluate subsequent edits. |
| Full claims ledger | `docs/precheck/peru/english-claims.json` contains the extracted claims, awaiting independent source-by-source verdicts. Of 415 claims, 28 have a source verdict, six are editorial and 381 await adjudication. A 40-claim sample does not clear a full-ledger gate. |

[Edition status](../editions/peru.md) · [Country plan](../peru-plan.md) · [Writing brief](../peru-writing-brief.md)

## First editorial scores and follow-up findings

Each row records the score from the first independent reading. The checklist covers the wording after the authors’ changes.

| Guide | First score | Fixed / partial / open | Remaining editorial items |
|---|---:|---|---|
| arequipa | 8/10 | 3 / 0 / 0 | All items on the original checklist were addressed. |
| best-time-peru | 8/10 | 2 / 1 / 0 | April and September choices appear. The period of the WMO normals is still not identified to the reader; leave open unless available in station metadata. |
| cusco | 8/10 | 3 / 0 / 0 | All items on the original checklist were addressed. |
| entry-peru | 7/10 | 0 / 3 / 0 | Visa-required consular application, responsibility and direct TAM service now appear, plus the nonrefundable 100-day UK example. Nationalities remain in prose rather than an at-a-glance table. Passport validity is still not explicitly anchored to the entry date in the opening; onward/funds requirements have not been added or confirmed here. The first FAQ now covers visa applications; the maximum-stay and digital-record recaps remain. Customs boundaries are preserved. |
| festivals-and-events-peru | 7/10 | 0 / 3 / 0 | The text distinguishes expected recurring June/February anchors and statutory July dates from unpublished programmes, but there is no quick calendar with event, status and place. EMUFEC is named for Cusco programme/sales, but the actual reserved setting and annual seat terms are not specified; named programme channels for Puno/Ayacucho are still missing. Cusco gets a preceding-night decision. Puno/Ayacucho timing advice remains general and little of the actual local performances/processions is described. |
| first-trip-peru | 7/10 | 2 / 1 / 0 | The answer compares PEN 95 city admissions with the separate PEN 130 valley pass. It disclaims Machu Picchu inclusion but does not provide an actual Andes gate/rail cost or like-for-like trip comparison. |
| food-peru | 8/10 | 3 / 0 / 0 | All items on the original checklist were addressed. |
| health-and-safety-peru | 8/10 | 1 / 1 / 1 | The German state-of-emergency sentence still says affected areas without a named area or booking implication. Forest/river bite prevention, repellent, clothing and route-specific malaria advice added; no concrete altitude red flag beyond feeling ill is named. |
| lima | 8/10 | 2 / 1 / 0 | A second named kitchen (El Chinito) was added, but three of four food slots still come from La Red, exceeding two from one business. |
| machu-picchu | 7/10 | 1 / 2 / 0 | PROMPERÚ bus station guidance, CONSETTUR/San Antonio, separate bus purchase, one-hour reporting and two-hour walking margin are now clear. No bus fare or official gate ID/lateness rule in this particular guide. Historic Sunday buffet reference removed, but four of four box items remain El MaPi, including generic pasta, and some still derive from its kitchen repertoire rather than a current menu. |
| money-peru | 8/10 | 2 / 0 / 1 | Room paragraph still says taxes, breakfast or baggage may be separate; the FAQ still reprises the upper customs boundary. |
| peru-10-days | 8/10 | 1 / 2 / 0 | A direct cost guide link and S/30 for two for optional Pachacamac plus extra transport now distinguish the base itinerary. The itinerary hotel names are not explicitly distinguished from prices at the model's other properties. Both coach terminals and full streets now appear, along with Pachacamac road marker and bus 8510. LATAM is named but its published fare is not given here. |
| peru-trip-cost | 7/10 | 1 / 2 / 0 | International return is honestly labelled a £699 starting example on separate travel dates; actual dates, confirmed cabin/connection, baggage and a date-matched range remain unestablished. Not an all-in UK fare verification. Hotel airport pickup and off-route ATU bus fare are now properly labelled estimates. The budget food level still prices two restaurant chicken/sandwich-equivalent meals instead of a verified affordable set lunch; terminal-transfer adjustments remain estimates. |
| puno-and-lake-titicaca | 6/10 | 3 / 0 / 0 | All items on the original checklist were addressed. |
| sacred-valley | 8/10 | 2 / 1 / 0 | Café Mayu is a second venue but three of the four suggestions still come from El Albergue, and the new coffee/sandwich is generic. |
| solo-female-travel-peru | 8/10 | 2 / 0 / 1 | All four FAQs still reprise pickups, Lima at night, hiking or reporting identity; no delayed-coach scenario was substituted. |
| transport-peru | 7/10 | 2 / 1 / 0 | CONSETTUR, the sales office, roughly 30 minutes per direction, walking and separate entry appear. No published uphill fare or port-to-office street address is included. |
| where-to-stay-lima | 8/10 | 3 / 0 / 0 | All items on the original checklist were addressed. |
