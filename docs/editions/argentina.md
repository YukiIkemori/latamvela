# Argentina edition log

## 12 December 2026 · Translation precheck · Five new Argentina guides

Stage `translation-prechecked` on `codex/argentina-en-checklist-20261211`. This entry covers only
`family-argentina`, `connectivity-argentina` and day trips from Buenos Aires, Mendoza and Salta.
The English baseline is `66cff651`. **Do not deploy.** All 70 new overlays remain `translated`.
The five registry entries remain `drafted`. The inherited English `review.status` is `published`,
so the generator includes the five English pages in indexable output. The English checklist below
still applies, including the four unavailable Buenos Aires prices.

For each language, a reader other than the translator checked all 924 strings against English.
A second reader checked all 366 long strings, including sources, and booking conditions across guides.
A fresh judge sampled 150 of the 245 long non-source strings and 30 short strings using the seed shown.
The sample counts are findings before fixes. Each first draw passed the limits of five errors and one
booking-critical error in 150. Paired counts show total findings / booking-critical findings.
Extra fixes came from pattern checks outside the samples.

| Language | Strings | Full | Second pass | Seed | Long sample | Short / 30 | Extra fixes | Errors | Warnings |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 924 | 20/4 | 3/1 | 61120 | 3/0 | 0 | 0/0 | 0 | 21 |
| fr | 924 | 16/6 | 6/0 | 61121 | 1/0 | 0 | 2/0 | 0 | 17 |
| it | 924 | 22/8 | 2/0 | 61122 | 2/1 | 0 | 0/0 | 0 | 17 |
| es | 924 | 15/6 | 8/6 | 61123 | 1/0 | 0 | 0/0 | 0 | 11 |
| sv | 924 | 17/11 | 4/0 | 61124 | 3/0 | 0 | 0/0 | 0 | 12 |
| nl | 924 | 29/4 | 7/0 | 61125 | 0/0 | 0 | 2/2 | 0 | 2 |
| da | 924 | 41/5 | 1/0 | 61126 | 0/0 | 1 | 0/0 | 0 | 5 |
| no | 924 | 30/3 | 6/4 | 61127 | 1/0 | 0 | 1/1 | 0 | 6 |
| fi | 924 | 34/3 | 5/2 | 61128 | 2/0 | 0 | 0/0 | 0 | 10 |
| pl | 924 | 36/7 | 10/2 | 61129 | 4/0 | 0 | 0/0 | 0 | 17 |
| pt | 924 | 22/6 | 3/0 | 61130 | 0/0 | 0 | 0/0 | 0 | 6 |
| cs | 924 | 34/1 | 2/1 | 61131 | 4/0 | 0 | 0/0 | 0 | 27 |
| ro | 924 | 28/6 | 2/1 | 61133 | 1/0 | 1 | 0/0 | 0 | 0 |
| hu | 924 | 47/4 | 8/1 | 61132 | 1/0 | 1 | 2/0 | 0 | 12 |

Only these guides received number-format changes. Law and standard numbers and the Gol 1.6 model name
retain their identifiers. Readers checked the remaining warnings for negation, exclusivity and numbers,
including VAT abbreviations read as Roman numerals. Shortening checks found no missing text. Register,
language and duplicate flags came from inflections, place names and shared captions or names.
Cross-language checks covered transfers, breakfast VAT, admission rules, required documents, departure
times, return fares, prices per person and family totals. No known translation error remains open.

## 11 December 2026 · Family, SIM/eSIM and day trips · English checklist closed

Resume on `codex/argentina-en-checklist-20261211`. English content commit
`d0e39bdbb3c3f68579e97bacedf4f589229bae71` descends from the [8 December handoff](../handoff/argentina-family-daytrips-sim/README.md)
at `73ed8e4f`. The latest main checked was `64ebef86`. No merge or PR.
Use this entry in place of the old memo's immediate publication steps. **Do not deploy this branch.**
All five registry rows remain `drafted`, but the inherited `review.status` is `published` and the generator
uses that field. A local build therefore includes all five indexable English pages. No new overlays exist.
Keep the family guide's link to the Buenos Aires day trips out until the target is published with all languages.

The 8 December contracts were checked after the second and final edit round. A separate reader confirmed
all five passes without rescoring. Booking gaps follow the [English workflow](../english-workflow.md) and
the four Buenos Aires exceptions agreed on 9 December. No further editing round is due.

| English guide | Result and remaining limits |
| --- | --- |
| `family-argentina` | Pass. #7 adds JetSMART, Vía Bariloche and subte access. Aerolíneas Argentinas child fares and seating are still unconfirmed. #10–11 use Palermo dinners and a recalculated ARS 6,320,000 for four, excluding international flights and the Iguazú airport taxi. |
| `connectivity-argentina` | Pass. #2 names all three shops in Abasto Shopping. Hours are the mall's, with Movistar counter hours and services to check separately. #8 compares the data, duration and phone number with a local pack. Roaming depends on the home plan. |
| `day-trips-from-buenos-aires` | Pass. #1–4 state the gaps for the Areco coach, lunch and taxi, El Ombú and Buquebus. No assumed prices. The Areco operator and times, Buquebus terminal address and sailing details, public launch fares and bus 57 fare and timing remain unconfirmed. #8 retains the agreed hotel box. #15 concerns the existing entry guide and stays open there. |
| `day-trips-from-mendoza` | Pass. #4 keeps a city base for Uco. #6 adds bike hire and buses, #14 a second shared tour. #9 prices the car and mileage with a fuel quantity. Las Cuevas lunch, pump price and peso conversion remain open. Chains cost extra in winter. #8 and family #14 direct parents to check age 12 at booking because the park and decree differ. The under-16 trail limit remains unconfirmed. |
| `day-trips-from-salta` | Pass. #4 adds local meal, fuel and admission examples. Lunch in Cachi, Humahuaca and San Antonio de los Cobres and Cachi museum admission are extra. #5 separates road times from coach services. Exact fares and schedules including Balut need the counter. #7 adds San Lorenzo. #8 gives Quilmes admission and access, with distance from Cafayate still open. |

