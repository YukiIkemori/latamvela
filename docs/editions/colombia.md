# Colombia edition log

## Translation draft · 30 November 2026

Branch `codex/colombia-translation`. Source English commit `1a2a01172c3e3a968160a2178101e9a532ea037c`. Compared all 21 English articles with main at `1574c009ddc253a16e8b6fd50ebd6ddf18f4e98f`. Each language contains 21 translated article overlays and a country hub. The drafts use the stable-ID source packets. The normal site build retains its English-only publication controls. Local reader previews exercised the production overlay merge and renderer for every article and hub. The English data supplies any costSummary.

The cross-language checks cover COP and foreign-currency comparisons, the nationality of the passport holder, departure country, destination, regional advisory scope, and per-person and shared prices.

All 294 guide previews and 14 country hubs rendered with the production templates. Normal generate/validate passed (420 pages, 244 indexable). The 21 English article URLs were present and all 294 translated article URLs were absent from the normal build and sitemaps. The source tree for all 21 English articles remained identical to the checked main.

The number formatter proposed punctuation changes to a literal Colombian menu price ($38.600) and numbered legal provisions (including 2.12). These retain the source notation. Language detection flagged Dutch prose naming Colombian food and Romanian prose with Spanish place names. Register and negation candidates are recorded below for independent review. The accepted trip-cost guide has a Bogotá-only search keyword despite pricing a three-city route. The English source remains unchanged.

The structural checker and number-format patch check ran separately for every language. Structural warnings include lexical negation or number-expression candidates. Register and language detections are reported as candidates. Independent review and publication decisions remain pending.