All other existing articles and the issues listed for them in the original handoff remain outside this change.
The next stage is a separate translation task. Wait for Yuki to start it.

Checks on the final English files (11 December). All five `article_check` runs passed. Argentina
`edition_lint` had 0 errors and 13 spacing warnings, including seven on WhatsApp and BA WiFi in the
connectivity guide. None of the five has expired or stale entries in the freshness scan. All 36 inline
and 32 related links point to guides published on main. Unit tests passed with one skip out of 373.
In Chromium at 390 and 1366 px, all five opened from the English Argentina hub on both local builds.
The 26 photos loaded, source and credit panels opened, Stay22 links had sponsored and noopener, and
there was no horizontal page overflow. No live bookings or full external URL sweep.

`generate.py` and `validate.py` with `--origin https://latamvela.com` passed for the branch (3,831 pages,
3,711 indexable) and a temporary, conflict-free preview with main (4,281 pages, 4,161 indexable).
The full validators reported 5,595 and 6,467 translation warnings respectively on existing content.

## Translation draft · 30 November 2026

Branch `codex/argentina-translation`. Source English commit `558569a588224a3f97e31439f3b52da8f8e6b636`. Compared all 21 English articles with main at `0ffee3b68a000feaa6ae2c7c52dff9f5ad489498`. Each language contains 21 translated article overlays and a country hub. The drafts use the stable-ID source packets. The normal site build retains its English-only publication controls. Local reader previews exercised the production overlay merge and renderer for every article and hub. The English data supplies any costSummary.

The cross-language checks cover ARS and foreign-currency comparisons, the nationality of the passport holder, departure country, destination, regional advisory scope, and per-person and shared prices.

All 294 article overlays and 14 country hubs rendered. Normal generate/validate passed with 420 pages, 244 indexable. Hungarian has three structural errors from two English clauses. The validator parses the child age range 4–11 as April dates and a 50-minute tour as a second ARS amount. The Hungarian states ages 4–11, a tariff ending 30 April 2027, ARS 37,000 and a 50-minute visit. These findings remain for independent review.

The structural checker and number-format patch check ran separately for every language. Structural warnings include lexical negation or number-expression candidates. Register and language detections are reported as candidates. Independent review and publication decisions remain pending.