| Language | Guides | Errors | Structural warnings | Number suggestions retained | Short | Register candidates | Other-language candidates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 21 | 0 | 8 | 5 | 0 | 0 | 0 |
| fr | 21 | 0 | 3 | 5 | 0 | 0 | 0 |
| it | 21 | 0 | 41 | 5 | 0 | 0 | 0 |
| es | 21 | 0 | 16 | 5 | 0 | 13 | 0 |
| sv | 21 | 0 | 9 | 5 | 0 | 0 | 0 |
| nl | 21 | 0 | 0 | 3 | 0 | 0 | 1 |
| da | 21 | 0 | 5 | 5 | 0 | 26 | 0 |
| no | 21 | 0 | 0 | 5 | 0 | 0 | 0 |
| fi | 21 | 0 | 9 | 5 | 0 | 0 | 0 |
| pl | 21 | 0 | 6 | 5 | 0 | 0 | 0 |
| pt | 21 | 0 | 6 | 5 | 0 | 0 | 0 |
| cs | 21 | 0 | 18 | 5 | 0 | 0 | 0 |
| hu | 21 | 0 | 13 | 5 | 0 | 65 | 0 |
| ro | 21 | 0 | 3 | 5 | 0 | 0 | 2 |

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 21 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `1faf845`. Merged in [PR #12](https://github.com/YukiIkemori/latamvela/pull/12) as `b7eb406` (b7eb4061d902e0611425ee952f6160ff445db29f); translation starts from it.

**Measured first** ([audit](../precheck/colombia/audit.md)): verify 60 quotes (seed 6102), 40-claim recheck (seed 20670) 36 agree, 1 miss (fixed), 3 blocked.

**Full-text fact check of all 21 guides**, booking-critical guides (entry, health and safety, transport, first trip, money, Tayrona, San Andrés, cost, 7 and 10 days) a second time at depth. About 75 fixes: Canada's full regional advisory lists in the safety guide and the strictest wording in every city, stay and solo guide; Popayán Holy Week no longer recommended; Cali celebrations caution; cash limits both ways, minors' documents, Check-Mig, the COP 270,000 charge named correctly, extension lead time; Tayrona exemptions, gate hours, unlicensed boats, yellow-fever rule for all parks; San Andrés card rules; museum concessions and holiday closures; Cartagena "three nights" title; dated sentences softened; unused sources removed. Cost arithmetic and the 7/10-day night counts recomputed: correct. The changed sentences have ledger verdicts: 438 claims, 327 ok, 109 general, 2 unverifiable, 0 problems.

**Photos and offers.** Photos rely on the precheck's opening of all 84 Commons pages and licences. Viator offers checked by product URL and title only (viator.com blocks scripts).

**Open items (check before booking stays in the text):** US advisory not readable by script (403; the safety guide points US readers to it); Cartagena fortifications tariff PDF unreachable here (COP 38,000 rests on the precheck read); Iberia, LATAM, Wingo fares; El Dorado TuLlave kiosk location (bot wall); date-specific room and transfer totals.

## Independent English precheck · 30 November 2026

PR [#6](https://github.com/YukiIkemori/latamvela/pull/6) is a draft on `codex/colombia-english`. The writing baseline was `63ad7bda486c8240d2369238334fc854c981452d`. The reviewed content and formal claims ledger are at `d155eeb58649d5359a758221cd57fe4593b9a5ce`. Colombia is hidden. All 21 articles are drafted. The last independent sample met the maximum of one miss. Stage 2 remains open for the outstanding booking and park checks. Exact two-person checkout prices and the Tayrona entrance-day procedure remain unverified. The release decision belongs to Claude.

The final ledger accounts for all 369 original claim IDs (169 ok, 102 general, 68 fixed, 12 softened, 18 removed). After edits and re-extraction the ledger contains 411 live claims (300 ok, 111 general). The 120 superseded claims (88 fixed, 13 softened, 19 removed) include intermediate sentences. The table counts the current and superseded sentences separately. A verified calculation or compound statement includes its component sources, conditions and method in the corresponding note. [Claims ledger](../precheck/colombia/english-claims.json)

| Guide | Verified | Editorial | Unverifiable | Fixed | Softened | Removed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| barranquilla | 7 | 5 | 0 | 1 | 1 | 1 |
| best-time-colombia | 17 | 4 | 0 | 0 | 1 | 0 |
| bogota | 10 | 3 | 0 | 3 | 0 | 1 |
| cartagena | 7 | 2 | 0 | 1 | 0 | 0 |
| colombia-10-days | 22 | 14 | 0 | 6 | 1 | 0 |
| colombia-7-days | 17 | 15 | 0 | 4 | 0 | 0 |
| colombia-trip-cost | 45 | 12 | 0 | 33 | 2 | 0 |
| entry-colombia | 28 | 2 | 0 | 6 | 0 | 8 |
| festivals-and-events-colombia | 18 | 8 | 0 | 3 | 0 | 0 |
| first-trip-colombia | 9 | 6 | 0 | 2 | 0 | 0 |
| food-colombia | 4 | 1 | 0 | 2 | 0 | 0 |
| health-and-safety-colombia | 21 | 1 | 0 | 3 | 0 | 3 |
| medellin | 12 | 5 | 0 | 3 | 0 | 0 |
| money-colombia | 11 | 3 | 0 | 2 | 1 | 0 |
| salento-and-cocora | 4 | 4 | 0 | 1 | 3 | 0 |
| san-andres | 8 | 2 | 0 | 8 | 0 | 2 |
| santa-marta | 5 | 3 | 0 | 1 | 0 | 0 |
| solo-female-travel-colombia | 6 | 4 | 0 | 1 | 0 | 3 |
| tayrona | 26 | 3 | 0 | 5 | 1 | 1 |
| transport-colombia | 11 | 8 | 0 | 2 | 2 | 0 |
| where-to-stay-colombia | 12 | 6 | 0 | 1 | 1 | 0 |

### Independent samples

| Seed | Verified pool | Automated quote matches | Human agreement | Human misses |
| --- | ---: | ---: | ---: | ---: |
| 2084061999 | 289 | 34/40 | 34 | 6 |
| 1511559453 | 299 | 36/40 | 37 | 3 |
| 1964500866 | 301 | 36/40 | 37 | 3 |
| 1068172932 | 301 | 32/40 | 36 | 4 |
| 284736905 | 300 | 34/40 | 39 | 1 |

Each sample is a seeded draw without replacement from the verified claims at that point. A fresh reader opened the official sources. The initial six misses concerned the museum/library entrance, two moving airline displays, the castle source and two legal-document URLs. The second sample found a Monday private-group exception, a booking instruction misclassified as a fact, and an airline FAQ that could no longer be read. The next revision incorporated those corrections and checked the holiday opening conditions for the museums. In the third sample, the Johnny Cay fee needed an adult qualifier because the boat operator gives conflicting child conditions. The cited UNESCO page and visa application PDF could not be reopened. The guide now links the UNESCO audiovisual archive and the Foreign Ministry’s visa FAQ. The fourth sample found four misses. The UK’s business-or-tourism condition was added, a transport guide introduction was reclassified as editorial, the budget table’s ledger now lists its official inputs by row, and a second official copy of Circular 012 is linked. Its Brazilian-origin provision was confirmed independently despite the direct block on the gazette PDF. Both the fourth and fifth draws were split between two fresh readers, 20 different rows each. The fifth sample had one miss. The San Andrés adult amount and both components agree with the original decree, but the stored quotation and page number were wrong. The final ledger cites the printed table on page 1. The original sample judgment has been retained. A plain-text quote match alone is insufficient for a PDF, a live fare or a paragraph whose heading qualifies it. [Sample IDs, source URLs and outcomes](../precheck/colombia/english-samples.json)

An additional random audit of the editorial category used seed `63061130` and a pool of 140. Of 30 sampled rows, 22 were appropriately classified. Seven contained verifiable premises or calculations and one assumed the gate would be printed on a Carnival ticket. Those rows and the corresponding patterns in the remaining guides were rechecked. The original audit result has been retained.

### Booking decisions

- For the 25 ordinary passports named in the entry guide, the controlling list is Article 3(A) of the consolidated visa resolution. The permitted activity must generate no service payments or salary in Colombia. The officer decides the individual stay. Check-Mig is optional and free, with an electronic window from 72 hours to one hour before travel. The 2026 Canadian entry charge is COP 270,000. The guide gives the exemptions and the proof needed when the archipelago is the final destination. A qualifying extension costs COP 150,000, with exemptions for Ecuadorian and EU citizens. The 180-day ceiling counts interrupted stays in the same calendar year.
- For international arrivals, Circular 012/2025 §2.3.1.4 distinguishes travellers coming from Angola, the Democratic Republic of the Congo or Uganda from Colombian and foreign travellers coming from Brazil, who retain the border-certificate exemption. Circular 045/2025 ratifies 012, and Circular 023/2026 §4.2.3 directs compliance with both. Airline document guidance can differ. No blanket transit or age exception was inferred. For domestic natural parks, Resolution 691/2025 Art. 2 para. 2 requires proof of vaccination at least ten days before the trip in high- or very-high-risk zones. The 31 March 2026 ministry table lists municipality 47001, Santa Marta, as high risk. A later classification and enforcement on a particular day at a named Tayrona entrance remain open.
- Tayrona’s ordinary foreign nonresident, non-Andean Community tariff is COP 81,000 in low season or COP 96,500 in high season. Bahía Concha is COP 43,500 year-round for that category. Visitor accident cover is separate. Land gates sell same-day tickets subject to capacity, while sea entry requires advance payment and insurance. Visitors register and attend a briefing. The three annual closures take precedence over high-season dates and gate hours. On the approach from Santa Marta, check for roadblocks on Route 90.
- For San Andrés, Decree 0010/2026 gives the standard nonresident adult total of COP 153,000, comprising COP 116,000 for the card and COP 37,000 for infrastructure. The guide explains the statutory ticket or package provision and tells readers to check their receipt and their carrier’s collection procedure. A cash-at-counter instruction was removed when the airline FAQ could not be reread. The decree’s exemption cross-reference conflicts with the ordinance. The precise child age boundary and any individual exemption require confirmation.
- Canada, France, Germany and the UK describe different restrictions in Chocó and on land frontiers. The guide now distinguishes Ipiales city and crossing, UK air-access conditions, France’s separate Capurganá sea-route warning and the German coastal exception. Neither itinerary crosses a land frontier or the Pacific coast. France advises avoiding the area around Atanasio Girardot stadium and Estadio metro on football match days. Hotel Villa Real is close to the stadium. The match venue and date for the proposed December stay were unconfirmed, so the itinerary includes an alternative lodging decision.
- On Wingo’s December calendar the starting fare per traveller on Bogotá–Medellín on the 19th was COP 136,710. On 30 November the Medellín–Cartagena fare for the 22nd was COP 246,493. The model uses this figure. The 29 November calendar also displayed COP 229,833. The separate Cartagena–Bogotá leg on the 25th showed COP 137,750. These are advertised one-way fares. The cloud browser stopped at a TLS certificate error before it could select two passengers on Wingo, LATAM or Iberia. Inventory and the final price for two passengers with bags remain open. The December examples establish operation in that month. The itinerary makes no year-round frequency promise. Iberia’s GBP 698 return was for 15 March–14 April 2027 on the 30 November fare card.
- For two sharing, the 16–25 December saver, mid-range and comfort totals are COP 6,592,058, 8,246,047 and 9,541,407. Per person they are COP 3,296,029, 4,123,024 and 4,770,704. The Bogotá saver room at Hotel AZ was quoted for two adults for 16–19 December at COP 774,174 before VAT. The other hotels use posted offers or seasonal tariffs. The outbound Cartagena car uses an estimate. Hotel taxes, baggage, exact seat and room inventory, transfer availability and any airport night require a live quote. The three local food baskets and 10% buffer were recalculated. El Paradero’s regular public service is Tuesday–Sunday, with Mondays reserved for private groups. COMBUSES advertises a starting fare per passenger and lists 45-minute sample airport journeys.
- Barranquilla’s Bando and Guacherna fall before the four main Carnival days. The guide gives the organisers’ 2027 dates. Individual parade seats, prices and remaining local event programmes are open. At Monserrate, the Christmas evening fare also applies on Sundays. The 24 and 31 December ticket offices close early. MAMM falls on Sunday 20 December in the priced itinerary. Carrera 44 is part of the museum address. The entrance instructions in the library column apply only to the library. The Gold Museum in Bogotá admits everyone free on Sundays. The weather alternatives now account for Monday closures and Parque Explora’s separate holiday calendar. The regular Cartagena castle schedule does not establish special opening on Christmas Eve.
- Nine photo captions and their alt text now describe the visible subjects. Three photographs carry the photographer’s requested attribution. All 84 Commons originals, creator and licence records, the 84 image identities and both WebP sizes were checked. Each of 21 articles has four distinct photographs. There were no duplicate images in the edition. The audited licences were CC BY-SA 4.0 (43), BY-SA 3.0 (23), BY 2.0 (7), BY 3.0 (4), BY-SA 2.0 (3), CC0 (2) and public domain (2).
- The reader pass separated reception hours from check-in at Villa Alta, replaced the unofficial Cocora jeep fare with the operator’s own admission information, and attached caveats to the bookings they affect. Watch three distinctions during translation: arrival origin versus passport, transport by land versus by sea, and the difference between a date-specific advertised starting fare and a confirmed booking price.

### Tests, links and integration

- Normal generation and validation using `https://latamvela.com` produced 91 pages, zero indexable and zero published articles. The normal build contains none of the 21 article URLs. The hosting wildcard retains `X-Robots-Tag: noindex`.
- The private article renderer produced all 21 articles with a heading, sources, photo credits, four photos and noindex. Headless Chromium loaded all 84 article images using the local assets at mobile (390 px) and desktop (1280 px) widths. Both itinerary SVGs and the budget table rendered. The three calculated budget columns agree with their displayed and structured totals.
- All 343 unit tests ran with one skip. Formal claims validation reported zero problems. It flagged the share of editorial rows in 11 guides for attention; the separate editorial-category audit is recorded above. Editorial lint reported zero errors, warnings and information messages. The per-article release checker returns one error on each of 21 guides for the missing reviewer-owned `factCheckedOn`. Release sign-off remains open.
- All 44 writing-stage link failures (42 HTTP 503, one 403, one 406) were reproduced as a list from the original article notes and tested. On 29 November, 37 responded with 2xx and seven remained non-2xx. After source replacements and additions, the final test of 116 distinct source URLs on 30 November had 106 successful responses and 10 exceptions (403 × 3, 406 × 1, 503 × 6, with 000 indicating no HTTP response). The affected source names and response codes are in each article’s review notes. A failed probe is distinct from a substantive reading of an official document. No authentication, rate or bot restriction was bypassed.
- The airline and hotel checkout gaps, airline fare class, bag costs, current Tayrona insurance premium and gate checks, child-card exceptions, event tickets and the five private-tour party-size selectors remain for release review. No new approval dates were assigned.
- The upstream integration conflict is confined to `site/official-sources.json` at main `8f72a136`. Both sides added entries to the original empty advisory directory. During final integration, retain Peru and Chile from main and Colombia from this draft.

<details>
<summary>All 44 writing-stage link exceptions, checked again on 30 November</summary>

| Original source | Writing-stage response | 30 November response |
| --- | ---: | ---: |
| [Hotel Casa Deco, Bogotá](https://hotelcasadeco.com/tarifas-de-precios/) | 406 | 406 |
| [MinSalud, Circular Externa 012 of 2025](https://normograma.supersalud.gov.co/compilacion/docs/circular_minsaludps_0012_2025.htm) | 503 | 503 |
| [MinSalud, Circular Externa 023 of 2026](https://normograma.supersalud.gov.co/compilacion/docs/circular_minsaludps_0023_2026.htm) | 503 | 503 |
| [MinSalud, Circular Externa 045 of 2025](https://normograma.supersalud.gov.co/compilacion/docs/circular_minsaludps_0045_2025.htm) | 503 | 503 |
| [MinSalud, Resolution 691 of 2025](https://normograma.supersalud.gov.co/compilacion/docs/resolucion_minsaludps_0691_2025.htm) | 503 | 503 |
| [MinSalud, yellow-fever advice for travellers](https://vacunacion.minsalud.gov.co/EV/Paginas/viajeros.aspx) | 503 | 503 |
| [WMO World Weather Information Service, San Andrés](https://worldweather.wmo.int/en/json/885_en.json) | 503 | 2xx |
| [Cancillería, applying for a Colombian visa](https://www.cancilleria.gov.co/atencion-y-servicio-al-ciudadano/tramites-y-servicios/visa/abece-de-visas) | 403 | 403 |
| [COMBUSES, San Diego airport service](https://www.combusessa.com/) | 503 | 2xx |
| [Superintendencia Financiera, public TRM series](https://www.datos.gov.co/resource/32sa-8pi3.json?vigenciadesde=2026-11-28T00:00:00.000) | 503 | 2xx |
| [DIAN, traveller declaration](https://www.dian.gov.co/Viajeros-y-Servicios-aduaneros/Paginas/Declaracion-de-viajeros-Formulario-530.aspx) | 503 | 2xx |
| [France Diplomatie, Colombie – sécurité](https://www.diplomatie.gouv.fr/fr/information-par-pays/colombie/conseils-aux-voyageurs-securite) | 503 | 2xx |
| [Museo de Arte Moderno de Medellín, visiting](https://www.elmamm.org/visitanos/) | 503 | 2xx |
| [Feria de Cali, about the fair](https://www.feriadecali.com.co/sobre-la-feria/) | 503 | 2xx |
| [UK FCDO, entry requirements](https://www.gov.uk/foreign-travel-advice/colombia/entry-requirements) | 503 | 2xx |
| [UK FCDO, getting help](https://www.gov.uk/foreign-travel-advice/colombia/getting-help) | 503 | 2xx |
| [UK FCDO, health](https://www.gov.uk/foreign-travel-advice/colombia/health) | 503 | 2xx |
| [UK FCDO, regional risks](https://www.gov.uk/foreign-travel-advice/colombia/regional-risks) | 503 | 2xx |
| [UK FCDO, safety and security](https://www.gov.uk/foreign-travel-advice/colombia/safety-and-security) | 503 | 2xx |
| [Granada Hostel, Bogotá](https://www.granada-hostels.com/en/) | 503 | 2xx |
| [Granada Hostel, contact](https://www.granada-hostels.com/en/contact/) | 503 | 2xx |
| [Hotel 3 Banderas, Cartagena](https://www.hotel3banderas.com/habitaciones) | 503 | 2xx |
| [Hotel de la Opera, accommodation](https://www.hotelopera.com.co/en/) | 503 | 2xx |
| [Hotel de la Opera, official map](https://www.hotelopera.com.co/en/map/) | 503 | 2xx |
| [Hotel Salento Real](https://www.hotelsalentoreal.com/) | 503 | 2xx |
| [Iberia, London–Bogotá](https://www.iberia.com/gb/cheap-flights/London-Bogota/) | 503 | 2xx |
| [Iberia, Madrid–Bogotá](https://www.iberia.com/gb/cheap-flights/Madrid-Bogota/) | 503 | 2xx |
| [LATAM, Bogotá to Cartagena](https://www.latamairlines.com/co/es/destinos/vuelos-desde-bogota-a-cartagena) | 503 | 2xx |
| [LATAM, Bogotá to Medellín](https://www.latamairlines.com/co/es/destinos/vuelos-desde-bogota-a-medellin) | 503 | 2xx |
| [LATAM, Medellín to Cartagena](https://www.latamairlines.com/co/es/destinos/vuelos-desde-medellin-a-cartagena) | 503 | 2xx |
| [Metro de Medellín, user tariffs](https://www.metrodemedellin.gov.co/usuarios) | 503 | 2xx |
| [Migración Colombia, Check-Mig](https://www.migracioncolombia.gov.co/tramites-y-servicios/aplicativos/checkmig) | 503 | 2xx |
| [Migración Colombia, current tariffs](https://www.migracioncolombia.gov.co/tramites-y-servicios/tarifas/tarifas-vigentes) | 503 | 2xx |
| [Migración Colombia, extension of temporary stay](https://www.migracioncolombia.gov.co/tramites-y-servicios/tramites-generales/prorroga/permiso-temporal-de-permanencia-ptp-/-prorroga) | 503 | 2xx |
| [Parques Nacionales Naturales, Tayrona](https://www.parquesnacionales.gov.co/nuestros-parques/pnn-tayrona/) | 503 | 2xx |
| [Parques Nacionales Naturales, notice to visitors](https://www.parquesnacionales.gov.co/sala-prensa/boletines/nuevo-requisito-para-visitar-nuestros-parques/) | 503 | 2xx |
| [Colombian National Police, Línea 155](https://www.policia.gov.co/contenido/linea-155-orientacion-mujeres-victimas) | 503 | 2xx |
| [TransMilenio, 2026 tariff](https://www.transmilenio.gov.co/comunicaciones/noticias-de-transmilenio/comunicados-oficiales/nueva-tarifa-del-sitp) | 503 | 2xx |
| [TuLlave, types of card](https://www.tullaveplus.gov.co/conoce-tullave/conoce-tu-tarjeta) | 503 | 2xx |
| [Casa Tunido, Santa Marta](https://www.tunido.co/) | 503 | 2xx |
| [Viajero Cartagena Centro](https://www.viajerohostels.com/en/destinations/colombia/viajero-cartagena-centro-hostel) | 503 | 2xx |
| [Wingo, Bogotá to Medellín](https://www.wingo.com/es/vuelos-de-bogota-a-medellin) | 503 | 2xx |
| [Wingo, Cartagena to Bogotá](https://www.wingo.com/es/vuelos-de-cartagena-a-bogota) | 503 | 2xx |
| [Wingo, Medellín to Cartagena](https://www.wingo.com/es/vuelos-de-medellin-a-cartagena) | 503 | 2xx |

</details>


## Writing-stage record · 29 November 2026

Branch `codex/colombia-english`, based on `881e9586d45cf9f634a24c6d6fba4691a3ba6d44`. The draft PR identifies the immutable writing commit. The country remains hidden and all 21 English articles have drafted review status.

There are eight destination guides, eleven practical guides and two itineraries. Each article has four unique licensed photographs and dated source notes. The two itinerary maps use real city coordinates and show six and nine overnight stays respectively.

The mid-range ten-day plan for two is COP 8,246,047, or COP 4,123,024 per person rounded half-up. The route has three nights each in Bogotá, Medellín and Cartagena and includes two domestic flights. The separate London fare example and the positioning flight back to Bogotá are explained in the cost guide.

An independent reader scored all 21 original drafts. The author completed one revision round; the original scores, closed items and remaining questions are in the [English handoff](../runbooks/colombia-2026-11-handoff-english.md). A second reader verified the three budget calculations and the Colombian health rules. The author’s [40-row spot-check](../runbooks/colombia-english-author-sample-20261129.json) uses seed 20261129 and includes both external facts and editorial planning text. Independent full-claim adjudication and release acceptance are pending.

### Open items at the writing handoff

- Confirm the current municipality risk designation and actual gate procedure for Tayrona. The entry, health and park guides distinguish Brazil’s international certificate exemption from the three named arrival origins and the separate domestic risk-zone park proof.
- Reprice exact rooms, domestic fare inventories, baggage, the Cartagena outbound car, any taxes and the reader’s own international itinerary. Iberia’s advertised London fare has different dates. Its published example does not show a cabin class.
- Re-open the departmental San Andrés visitor-card amount, exact 2027 parade programmes, independent transfer fares and affiliate party-size selectors before publication. Some properties require dates to produce a room quote.
- The per-article release check expects the reviewer-owned fact-check date. The writing stage has left this unset. The [source and writing brief](../colombia-writing-brief.md) and [21-guide plan](../colombia-plan.md) identify the inputs for acceptance.

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.

## 2026-11-30 Translation precheck and review (Claude)

**Status: all 14 languages `reviewed`** (21 guide overlays each; `reviewedAt` 2026-11-30). `liveLanguages` stays `["en"]`, so the translated pages are built noindex until Yuki adds a language. Translator: ChatGPT (Codex), draft PR #39. Reviewer: Claude (main account), same method as Brazil with the strict counting rule from the start.

Method: mechanical checks (translation_check 0 errors in every language; translation_numbers again proposed only the literal menu price "$38.600" and the numbered legal provisions "2.3" / "2.12", rejected as before) -> one full-fidelity reviewer per language over all 21 guides and country.json, using the Brazil misreading list -> one fresh reviewer per language: 150-row residual sample (seed `6631`, drawn after the fidelity fixes; acceptance at most 5 real errors, at most 1 booking-critical; every meaning change counted) plus a sweep of every short field and of the hard sentences found in any language. All 14 failed that sample, so every language got a second full review by a new worker and a new sample (seed `7742`). Swedish and Dutch failed 7742 on the booking-critical limit only and passed a third sample (seed `9133`). A last cross-language check of seven recurring strings fixed 12 more strings (da, no, de, cs).

| Language | Fidelity fixes (booking) | Sample 6631 | 2nd full review (booking) | Sample 7742 | Result |
| --- | ---: | --- | ---: | --- | --- |
| de | 77 (20) | 12 (3) fail | 30 (6) | 2 (0) | pass |
| fr | 41 (19) | 12 (1) fail | 40 (5) | 3 (1) | pass |
| it | 58 (17) | 8 (1) fail | 54 (14) | 3 (0) | pass |
| es | 55 (28) | 10 (2) fail | 70 (3) | 2 (0) | pass |
| sv | 46 (10) | 10 (2) fail | 47 (12) | 2 (2) fail; 9133: 0 (0) | pass |
| nl | 47 (7) | 8 (2) fail | 59 (6) | 5 (4) fail; 9133: 1 (0) | pass |
| da | 40 (11) | 19 (3) fail | 101 (22) | 2 (1) | pass |
| no | 44 (9) | 9 (4) fail | 70 (19) | 2 (0) | pass |
| fi | 53 (13) | 12 (3) fail | 45 (5) | 0 (0) | pass |
| pl | 61 (14) | 9 (0) fail | 45 (13) | 1 (0) | pass |
| pt | 67 (15) | 8 (2) fail | 42 (9) | 5 (1) | pass (at limit) |
| cs | 60 (7) | 20 (10) fail | 53 (8) | 1 (1) | pass |
| hu | 58 (18) | 10 (1) fail | 72 (10) | 4 (1) | pass |
| ro | 57 (40) | 11 (2) fail | 61 (16) | 1 (1) | pass |

Recurring misreadings (check these in the next country): "before taxes / VAT / loading fares / the international flight" rendered as a time instead of "excluding"; "closes on Mondays, including holiday Mondays" widened to every public holiday; "closes on Mondays and on Tuesdays after a public holiday" rendered so both days depend on the holiday; "starting fare" calqued as a flag-fall or initial price; the metro "COP 4,400 for the bearer/occasional profile" read as the card price instead of the fare per ride; Canada "says to / directs ... by air" softened to "recommends"; directions added to neutral items (COMBUSES "San Diego airport service", "Rionegro transfer", "private airport transfer", "Book airport and evening rides"); "shared room" / "for two sharing" / "two-bed room" read as a dorm, a bed type or a price per bed; "the outbound car ... confirm the return fare" read as the ride back; "ride home / journey home" (to the hotel) read as the trip home from Colombia; "in either direction" / "on either system" read as a total for both; "match driver and vehicle to the booking" weakened to "compare"; "stay outside the stadium area" read as lodging outside it; "a restaurant stop around the gate" read as gate hours; Villa Alta's second floor moved onto the entrance; "Ask your carrier how to collect the card before boarding" with "before boarding" on "ask"; "Feria" as a trade fair; "commercial centre" as a shopping mall; "Bocagrande towers" as fortress towers; "exposed fortification" (no shade) as unprotected; "crab rice, made with coconut rice" as two rices; "Christmas services" as church services; "after dark" as dusk; "London return" as the flight back to London; short fields dropping "compare", "right", "dates", "main", "Colombia's", "verifiable entrance", "emergency", "staffed", "safer", "passport eligibility", "entry fees" and "plan an island stay".

English edits made during the review (meaning unchanged): `best-time-colombia` faqs[3].a and sources[5].supports and `colombia-7-days` sections[2].paragraphs[0] and sources[21].supports now say "including holiday Mondays" instead of the ambiguous "including public holidays" (the museums close every Monday, also when it is a holiday), as the Gold Museum lines already did. `cartagena` sections[2].paragraphs[0] "Villa Alta’s Centro entrance is on the second floor" now reads "Villa Alta in Centro is on the second floor", matching where-to-stay (the property occupies the second floor). Open: "second floor" is translated literally; if the property means the Colombian "segundo piso" (one floor above the ground floor), European readers may count one floor too many. Recheck against the property page before publication.


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/colombia/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-colombia | 731 | 2,525 | 9 | 6 | 23 | 8.5 |
| first-trip-colombia | 528 | 2,544 | 9 | 6 | 49 | 8.0 |
| colombia-trip-cost | 1,428 | 2,347 | 7 | 5 | 47 | 8.5 |
| where-to-stay-colombia | 522 | 2,523 | 8 | 6 | 51 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/colombia/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| barranquilla | 384 | 2,318 | 8 | 5 | 37 | 6.5 |
| bogota | 569 | 2,336 | 8 | 6 | 33 | 8.0 |
| cartagena | 489 | 2,297 | 7 | 6 | 38 | 6.5 |
| medellin | 564 | 2,332 | 8 | 6 | 31 | 7.2 |
| salento-and-cocora | 410 | 2,077 | 7 | 6 | 27 | 6.0 |
| san-andres | 523 | 2,335 | 8 | 5 | 27 | 7.5 |
| santa-marta | 514 | 2,274 | 7 | 6 | 28 | 6.5 |
| tayrona | 797 | 2,093 | 7 | 6 | 20 | 6.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): Medellín plan and a Laureles base; San Andrés base; Cartagena fourth night for the islands; Arví and Museo de Antioquia replace MAMM in the budget; Santa Marta airport fare; Salento earthquake line; totals recomputed (all four guides).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/colombia/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-colombia | 401 | 1,997 | 7 | 6 | 27 | 8.0 |
| colombia-10-days | 722 | 3,573 | 11 | 6 | 83 | 8.5 |
| colombia-7-days | 716 | 3,288 | 11 | 6 | 65 | 8.5 |
| festivals-and-events-colombia | 483 | 2,120 | 7 | 6 | 39 | 7.5 |
| food-colombia | 377 | 2,233 | 7 | 6 | 44 | 8.5 |
| health-and-safety-colombia | 861 | 2,462 | 9 | 6 | 20 | 8.5 |
| money-colombia | 397 | 1,881 | 9 | 6 | 33 | 7.5 |
| solo-female-travel-colombia | 414 | 2,251 | 8 | 5 | 34 | 7.0 |
| transport-colombia | 624 | 2,534 | 8 | 6 | 45 | 8.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): first-trip and trip-cost give the itineraries' totals (ten days COP 2,780,000 / 4,480,000 / 6,250,000 a person, seven days 1,860,000 / 2,870,000 / 3,580,000); COMBUSES airport bus 35 to 45 minutes (first-trip, medellin, where-to-stay); Monserrate not on the first day at altitude (first-trip); Bogotá-Cartagena about 1 hour 30 minutes and FICCI 6-11 April 2027 (cartagena); El Ocaso tour COP 70,000 (salento-and-cocora); yellow-fever line as in health-and-safety (san-andres); Teyuna closure 1-15 October (santa-marta); Casa Deco's room named (where-to-stay).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check colombia cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 0/0. The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Hungarian (hu) held overlays, 2026-12-06

1 Hungarian overlays of the current English (colombia-trip-cost) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).

## Family, SIM/eSIM and day-trip guides · 8 December 2026

Five new planning guides, English plus 14 languages, published together: `family-colombia`, `connectivity-colombia`,
`day-trips-from-bogota`, `day-trips-from-medellin`, `day-trips-from-cartagena` (branch `claude/project-thread-rqt4to`).

- **Stay22:** family and day-trip guides carry `hotelBases` copied from `where-to-stay-colombia` (Usaquén, El Poblado,
  Getsemaní; La Candelaria + Usaquén; El Poblado + Laureles; Walled city + Getsemaní). The SIM guide gets the generated
  first-nights box (`connectivity` added to `FIRST_NIGHTS_RE`; shared rule for all eleven countries, 8 December 2026).
- **English:** written by five separate writers; independent fact check (34 fixes: Villa de Leyva return coaches, Chicaque
  13:00 entry limit, yellow-fever rule per Resolution 691/2025, Maloka 9-11 December closures, Claro roaming, pier fee
  COP 18,000); one blind score (family 7.5, SIM 7, Bogotá 8, Medellín 7.5, Cartagena 7.5; 39 findings) as the contract;
  one editing round plus one sentence; closed by checklist (all five pass).
- **Open gaps stated in the text:** Parque Explora prices (Cloudflare), Tigo December prices and store list
  (tigo.com.co behind Cloudflare), Guatavita fee/hours only from Colparques (CAR site unreachable), Guatapé boat price,
  last buses back from Santa Fe de Antioquia and Jericó, Playa Blanca taxi fare.
- **Translations:** Claude Sonnet, one translator per language; independent full fidelity read per language and an
  acceptance sample of 150 rows (110 long + 40 short): every language 0 serious errors (seeds: de 7123, fr 7413,
  it 7311, es 7042, sv 7342, nl 7042, da 7417, no 7042, fi 7042, pl 7311, pt 7137, cs 7451, hu 7421, ro 7451).
  Cross-language pass over the watch-list: 67 fixes (deadlines "by 15:00/16:00" as at the latest, "Canada's entry
  charge" as the charge for Canadians, hu round trip for "each way", fi Cívica card cost).
- **Other guides to fix later (not changed here, translations would go stale):** `medellin` (Sotrasanvicente to Guatapé
  now COP 25,000), `cartagena`, `colombia-10-days`, `transport-colombia` (La Bodeguita charge is the COP 18,000 pier fee),
  `first-trip-colombia`, `colombia-7-days`, `colombia-trip-cost` (Tigo 3.5 GB COP 15,000 terms ended 30 November 2026),
  `bogota`/`transport-colombia` (Guatavita buses leave from the Terminal del Norte), `health-and-safety-colombia`
  (Canada's Antioquia line; Germany advice date; MinSalud lists San Andrés as high risk for yellow fever).

### Paused 8 December 2026 (Yuki asked all threads to stop) · how to resume

- Branch `claude/project-thread-rqt4to`, draft PR #124 (not marked ready, not merged). main was merged in at 910a2b2.
- Done: English written, reviewed and closed by checklist; 14 languages translated, checked (all pass) and marked
  `published`; registry entries `published`. Local build passed after the main merge; `validate.py` passed before the
  main merge (3831 pages) but its run after the merge was stopped unfinished.
- Next: merge the latest main again, run `cd site && python3 generate.py --origin https://latamvela.com && python3
  ../tools/validate.py --origin https://latamvela.com` and the unit tests, push, mark PR #124 ready (starts the one CI run),
  merge when green, then check the five guides live in en and a few other languages (Stay22 boxes present).

## 2026-12-12 · Targeted corrections to ten published guides

Draft for main from `64ebef86`, branch `fix/colombia-facts-dec12`, content commit `62330e40`.
Only the changed slots in English and the 14 published languages were refreshed. No publication or site settings changed.

- **Medellín.** [Sotrasanvicente](https://www.sotrasanvicente.com/en/guatape/) lists COP 25,000 each way, 06:00 first, 19:30 last back. The [terminal](https://terminalesmedellin.com/destinos/guatape/) still gives COP 22,000. Use the operator's return timetable and fare for both legs. Two fares and the existing COP 35,000 climb give COP 85,000. Sotrapeñol's entry only documents the outbound fare.
- **Cartagena, ten days and transport.** [Corpoturismo's circular](https://corpoturismo.com/documentos/696/descargar) of 23 December 2025 sets the passenger pier charge at COP 18,000 from 1 January 2026. The Rosario park fee is separate at COP 13,500 under Resolution 551. Add one pier charge to the Cartagena subtotal of COP 155,500 for COP 173,500. The optional island extension stays outside the ten-day total. The [park](https://www.parquesnacionales.gov.co/nuestros-parques/pnn-corales-del-rosario-y-de-san-bernardo/) prohibits boarding at Playa Blanca for other sectors.
- **Bogotá and transport.** [Flota Valle de Tenza](https://www.flotavalledetenza.com/destinos-y-horarios/bogota-guatavita/) departs from Terminal Satélite del Norte for Guatavita. The earlier directions to Zipaquirá concern a different route. In best-time, a clear morning is an alternative if rain is forecast for the afternoon. [Monserrate](https://monserrate.co/es/preparar-visita/) recommends arriving after 15:00 for shorter queues. This advice concerns mechanical transport.
- **Cost, seven days and first trip.** [Tigo's December terms](https://discovery-content-co.tigocloud.net/uploads/PAQUETES_SUSCRIPCIONES_Y_FAVORITOS_PREPAGO_01_31_Diciembre_2026_606f71efed.pdf), pp. 1–2, apply 1–31 December 2026. COP 15,000 per active prepaid line with sufficient credit, 3.5 GB, up to 10 days from purchase confirmation by SMS or exhaustion. Two lines still cost COP 30,000. The undated comparison page gives seven days. Recheck at purchase and after expiry.
- **Health and safety.** [Canada](https://travel.gc.ca/destinations/colombia) updated 9 December, including the limits in Antioquia. [Germany](https://www.auswaertiges-amt.de/de/service/laender/kolumbien-node/kolumbiensicherheit-201516) unchanged since 4 December. San Andrés and Providencia were already high risk in the March table. Corrected the [Circular 012](https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=178630) citation to section 1, list item 13, and checked §2.3.1.4.3 on vaccination ten days before travel. The March municipal PDF could not be reopened (proxy 403). Later changes to that table and individual checks remain unverified.

All cited readings above were on 12 December 2026. Independent comparison of the changed English and translations covered 45 IDs per language, 630 translated strings. Fixes included Polish fare direction, Spanish arrival origin, German and Polish air access, pier terminology and the boarding prohibition. No external translation service. Targeted review only. No new whole-edition sampling.

No number suggestions, short strings or duplicates on changed IDs. Language and register hits were names in tables, prepositions and inflections. Final translation_check on 140 overlays had 0 errors. The 27 warning candidates on changed IDs included the Czech decade range, local number formats and lexical negation or exception cues. All ten article checks passed. Edition lint had zero errors and 20 compound-name warnings (DiDi, WhatsApp, TuLlave and TransMilenio). Build and PR-mode validate at https://latamvela.com passed with 4,276 pages, 4,156 indexable, 249 published articles and 312 translation warnings. Chromium at 390 px checked 150 local article pages and followed 30 Guatavita links. No checkout, live deployment or real-world operation was tested.

The claims check passed for all ten edited guides (933 current claims, 27 refreshed). The country-wide ledger lacks 437 earlier sentences in the five untouched family, day-trip and connectivity guides.