| Language | Guides | Errors | Structural warnings | Number patches | Short | Register candidates | Other-language candidates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 21 | 0 | 6 | 0 | 0 | 0 | 0 |
| fr | 21 | 0 | 0 | 0 | 0 | 0 | 0 |
| it | 21 | 0 | 19 | 0 | 0 | 0 | 0 |
| es | 21 | 0 | 9 | 0 | 0 | 13 | 0 |
| sv | 21 | 0 | 3 | 0 | 0 | 0 | 0 |
| nl | 21 | 0 | 0 | 0 | 0 | 0 | 0 |
| da | 21 | 0 | 3 | 0 | 0 | 42 | 0 |
| no | 21 | 0 | 6 | 0 | 0 | 0 | 0 |
| fi | 21 | 0 | 9 | 0 | 0 | 0 | 0 |
| pl | 21 | 0 | 4 | 0 | 0 | 0 | 0 |
| pt | 21 | 0 | 9 | 0 | 0 | 0 | 0 |
| cs | 21 | 0 | 15 | 0 | 0 | 0 | 0 |
| hu | 21 | 3 | 6 | 0 | 0 | 42 | 0 |
| ro | 21 | 0 | 0 | 0 | 0 | 0 | 0 |

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 21 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `cc53dbd`. Merged in [PR #10](https://github.com/YukiIkemori/latamvela/pull/10) as `c1661ec` (c1661ec54d5153da38b228f437057ee151f750c3); translation starts from it.

**Measured first** ([audit](../precheck/argentina/audit.md)): verify 60 quotes (seed 20197), 40-claim recheck (seed 27177) 39/40 with 1 blocked.

**Full-text fact check of all 21 guides**, booking-critical guides (entry, health and safety, transport, first trip, money, Puerto Iguazú, cost, 7 and 10 days, Patagonia parks) a second time at depth. About 65 fixes: safety advice aligned with Canada and the UK in the national, city, stay and solo guides; cash limits on departure, minors' documents and conditional funds proof in entry and money; Iguazú foreign-visitor rate, early opening, slot and refund rules; Los Glaciares and Tierra del Fuego child rates, online-only and no-refund terms; Teatro Colón and ESMA concessions, closed days and hours; boat and train schedules written as their real frequency; two "N days" titles matched to their durations; Salta–Tilcara 176 km. Cost arithmetic of all three plans and the 7/10-day night counts recomputed: correct. 22 unused sources removed. The changed sentences have ledger verdicts: 392 claims, 274 ok, 112 general, 6 unverifiable, 0 problems.

**Photos and offers.** Photos rely on the precheck's opening of every Commons page and licence; the open question on artworks shown in photos stays with Yuki. Viator offers checked by product URL and title only (viator.com blocks scripts).

**Open items (check before booking stays in the text):** Aerolíneas fares and times and Circus/WuBook rates render by script; Hielo & Aventura boat rates; US advisory not readable by script (403); brazil-side visa rules for passports other than Canadian in the Iguazú guide.

## Stage 2 follow-up · 30 November 2026

**The seven outstanding items in seed 317355079 have primary-source support.** The original draw recorded 33 supported and seven pending. After the follow-up, all 40 have support and there are zero factual misses in that draw. The subsequent draw and release checks still have open items.

PR [#5](https://github.com/YukiIkemori/latamvela/pull/5) was open and draft on `codex/argentina-english` at `34e6574f79624e64114b9523c949e819443a0464` when this work resumed. The earlier HTTP 503 cleared and the original delivery was recovered on that branch. The revised articles and ledger are in `88e65098fa8e99789e6f9f0bc308aff129e0752d`. The earlier reports below retain their original results.

| Prior draw rows | Primary-source follow-up |
|---|---|
| 11, 20 | The [Ushuaia station](https://worldweather.wmo.int/en/json/859_en.json) reports mean daily maxima of 14.5°C in January and 4.2°C in June. Both guide sentences agree. |
| 12, 29 | The [Mendoza station](https://worldweather.wmo.int/en/json/856_en.json) gives January and June mean maxima of 32.3°C and 15.7°C, and a June mean minimum of 2.9°C. |
| 37 | The [Bariloche station](https://worldweather.wmo.int/en/json/858_en.json) gives January and June mean maxima of 22.6°C and 6.9°C. For all three stations the actual response gives 1981 and 2010 as the averaging period. The month and the minimum/maximum columns were read together. |
| 4 | The [airline search form](https://www.aerolineas.com.ar/) reproduced a two-adult Economy Base round trip on 30 January 2027 (AEP–MDZ) and 3 February (MDZ–AEP). The pre-purchase total was ARS 396,630, comprising ARS 233,590 fare, ARS 91,242.40 taxes and ARS 71,797.60 charges. The guide dates the quote to 29 November 2026. A direct link alone may not restore a selected fare. |
| 2 | The provider’s [Spanish ARS tariff](https://wolcenviajes.com/traslados) identifies a private car for up to three people from ARS 34,900 per vehicle between the airport and a central hotel. Its [English tariff](https://wolcenviajes.com/en/traslados/transfer-aeropuerto) displayed USD 22. The two guides and their ledger entries now link to the peso tariff. The ARS 69,800 round-trip allowance uses the listed one-way minimum twice. Dated availability remains open. |

**Fresh draw, seed 699738901.** The repository sampler drew 40 from 242 active sourced sentences. Independent readers found support for 37, zero factual contradictions, and three without fresh confirmation. Dates were added to the hotel and breakfast examples, the ledger was re-extracted, and the same seed was replayed against the final wording. The two revised row IDs appear below. The complete-sample gate remains open.

| Row | Item that could not be confirmed afresh | Evidence retained |
|---|---|---|
| 5 | Circus private double in Buenos Aires, 30 January–3 February 2027 | The saved provider screen identifies the date range, ARS 62,410 per night, room only and excluded VAT. The independent reader opened the booking page but did not reproduce its ARS price. The guide dates the quote. |
| 18 | El Federal breakfast, ARS 6,500 | The original menu reading records page 2 and the coffee-with-milk and two-medialunas set. The PDF could not be reopened reliably. The figure is identified as a November 2026 budget input. |
| 23 | AEP–MDZ flight schedule on 30 January 2027 | The saved airline result lists 18:20 to 20:20. The independent timetable check could not reload those times. The separately reproduced two-passenger price above does not certify departure time. |

The [Tienda León homepage](https://tiendaleon.com/) lists both directions of the airport coach routes, including normal and online prices. Six guides now use this working source. The budget totals are unchanged. The current ledger has 357 active rows (242 sourced, 111 editorial, four unresolved budget calculations or cross-references) and 144 resolved (91 fixed, five softened, 48 removed). Compared with the historical per-guide table below, the fixed count rose to 28 for the trip budget and four for the lodging guide. No other guide count changed.

<details>
<summary>Seed 699738901, final row IDs in draw order</summary>

| Row | Claim | Fresh check |
|---:|---|---|
| 1 | `argentina-trip-cost:3b6dc5dfb438` | Supported |
| 2 | `best-time-argentina:cf025da3a3f8` | Supported |
| 3 | `festivals-and-events-argentina:fa903f39f0c3` | Supported |
| 4 | `money-argentina:ecf8b53022d6` | Supported |
| 5 | `where-to-stay-argentina:6d1d1567d528` | Unavailable |
| 6 | `buenos-aires:2aa1c610223c` | Supported |
| 7 | `el-chalten:9cc0eb7ee27a` | Supported |
| 8 | `argentina-10-days:11f1aca445e7` | Supported |
| 9 | `festivals-and-events-argentina:9d94076e169d` | Supported |
| 10 | `entry-argentina:d29f1af16b7e` | Supported |
| 11 | `el-chalten:c9bfb65ca9ac` | Supported |
| 12 | `best-time-argentina:463baa89336d` | Supported |
| 13 | `puerto-iguazu:32856e371685` | Supported |
| 14 | `argentina-7-days:fc5b3f08da64` | Supported |
| 15 | `el-calafate:fd57e6b5bf39` | Supported |
| 16 | `ushuaia:1dc311565924` | Supported |
| 17 | `where-to-stay-argentina:d6a557ad7b1a` | Supported |
| 18 | `argentina-trip-cost:781dd59e34f3` | Unavailable |
| 19 | `salta-and-jujuy:533b2a36e713` | Supported |
| 20 | `argentina-7-days:4b5497b3a733` | Supported |
| 21 | `puerto-iguazu:b46f921d4eeb` | Supported |
| 22 | `food-argentina:948c525a1ef7` | Supported |
| 23 | `argentina-7-days:b246cb0927aa` | Unavailable |
| 24 | `health-and-safety-argentina:5adced795488` | Supported |
| 25 | `argentina-trip-cost:00d6d047256c` | Supported |
| 26 | `el-chalten:93cfc653ddd5` | Supported |
| 27 | `salta-and-jujuy:8e38a4e666fd` | Supported |
| 28 | `el-calafate:5ca8b9aa3880` | Supported |
| 29 | `argentina-trip-cost:46136ae42860` | Supported |
| 30 | `argentina-10-days:2ca61f92ee4d` | Supported |
| 31 | `argentina-trip-cost:009df1a97af9` | Supported |
| 32 | `argentina-trip-cost:b33e985c4d07` | Supported |
| 33 | `buenos-aires:a7fec2b03500` | Supported |
| 34 | `health-and-safety-argentina:1f38998a8cfe` | Supported |
| 35 | `entry-argentina:0c6c8f34ad80` | Supported |
| 36 | `best-time-argentina:653ae042621f` | Supported |
| 37 | `first-trip-argentina:fc5b3f08da64` | Supported |
| 38 | `ushuaia:51227dac1479` | Supported |
| 39 | `entry-argentina:be245f11432a` | Supported |
| 40 | `mendoza:3fda93260048` | Supported |

</details>

### Follow-up validation and acceptance items

- Production generation and validation with origin `https://latamvela.com` produced 91 pages, zero indexable pages and zero published articles. All 21 private article renders passed in the reader template and at 390 px in Chromium, including source and credit panels and the two itinerary maps. Argentina remains hidden with noindex.
- The full unit suite ran 343 tests with one existing skip. The claims checker returned zero problems. Edition lint reported zero errors, warnings or informational issues. The literal-quote verifier matched 31 of 40 on the final extraction. The manual draw above includes checks of the underlying tables and PDFs.
- All 21 release-only article checks still flag the outstanding reviewer-owned `factCheckedOn` field. Seven live-link probes failed: 403 for the two Nominatim city searches, the provincial Vendimia press release and the Ushuaia tourism homepage; 404 for Tierra Mayor’s lamb experience and the Mendoza gastronomy-plan PDF; no response for the El Federal menu PDF. The independently accessible national Vendimia source remains in the festival guide.
- Photo approval is outstanding for depicted artworks, including the Plaza España sculptures and tiles, and the eleven Commons records identified below. Previously checked licences and credits cover the photographs themselves. The same-date Mendoza room, international flights and 2027 tour and ticket inventory remain open as detailed in the original report.

## English draft

29 November 2026 · `english-drafted` · branch `codex/argentina-english` · base `881e9586`.

The edition has eleven practical guides, eight destination guides and two mapped itineraries. The website remains hidden and noindex. The 84 distinct licensed photographs each have full and responsive WebP versions. Five optional Viator placements use four distinct public product listings. Their terms and current sale status need an acceptance check.

## Read first

- [Article selection and regions](../argentina-plan.md)
- [Writing brief and source scope](../argentina-writing-brief.md)
- [Writer’s checks, initial scores, revisions and open items](../runbooks/argentina-handoff-english.md)
- [English claims ledger](../precheck/argentina/english-claims.json)

## Items identified by the writer (superseded by the independent findings below)

Reopen the passport chart, medical cover and declaration guidance, park tariffs and Argentine card rules. Confirm the nine-night itinerary’s international and domestic booking totals, Mendoza airport transfers and the hostel’s private-room rates and age range. The mid-range subtotal is about ARS 1,430,000 per person sharing before listed extras. Confirm the organisers’ 2027 performance programmes. Automated URL checks could not read selected JetSMART, Huentala, Nominatim and city prosecutor pages. The blind scores precede the revision and acceptance remains pending.

## Independent English precheck

29 November 2026 · **Stage 2 open.** Existing draft PR [#5](https://github.com/YukiIkemori/latamvela/pull/5), `codex/argentina-english` into `main`. GitHub and a fresh clone agreed on writer head `58bb2620f204a12f577b1a4cc1afda3280f38261`. No earlier precheck was present on that branch or the PR timeline. Independent checks began from the 21 English JSON articles and original sources. The production build hides the country’s guides and itinerary maps.

### What changed for a traveller

- **Arrival and stay.** Declare the combined value of cash, bearer negotiable instruments and precious-metal coins to customs on arrival, including exactly USD 10,000 equivalent per traveller. The threshold for a non-emancipated child under 16 is USD 5,000. Customs issues OM 2249-A. Articles 2–4 govern departure and article 9 sets separate transit conditions. The entry guide separates the ordinary-passport waiver, British passport validity, health insurance, implementation of the medical declaration, tourist-visa fee and final ten-day extension window. The government fee table gives ARS 10,000 or 20,000 for the standard tourist extension depending on nationality group. [ARCA resolution, articles 1, 5, 6](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-5659-2025-410456/texto) · [Migraciones](https://www.argentina.gob.ar/migraciones/turistas).
- **The nine-night round trip.** The mobile map and hotel summary now read Buenos Aires 4 nights → Mendoza 4 → Buenos Aires 1. The airline displayed the same two adults and Economy Base cabin throughout the 30 January/3 February 2027 AEP–MDZ return. Fare ARS 233,590, taxes ARS 91,242.40 and charges ARS 71,797.60 sum to ARS 396,630. A personal item is included. The Buenos Aires coach routes have distinct list and online rates. The Mendoza car starts at ARS 34,900 per vehicle each way for up to three passengers. No reservation was placed.
- **Accommodation and budget.** Circus displayed ARS 65,175 per private double per night for 26–30 January and ARS 55,300 for 3–4 February. Five nights add to ARS 316,000, room only, with 21% VAT excluded on screen. Hostel Plaza returned zero rooms for two on 30 January–3 February. Other hotel search failures do not establish that the hotels are full. The mid-range priced items for two total ARS 2,808,155 before the buffer. Adding ARS 280,816 gives ARS 3,088,971. Four Mendoza room nights and breakfasts, applicable lodging taxes, international flights, insurance and extra bags are outside that figure. The budget no longer uses a restaurant in Junín as a Buenos Aires city price. City meal baskets use Felisa in Colegiales.
- **Park and excursion decisions.** At Iguazú, the Argentine park removed the Devil’s Throat walkways in August 2026. Upper and Lower circuits provide the planning basis until a reopening notice. The normal train time does not establish access. Turisur publishes separate boat, transfer, park and pier charges. The Puerto Pañuelo boarding fee is ARS 7,600. At El Chaltén, northern trails require poles and crampons May–September. Tierra del Fuego’s Costera walk is a November–April outing. A shared guided El Calafate walkway day is priced at ARS 85,000 per adult aged 12+ through 30 April 2027, excluding admission, lunch and boat. [Iguazú access notice](https://www.argentina.gob.ar/noticias/parque-nacional-iguazu-abierto-todo-el-ano) · [Walkway excursion](https://turismocalafate.com/excursiones/glaciar-moreno-con-guia/).
- **Advice and events.** Canada gives normal precautions nationally and heightened caution for Greater Metropolitan Buenos Aires and Rosario. Its tri-border advice includes crossing before nightfall. France names Caminito, the areas near Retiro and Constitución stations at night, and unlit paths in Mendoza’s General San Martín park. The UK guidance covers express kidnapping and spiking. German guidance identifies snow closures on the Cristo Redentor route from May to September. Mendoza’s main 2027 Vendimia show is 6 March with a repeat on 7 March. The Tango BA preliminary cutoff is distinct from an audience date for the final. [Canada](https://travel.gc.ca/destinations/argentina) · [France](https://www.diplomatie.gouv.fr/fr/information-par-pays/argentine/conseils-aux-voyageurs-securite) · [Germany](https://www.auswaertiges-amt.de/de/service/laender/argentinien-node/argentiniensicherheit-201326) · [UK](https://www.gov.uk/foreign-travel-advice/argentina/safety-and-security) · [Vendimia](https://www.argentina.travel/novedades/que-hacer-en-mendoza-durante-la-vendimia-2027).
- **Reader wording and later translations.** Keep “or more”, “per person” and the minor’s emancipation condition together. Distinguish a room rate from a per-person price and a vehicle price from a passenger ticket. A departure outside the tariff period has no quoted price. Keep the return to Buenos Aires as a separate hotel night. The San Telmo walk starts at Plaza Dorrego and its dinner ends downtown on Avenida Corrientes. Guide scope, lodging and food-box placement were checked in the article template.

### Photographs

All 84 article placements were compared with 84 local images and their original records, 63 on Wikimedia Commons and 21 on Flickr. One Flickr photo page returned an error body with status 200. Flickr’s public oEmbed record identified the same ID, author, place and licence. The sources showed 82 Creative Commons licences or dedications (including one CC0) and two releases into the public domain. Ten named credits were corrected. Of 51 pre-4.0 CC records, 42 display the supplied title and nine identify the Commons filename because a separate creator-supplied title could not be confirmed. `mendoza-4` depicts **Plaza España**, independently identified from the fountain, figures and tiled frieze. No identical IDs, source or derivative hashes were found. No pair of perceptual hashes had distance ≤10. Two Obelisco views remain compositionally similar. [Mendoza city’s description](https://prensa.ciudaddemendoza.gob.ar/2017/04/10/plaza-espana/).

Photo approval remains open for rights in depicted artworks, notably the Plaza España sculptures and tiles. A Commons panorama notice appears on these 11 records: first-trip-argentina-2 and -4, money-argentina-1 and -4, health-and-safety-argentina-1, solo-female-travel-argentina-1, where-to-stay-argentina-2, food-argentina-1, buenos-aires-1, argentina-7-days-3 and argentina-10-days-4. Review the depicted subject where relevant; a notice alone does not establish a rights violation. [Argentine copyright law](https://www.argentina.gob.ar/normativa/nacional/ley-11723-42755/actualizacion).

### Claims ledger

The writer’s extraction had 330 rows. The post-fix extraction at `cd7d91e` has 357 unique active rows. Each old row was retained, corrected, narrowed or removed, and newly worded rows were extracted again. Some sentences changed in more than one pass. The 141 resolved rows therefore include intermediate wording. The four active `unverifiable` rows all concern multi-provider budget calculations or their cross-reference. The component prices and arithmetic were checked separately. A single supplier does not publish those totals.

| Guide | Active | Sourced | Editorial | Unverifiable | Fixed | Softened | Removed |
|---|---:|---:|---:|---:|---:|---:|---:|
| argentina-10-days | 24 | 10 | 14 | 0 | 5 | 0 | 0 |
| argentina-7-days | 26 | 13 | 13 | 0 | 4 | 0 | 1 |
| argentina-trip-cost | 39 | 27 | 9 | 3 | 26 | 0 | 10 |
| bariloche | 15 | 11 | 4 | 0 | 4 | 0 | 1 |
| best-time-argentina | 23 | 15 | 8 | 0 | 3 | 0 | 1 |
| buenos-aires | 16 | 13 | 3 | 0 | 4 | 0 | 1 |
| el-calafate | 17 | 11 | 6 | 0 | 0 | 1 | 4 |
| el-chalten | 13 | 10 | 3 | 0 | 3 | 0 | 2 |
| entry-argentina | 17 | 15 | 2 | 0 | 7 | 0 | 4 |
| festivals-and-events-argentina | 16 | 10 | 6 | 0 | 4 | 0 | 5 |
| first-trip-argentina | 13 | 7 | 5 | 1 | 3 | 0 | 1 |
| food-argentina | 7 | 5 | 2 | 0 | 7 | 0 | 2 |
| health-and-safety-argentina | 10 | 8 | 2 | 0 | 1 | 0 | 4 |
| mendoza | 19 | 10 | 9 | 0 | 3 | 3 | 0 |
| money-argentina | 10 | 6 | 4 | 0 | 1 | 0 | 3 |
| puerto-iguazu | 21 | 17 | 4 | 0 | 3 | 0 | 1 |
| salta-and-jujuy | 11 | 7 | 4 | 0 | 1 | 1 | 1 |
| solo-female-travel-argentina | 8 | 6 | 2 | 0 | 2 | 0 | 1 |
| transport-argentina | 20 | 15 | 5 | 0 | 3 | 0 | 2 |
| ushuaia | 17 | 12 | 5 | 0 | 1 | 0 | 2 |
| where-to-stay-argentina | 15 | 14 | 1 | 0 | 3 | 0 | 2 |
| **Total** | 357 | 242 | 111 | 4 | 88 | 5 | 48 |

All 118 editorial rows in the first audited revision were read separately. The sweep clarified the consular waiver list, the Iguazú border wording, public holidays, the dorm bathroom, the air gateways, the named market and the restaurant example. The final checker reports no ledger errors and flags the editorial percentage in 12 guides. The 111 remaining editorial rows include suggested stays, route order, questions and reader choices. [Sentence-level ledger](../precheck/argentina/english-claims.json)

### Validation and remaining booking checks

- Normal generation and validation from `site/` with origin `https://latamvela.com` produced 91 HTML pages, zero indexable, zero published articles. The English landing page exists, the 21 article URLs and the sitemap are absent, and the wildcard hosting header is noindex. All 21 separate private renders used the real reader template. At 390 px Chromium loaded the photographs, unfolded source and credit panels, and showed both itinerary maps without horizontal overflow. No publication or acceptance fields were set.
- 343 unit tests ran, including one existing skip. Every individual article release check returned exit 1 solely for the missing reviewer-owned `factCheckedOn`. Structural and voice lint returned 0 errors, 0 warnings and 0 informational messages. On the initial link pass two JetSMART pages and two Nominatim lookups returned 403, and Huentala returned 406. The final link probe at the reviewed revision returned 146 upstream 503 responses and one transport failure (El Federal PDF). This run cannot certify a clean live-link check.
- The matched London–Buenos Aires ticket, all nine hotel comparisons, Mendoza’s available four-night double and applicable taxes remain open. The hotel alternatives yielded 403, CAPTCHA, a JavaScript-only or unsuccessful date search, or upstream 503. The dated Circus room and the explicit Hostel Plaza zero-inventory result are the positive observations. The Mendoza room gap remains outside the peso total. Iberia’s May example is a different trip.
- No confirmed 2027 reopening date for the Argentine Devil’s Throat walkway, dated return fare for the Iguazú bus, dated Salta–Tilcara coach fare or verified seat for the desired Turisur sailing. The El Calafate walkway excursion does not supply a transfer quote combining the walkways with the Safari Náutico pier. The glacier boat’s dated adult fare remains open. For Ushuaia the calendar offered 15 January 2027 at 09:30 but did not show a final itemised price. Canoero’s 2026 tariff has contradictory port-fee wording. A future trail calendar is not evidence of safe conditions on a particular day.
- Recheck dated tastings and live sale of the four optional commercial products behind five placements. The Tango BA audience schedule and Gualeguaychú ticketed programme could not be substantiated from reopened organiser pages. The latter timed out or returned 503; the municipal news pages returned 403. Finder snippets were not used for dates. Photo rights inquiries are listed above. Final acceptance, merge and publication remain pending.


### Independent samples and delivery

| Source revision | Seed | Reopened and supported | Misses | Fresh confirmation unavailable |
|---|---:|---:|---:|---:|
| `77e699662d6aecb44b0139fa796a04f5a599449d` | 866437585 | 33 | 3 | 4 |
| `af0175d1ada6f326b84ada8fb047fb19910de719` | 317355079 | 33 | 0 | 7 |

Each draw used the repository sampler on all 242 active `ok` rows at its specified revision. A fresh reader considered the entire sampled sentence and its source. The first draw missed mandatory reporting 15 minutes before the inter-airport bus, the same-park restriction on the second visit within 72 hours, and the evidence and label for a buffered multi-provider trip total. All three were corrected. At the second draw, five WMO rows and the two-adult airline price matched earlier primary-source records but could not be freshly retrieved. The reopened airport-car listing showed USD and the vehicle terms, without the cited peso rate. The second draw therefore remains incomplete. The pier description was supported by the current official port and park pages; those pages now replace the less stable tourism-homepage citation.

The literal-quote script found 0/40 for each seed during the local upstream outage. These are transport and text-extraction results; the independent judgements are recorded below. The four unresolved rows in the active ledger and the seven unsuccessful fresh sample reopens measure different things.

<details>
<summary>Per-row independent outcomes in draw order</summary>

| Row | Seed 866437585 | Outcome | Seed 317355079 | Outcome |
|---:|---|---|---|---|
| 1 | `puerto-iguazu:3600dfc96d2e` | Supported | `puerto-iguazu:24fb8950df1b` | Supported |
| 2 | `buenos-aires:bcbb20a8c5f4` | Supported | `transport-argentina:d973fd0200b8` | Unconfirmed |
| 3 | `entry-argentina:7ae95cad8ebd` | Supported | `mendoza:3b08dd8be59b` | Supported |
| 4 | `where-to-stay-argentina:655dc98d7997` | Supported | `argentina-trip-cost:b65c7a03bcd5` | Unconfirmed |
| 5 | `bariloche:2635eb82c427` | Unconfirmed | `argentina-trip-cost:16136c460996` | Supported |
| 6 | `buenos-aires:f6a6012361e5` | Supported | `puerto-iguazu:188e4e0d8a72` | Supported |
| 7 | `where-to-stay-argentina:d6a557ad7b1a` | Supported | `argentina-10-days:fc5b3f08da64` | Supported |
| 8 | `argentina-10-days:96e9446bfcd0` | Supported | `bariloche:4c72506a66c9` | Supported |
| 9 | `first-trip-argentina:7bc6acc63343` | Supported | `food-argentina:7e4b8f111838` | Supported |
| 10 | `where-to-stay-argentina:f40639235d74` | Supported | `first-trip-argentina:96e9446bfcd0` | Supported |
| 11 | `where-to-stay-argentina:d5471c97e27d` | Supported | `best-time-argentina:2f11ee7cb00a` | Unconfirmed |
| 12 | `argentina-10-days:624d9a2d8cc1` | Supported | `best-time-argentina:97829ff1c8ec` | Unconfirmed |
| 13 | `health-and-safety-argentina:5adced795488` | Supported | `ushuaia:6146afd2149f` | Supported |
| 14 | `transport-argentina:4ff53780cad1` | Miss | `bariloche:9e0453ebd774` | Supported |
| 15 | `argentina-trip-cost:ae45ec1337e1` | Supported | `puerto-iguazu:8e8820ea617b` | Supported |
| 16 | `ushuaia:1dc311565924` | Unconfirmed | `el-chalten:5d8364c0471d` | Supported |
| 17 | `el-chalten:3d605b667a35` | Miss | `el-calafate:34877b58dc90` | Supported |
| 18 | `buenos-aires:2aa1c610223c` | Supported | `argentina-trip-cost:486b803ad240` | Supported |
| 19 | `argentina-trip-cost:8f1e40f733c1` | Supported | `argentina-7-days:4b5497b3a733` | Supported |
| 20 | `salta-and-jujuy:052d26d3170c` | Supported | `ushuaia:1dc311565924` | Unconfirmed |
| 21 | `food-argentina:3b08dd8be59b` | Supported | `argentina-trip-cost:ac68ec6927fa` | Supported |
| 22 | `argentina-trip-cost:844bb10ea8e3` | Miss | `buenos-aires:e3ae17bc0e54` | Supported |
| 23 | `argentina-trip-cost:b33e985c4d07` | Supported | `argentina-trip-cost:009df1a97af9` | Supported |
| 24 | `argentina-10-days:fc5b3f08da64` | Supported | `festivals-and-events-argentina:98da63d10bdd` | Supported |
| 25 | `argentina-10-days:2ca61f92ee4d` | Supported | `bariloche:776fe804e082` | Supported |
| 26 | `buenos-aires:8adf1aebf607` | Supported | `bariloche:06c168cc1321` | Supported |
| 27 | `argentina-trip-cost:2001a3440519` | Supported | `buenos-aires:893c94c7997e` | Supported |
| 28 | `puerto-iguazu:7ab13be42b59` | Supported | `entry-argentina:0c6c8f34ad80` | Supported |
| 29 | `first-trip-argentina:233b57496a0a` | Supported | `best-time-argentina:34c6847588ec` | Unconfirmed |
| 30 | `transport-argentina:2351bcee8b4b` | Supported | `ushuaia:51227dac1479` | Supported |
| 31 | `entry-argentina:d29f1af16b7e` | Supported | `solo-female-travel-argentina:732323ac7fa6` | Supported |
| 32 | `best-time-argentina:34c6847588ec` | Unconfirmed | `argentina-10-days:5251ad8aaf29` | Supported |
| 33 | `puerto-iguazu:5c47b71df5e9` | Supported | `best-time-argentina:44e191ae9a2e` | Supported |
| 34 | `el-calafate:34877b58dc90` | Supported | `buenos-aires:2aa1c610223c` | Supported |
| 35 | `salta-and-jujuy:533b2a36e713` | Supported | `health-and-safety-argentina:1cfcf3de1f8b` | Supported |
| 36 | `argentina-trip-cost:26baa8e5704b` | Unconfirmed | `argentina-trip-cost:111b14544f47` | Supported |
| 37 | `entry-argentina:da7cf018a2e0` | Supported | `bariloche:2635eb82c427` | Unconfirmed |
| 38 | `argentina-trip-cost:158d730b703e` | Supported | `argentina-trip-cost:753e582ace8e` | Supported |
| 39 | `puerto-iguazu:0f6a185f98c9` | Supported | `where-to-stay-argentina:f40639235d74` | Supported |
| 40 | `puerto-iguazu:b3c101af3add` | Supported | `festivals-and-events-argentina:4ca040e773cc` | Supported |

</details>

The audited content ends at `cd7d91eefb080552267ad0af6da8838a9804b678`. This log is the following documentation commit. One normal push from the dedicated checkout succeeded, advancing `58bb262` to `03668e17ebc002af2e887b429ed66ca9b1259bb0`. Subsequent Git requests from the same checkout returned HTTP 503 before receiving repository headers. The GitHub PR metadata still reported that earlier head, open and draft. The task reply records the final push outcome and the local delivery commit.

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.

## 2026-11-30 Translation precheck and review (Claude)

**Status: all 14 languages `reviewed`** (21 guide overlays each; `reviewedAt` 2026-11-30). `liveLanguages` stays `["en"]`, so the translated pages are built noindex until Yuki adds a language. Translator: ChatGPT (Codex), draft PR #35. Reviewer: Claude (main account), lean method as for Peru.

Method: mechanical checks (translation_check 0 errors in every language, translation_numbers 0 proposals, build + validate + unit tests green) -> one full-fidelity reviewer per language over all 21 guides and country.json -> one fresh reviewer per language: 150-row residual sample (seed `6121`, drawn after the fidelity fixes; acceptance at most 5 real errors, at most 1 booking-critical), plus a sweep of every short field (title, description, searchIntent, answer, FAQ questions, section and offer titles) and of the hard sentences misread in any language.

| Language | Fidelity fixes (booking) | Sample 6121 errors (booking) | Sweep fixes short + hard | Result |
| --- | ---: | ---: | ---: | --- |
| de | 23 (2) | 1 (0) | 5 + 0 | pass |
| fr | 48 (5) | 5 (1) | 4 + 2 | pass (at limit) |
| it | 32 (3) | 2 (1) | 2 + 5 | pass |
| es | 16 (1) | 3 (1) | 5 + 4 | pass |
| sv | 31 (5) | 2 (0) | 1 + 2 | pass |
| nl | 20 (1) | 2 (0) | 4 + 3 | pass |
| da | 19 (1) | 2 (1) | 4 + 3 | pass |
| no | 50 (6) | 1 (1) | 8 + 3 | pass |
| fi | 47 (4) | 4 (1) | 4 + 3 | pass |
| pl | 22 (4) | 5 (1) | 4 + 9 | pass (at limit) |
| pt | 27 (1) | 2 (1) | 6 + 3 | pass |
| cs | 30 (2) | 5 (1) | 3 + 2 | pass (at limit) |
| hu | 37 (2) | 4 (1) | 6 + 7 | pass |
| ro | 24 (5) | 1 (0) | 8 + 6 | pass |

Recurring misreadings (check these in Brazil and Colombia): a direction added to neutral transfers ("return airport transfer", "hotel transfers", "El Calafate airport transfers", "between Aeroparque and Pellegrini", "airport–central hotel transfer"); short fields dropping qualifiers and names ("Iguazú", "Lake", "glacier", "national", "timed", "one-way", "round trip", "return night", "alone", "city base", "evening return", "hotel address", "tradition"); "before collection of bags / before stops" meaning excluding; "The adult tariff is ARS 22,000" (the transfer's price) read as the boat fare; "national, provincial resident" park rates read as citizens' rates; "one-night visits" read as day visits; "the parade" read as Friday's Vía Blanca; "Its two heightened regional advisories" losing that they are Canada's; "the night-time park warning" made plural; "ride home" read as the journey home from the country; several country.json descriptions over 170 characters.

English edits made during the review (meaning unchanged, all 14 languages updated): first-trip `sources[4].supports` reworded ("ARS 37,000, 50-minute" was parsed by the checker as two ARS amounts and forced garbled translations); el-calafate `sections[2].paragraphs[1]` now states that the 30 April 2027 date covers both the adult and the child price (the date checker read "aged 4–11 through 30 April" as 4 and 11 April); festivals `sections[1].paragraphs[0]` names the Carrusel instead of "the parade".


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/argentina/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-argentina | 677 | 2,448 | 9 | 6 | 37 | 8.0 |
| first-trip-argentina | 479 | 2,045 | 8 | 6 | 46 | 7.5 |
| argentina-trip-cost | 1,056 | 2,350 | 7 | 5 | 36 | 7.5 |
| where-to-stay-argentina | 463 | 2,482 | 8 | 6 | 53 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/argentina/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| bariloche | 457 | 2,331 | 8 | 6 | 43 | 7.0 |
| buenos-aires | 564 | 2,319 | 8 | 6 | 33 | 8.0 |
| el-calafate | 474 | 2,346 | 8 | 5 | 38 | 7.5 |
| el-chalten | 437 | 2,164 | 8 | 6 | 26 | 7.5 |
| mendoza | 567 | 2,346 | 8 | 6 | 36 | 7.0 |
| puerto-iguazu | 556 | 2,308 | 8 | 6 | 42 | 7.5 |
| salta-and-jujuy | 477 | 2,304 | 8 | 6 | 41 | 6.5 |
| ushuaia | 514 | 2,350 | 8 | 5 | 35 | 7.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): El Chaltén three nights; new Salta and Ushuaia bases; El Calafate regular buses; Iguazú Brazilian side and Canada's 20 km advice (where-to-stay, first-trip, entry).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/argentina/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| argentina-10-days | 587 | 3,669 | 12 | 5 | 67 | 8.0 |
| argentina-7-days | 582 | 3,493 | 11 | 6 | 68 | 8.2 |
| best-time-argentina | 366 | 2,227 | 8 | 6 | 42 | 7.5 |
| festivals-and-events-argentina | 353 | 2,229 | 7 | 6 | 24 | 7.5 |
| food-argentina | 423 | 2,157 | 8 | 6 | 45 | 8.0 |
| health-and-safety-argentina | 506 | 2,523 | 9 | 6 | 25 | 7.5 |
| money-argentina | 461 | 2,344 | 9 | 6 | 37 | 7.0 |
| solo-female-travel-argentina | 419 | 2,074 | 8 | 6 | 19 | 7.0 |
| transport-argentina | 572 | 2,516 | 8 | 6 | 57 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): Pulpería board priced as the picada del piojo, ARS 60,000, so the ten-day totals are ARS 1,200,000 / 3,420,000 a person budget / comfort (trip-cost, first-trip, buenos-aires); December 2026 Bus Vitivinícola tariffs and the extras the ten-day itinerary adds (trip-cost, first-trip); Horcones ARS 15,000 and Confluencia ARS 66,000 under Decree 2596/2026 (mendoza); Cruce Andino at the operator's fares, USD 355 / 439 (bariloche); Tren a las Nubes altitude as in health-and-safety (salta-and-jujuy); an unsourced cash line cut (el-chalten).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check argentina cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 1/0. The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

14 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

8 Hungarian overlays of the current English (argentina-10-days, argentina-7-days, argentina-trip-cost, bariloche, entry-argentina, festivals-and-events-argentina, money-argentina, solo-female-travel-argentina) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: argentina-10-days, argentina-7-days, bariloche, transport-argentina, ushuaia.
## French wave 2 (2026-12-06, claude/fr-wave2)

3 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check argentina fr` 0 errors; marked reviewed, then published.

## Family, connectivity and day-trip guides published, 2026-12-12 (Claude, integration branch claude/project-thread-l0h8xq)

Accepted independently of the writers (Yuki, 12 December 2026: publish every existing guide). Booking-critical claims were re-read on their official or operator pages (entry and minors' rules, admission and child bands, fares, airport taxis, SIM/eSIM plans); unconfirmable items stay written as "not published, ask the operator". `translation_check` 0 ERROR in all 14 languages. English, registry and all 14 overlays set to published in one go (15 languages at once).
No fixes needed. Not re-read: Mendoza Decree 2596/2026 PDF (403; the Horcones under-12 rate stays hedged).
