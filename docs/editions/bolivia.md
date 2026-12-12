# Bolivia English edition

## Family, connectivity and day trips in 14 languages, 12 December 2026

**All 14 passed independent translation checks.** The four English drafts are pinned to [33a26ca7](https://github.com/YukiIkemori/latamvela/commit/33a26ca7e57f9eb8b641df6a1ff2ab589404ee7f). The final [translation commit](https://github.com/YukiIkemori/latamvela/commit/13118341b76169712dfad4dfa4c71d3867e8cafd) is `13118341b76169712dfad4dfa4c71d3867e8cafd` on `codex/bolivia-family-sim-daytrips-en-20261211`. Yuki requested translation from this accepted branch before merge. English, the registry and publication settings remain unchanged. The 56 overlays stay `translated`. Keep the PR in draft.

The four guides are `family-bolivia`, `connectivity-bolivia`, `day-trips-from-la-paz` and `day-trips-from-sucre`. Each language had separate translators, full readers (651 pairs), long readers (273 pairs) and sample judges. The first two columns count fixes and the booking-critical subset. The samples count errors and the booking-critical subset before corrections. Each long sample used 150 of 187 non-source strings. Each short sample used 30 non-source strings and the long seed plus 100. All passed on the first draw with at most five long errors and one booking-critical error. The judges found 30 long errors including six booking-critical ones and one non-critical short error. All were fixed. The [sample records and cross-check](../precheck/bolivia/family-sim-daytrips/phase7-crosscheck.md) cover this batch only. Later clarifications did not change scores.

| Language | Full | Long | Seed | Long sample | Short sample | ERROR / WARNING | Result |
|---|---:|---:|---:|---:|---:|---:|---|
| de | 18 / 4 | 3 / 1 | 26121200 | 3 / 1 | 0 / 0 | 0 / 2 | Pass |
| fr | 8 / 3 | 6 / 2 | 26121201 | 5 / 1 | 0 / 0 | 0 / 3 | Pass |
| it | 13 / 3 | 5 / 3 | 26121202 | 4 / 0 | 0 / 0 | 0 / 1 | Pass |
| es | 10 / 4 | 4 / 2 | 26121203 | 5 / 1 | 0 / 0 | 0 / 1 | Pass |
| sv | 19 / 5 | 3 / 0 | 26121204 | 0 / 0 | 0 / 0 | 0 / 5 | Pass |
| nl | 19 / 3 | 7 / 2 | 26121205 | 0 / 0 | 0 / 0 | 0 / 0 | Pass |
| da | 7 / 4 | 3 / 0 | 26121206 | 0 / 0 | 0 / 0 | 0 / 2 | Pass |
| no | 23 / 5 | 3 / 2 | 26121207 | 2 / 1 | 0 / 0 | 0 / 3 | Pass |
| fi | 18 / 4 | 8 / 0 | 26121208 | 1 / 1 | 0 / 0 | 0 / 6 | Pass |
| pl | 13 / 1 | 2 / 1 | 26121209 | 3 / 1 | 0 / 0 | 0 / 0 | Pass |
| pt | 14 / 3 | 9 / 6 | 26121210 | 2 / 0 | 1 / 0 | 0 / 0 | Pass |
| cs | 9 / 3 | 2 / 0 | 26121211 | 2 / 0 | 0 / 0 | 0 / 15 | Pass |
| hu | 13 / 4 | 7 / 2 | 26121212 | 0 / 0 | 0 / 0 | 0 / 0 | Pass |
| ro | 12 / 4 | 3 / 0 | 26121213 | 3 / 0 | 0 / 0 | 0 / 0 | Pass |

The batch had 0 translation errors and 38 warnings. The readers confirmed negation, exclusions, age and century notation and French 24-hour notation. Short and duplicate scans found no issues in these files. The 117 register candidates and 15 language candidates were false positives, including service names and tables. No numerical proposals remain for these 56 files. Corrections included the meaning of day trips in titles, the association of lunch with the tour operator, pickup versus departure, and Sucre buses stopping before the terminus. The country-wide check had 0 errors and 388 warnings. All eight duplicate candidates were outside this batch. Edition lint returned 0 errors and 11 warnings, including five WhatsApp brand warnings in connectivity.

The build and validation used https://latamvela.com. All 6,011 generated files matched the pre-work hashes. Validation covered 3,826 pages, 3,706 indexable, with 5,595 site-wide warnings and 3,066 unchanged published overlays reused from cache. The draft overlays were checked separately. Chromium followed the local in-memory preview from each translated home page through Bolivia to the four articles at 390 and 1,366 px. The 112 visits checked titles, images, horizontal overflow, contents anchors, local links, the first-nights box and Stay22. The itinerary card appeared when the target was available in the preview. It stayed absent in public output in all 15 languages.

No live booking or public preview was attempted. No new confirmation of La Maison or El Museo prices, domestic flight schedules or fares was added. Preserve those limitations and recheck transport notices before any release. Keep all 15 languages together. Publication requires separate instructions.

## Family, SIM/eSIM and day-trip guides — English accepted, 12 December 2026

**All four pass.** Use English [33a26ca7](https://github.com/YukiIkemori/latamvela/commit/33a26ca7e57f9eb8b641df6a1ff2ab589404ee7f) (`33a26ca7e57f9eb8b641df6a1ff2ab589404ee7f`) on `codex/bolivia-family-sim-daytrips-en-20261211`. This supersedes the hold below. The four guides and their registry entries remain `drafted`. Wait for a separate translation stage and keep all 15 editions together for release.

Yuki authorised extra rounds for the two open [La Paz items](../handoff/bolivia-family-daytrips-sim.md). One additional pass and an independent checklist check covered #14 and #16 only. No rescoring. La Paz passed with 9/9 critical and 6/7 other items (85.7%). Family (6/6 and 6/6), connectivity (4/4 and 7/7) and Sucre (7/7 and 4/4) are byte-for-byte unchanged since acceptance.

- **#14 remains open for two prices** ([7c67495c](https://github.com/YukiIkemori/latamvela/commit/7c67495ce3a4295c21f46c04cde192a4a8e6bca2)). [La Maison](https://maisonbolivie.com/habitaciones/) lists no nightly rate on its rooms page. Use its [reservations form](https://maisonbolivie.com/contactos/) with dates and guest count. [El Museo’s own profile](https://bo.linkedin.com/company/el-museo-hotel-boutique) points to a site we could not open. Request a tax-inclusive quote for the room type, dates and guests. Neither hotel was contacted. [Ritz](https://www.ritzbolivia.com/) lists Executive from USD 75 and Deluxe from USD 85. These are starting rates, with no guarantee for specific dates. All hotel names, addresses and Stay22 targets are unchanged.
- **#16 resolved by the related card** (`33a26ca7`). Before editing, the only open PR was Panama #129. The second check also showed Argentina #130. Both were drafts. No open Bolivia PR appeared, and the itinerary matched main `64ebef86`. To keep §3 separate, the isolated itinerary commit adds one slug to `bolivia-10-days.related`. Preserve it if reconciling concurrent work. No body text, inline link, date, translation, status or shared logic changed. The existing inline link still opens the published La Paz city guide. The new card names Tiwanaku and appears only when the target is available in that language. It stays absent from today's build. The separate transport item remains with §3.

**Verification.** The regular build and validate with `--origin https://latamvela.com` passed (3,826 pages, 3,706 indexable, 0 errors, 5,595 existing warnings). All 14 existing itinerary overlays were rechecked and 3,052 unchanged checks reused. All 6,011 production files matched the prior build by SHA-256. No new link appeared in any of the 15 itinerary pages. All five article checks passed. Edition lint remained at 0 errors and 11 brand-name warnings. In a local in-memory preview at 390 and 1,366 px, Chromium opened the English home page, Bolivia index, itinerary and Tiwanaku card, then displayed the three Sopocachi rate notes. All four guide cards, images, contents navigation and Stay22 parameters passed again. No external preview, live booking or production release was performed.

## Previous English checklist — before the additional La Paz pass, 12 December 2026

**Three pass. Hold La Paz under the complete checklist.** All four remain `drafted` in both the English files and the registry. No translation, publication, PR, CI or merge. Resume on `codex/bolivia-family-sim-daytrips-en-20261211` from English [98f6b1ce](https://github.com/YukiIkemori/latamvela/commit/98f6b1cec8e04c2d8b77378bb7f0adedff63eb06) (`98f6b1cec8e04c2d8b77378bb7f0adedff63eb06`). The branch descends directly from [73ef4b80](https://github.com/YukiIkemori/latamvela/commit/73ef4b80721262f6088c704af320acb0d330f2e8), retaining all three handoff commits. Compared with main `64ebef86`, the shared generator and lint changes are already identical. A read-only integration check found no conflicts. No shared code, existing guide, registry, photo or other country was edited in this pass.

Separate editors worked on each article and independent readers checked only the [8 December contract](../handoff/bolivia-family-daytrips-sim.md). No new scoring. The [English workflow](../english-workflow.md) allows an explicit gap for a booking fact that cannot be verified. The review dates record the source, photo and Stay22 checks, independently of checklist clearance.

| Guide | Critical resolved | Other resolved | Rounds | Result |
| --- | --- | --- | --- | --- |
| family-bolivia | 1–6 (6/6) | 7–12 (6/6) | 1 | Pass |
| connectivity-bolivia | 1–4 (4/4) | 5–11 (7/7) | 1 | Pass |
| day-trips-from-la-paz | 1–9 (9/9) | 10–13, 15 (5/7) | 2 | Hold. #14 and #16 remain open. Within the editable article alone, 5/6 (83.3%). |
| day-trips-from-sucre | 1–5, 8–9 (7/7) | 6–7, 10–11 (4/4) | 1 | Pass |

- **Family.** The eight-night example for two adults and children aged eight and ten comes to BOB 6,980 plus USD 814 before flights, remaining local rides and extra nights. The [interdepartmental bus rule](https://www.oopp.gob.bo/nota_prensa/att-recuerda-que-ninos-entre-4-y-12-anos-tienen-50-de-descuento-en-los-pasajes-de-buses-interdepartamentales/) underpins the child estimate. The operator's child quote is unconfirmed. For #2 the [ATT provisional maxima](https://tarifas.att.gob.bo/index.php/tarifaspizarra/tarifasRutasDepartamentalesAereo) name the city pairs in the reverse order. Neither they nor [EcoJet's infant policy](https://flyecojet.aero/servicios/) establish departures or actual fares from Santa Cruz to Sucre or Uyuni to La Paz. Those remain explicit gaps, as do BoA's child terms. The guide distinguishes yellow fever certificates from vaccination advice, flags the [UK](https://travelhealthpro.org.uk/countries/bolivia) and [US](https://wwwnc.cdc.gov/travel/destinations/traveler/none/bolivia) difference and covers babies under nine months. The ministry PDF for the local exception rests on the 8 December check.
- **Connectivity.** [Entel's directory](https://institucional.entel.bo/inicio3.0/index.php/atencion-presencial/nuestros-multicentros) lists the three city branches and a Viru Viru airport counter. Opening a visitor line at that counter, general SIM prices, foreign cards in the Viva app and passport-only Viva eSIM issue or number recovery remain unconfirmed. Viva's store details retain the 8 December check.
- **La Paz.** The second pass made the [BOB 7 outbound fare](https://tiwanaku.gob.bo/faqs-preguntas-frecuentes/) and equal-return-fare assumption explicit. The two-day independent example is conditional. [City hours for Valle de la Luna](https://lapaz.bo/turismo/mallasa-valle-de-la-luna/) came from the indexed municipal text. Direct retrieval failed. [Haqqi](https://www.haqqitours.com/en/bolivia/la-paz/tours/mountain-chacaltaya-and-moon-valley-guided-day-tour-la-paz/) gives an indicative BOB 55 without clarifying whether it covers both entrances. #14 remains open because La Maison de la Bolivie and El Museo Hotel Boutique lack verifiable direct rates. Removed the averages and retained [Ritz's dated starting rates](https://www.ritzbolivia.com/). #16 requires an inbound link from the published `bolivia-10-days`, outside this task and premature while the target is a draft. With both counted, 5/7 (71.4%) is below 80%. The separate cable-car duration concern in `transport-bolivia` remains outside scope.
- **Sucre.** The [mint](https://casanacionaldemoneda.bo/) lists QR payment only. The two-person estimate includes one BOB 20 camera permit and excludes taxis. Alternative payment, taxi prices and live coach departures remain unconfirmed. The park's [hours page](https://parquecretacicosucre.com/contenido/horario_ln-es.html) takes precedence over the conflicting shuttle page. The [German advisory](https://www.auswaertiges-amt.de/de/service/laender/bolivien-node/boliviensicherheit-213428) still reports nationwide disruption after the 30 November strike call. Local reports cover the [9 December suspension by Chuquisaca coach operators](https://correodelsur.com/local/20261209/transporte-interdepartamental-garantiza-viajes-en-chuquisaca-pero-se-mantiene-en-alerta.html) and [10 December city service with possible short turns](https://correodelsur.com/local/20261210/vamos-a-aguantar-hoy-mas-sindicatos-mantienen-el-rechazo-a-la-licitacion-de-lineas-en-sucre.html). Check both directions on the day.

**Checks.** All four article checks OK. Bolivia edition lint reported 0 errors, 11 warnings, unchanged. Five flag WhatsApp in the SIM sources. Six flag WhatsApp, EcoJet or PumaKatari in the existing itinerary and transport guides. All are brand names. Build and validate with `--origin https://latamvela.com` passed for 3,826 pages, 3,706 indexable. All 6,011 generated files matched the pre-edit build byte for byte. No draft article appeared in the output, country index or sitemap. Validate reported 0 errors and the same 5,595 warnings in both runs (5,585 existing overlay warnings and 10 site-copy warnings). The full run checked 3,066 overlays. The final English SHA build reused those unchanged inputs via the validator’s own cache.

An independent photo check covered all 19 images, with 12 Commons credit/licence spot checks. All 21 named hotel records retained the stay guide's names, addresses, bands and links. In a local Chromium test the site generator rendered the drafts in memory without changing any status. At 390 and 1,366 px the English home page led to the Bolivia index and all four guides. Images decoded, the contents navigation worked, internal article links resolved, and Stay22 links carried the correct aid, campaign and rel. The SIM guide showed the automatic first-nights box. No external checkout or live draft URL was tested.

**Next.** Resolve the scope of #16 and obtain direct evidence for #14 before treating the full La Paz contract as closed. The two editing rounds are spent. Keep the three passing texts pinned to the English commit until the separately authorised translation stage.

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 17 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `7b23284`. Merged in [PR #29](https://github.com/YukiIkemori/latamvela/pull/29) as `78f8ab5` (78f8ab58ee27beb93682b81deccfab4e603a5bee); translation starts from it.

**Measurement** ([audit](../precheck/bolivia/audit.md)): recheck sample 33/40 agree, 4 misses fixed, 3 blocked. Every sentence was then checked in four packets and a cross-guide sweep: 80 string fixes. Ledger 464 claims, 0 problems.

**Fixes:** La Paz and El Alto risk areas, airport and terminal taxis and fake police, night buses with daylight alternatives, the full Uyuni jeep-tour checklist, lake-boat life jackets, SIGEMIG and minors, yellow fever by department, malaria and dengue, the budget meals row (totals 14,487 / 16,931 / 30,445 BOB), the exchange-rate situation, and one replaced Viator offer.

**Open items:** travel.state.gov, the BoA tariff PDF (BOB 825), lapaz.bo (Alasita and Gran Poder details), the UDI Copacabana PDF and terraaltauyuni.com could not be read; Diana Tour and Trans Emperador have no operator pages (times from named sellers); no official 2027 dates for Oruro Carnival, Gran Poder or Alasita's close; the Oasis Bolivia group-size basis.

## Writing handoff · 30 November 2026

Stage `english-drafted`, branch `codex/bolivia-english`. The writing checkout started from `034a717bf46c9013d905e81113e5d1f22441a5ce`, the merge of PR #16. After saving the draft, the branch merged `origin/main` at `ac1bb50f453271e82948bf0cbf3bc3a05a42ad21` (PR #17). Its regional hub is `/latin-america/` and its month prefix is `where-to-go-in-latin-america-`. No Bolivia article needed a regional URL migration. The only shared content change is the Bolivia advisory-directory entry.

The [lineup](../bolivia-plan.md) and [country writing brief](../bolivia-writing-brief.md) cover eleven planning guides, five destination guides and one itinerary. See [the registry](../../content/bolivia/registry.json) for all 17 slugs. The regular production build keeps the drafts off their article URLs. The author left the independent precheck and acceptance fields for subsequent reviewers.

### Decisions that affect a booking

- **Passports and health documents.** The visa guide pairs the embassy's country groups with Decree 5497, which moved eight nationalities, including the United States, to Group I. It keeps Group II applications distinct from Group III advance authorisation. Stay and extension instructions are attributed to the passport addressed by the issuing authority. The lodging registration and customs declaration have separate purposes. The UK, Canada and the US CDC give different descriptions of yellow-fever border documentation. Bolivia's health ministry also has requirements for travel to designated risk areas. A traveller's origin, transit and lowland itinerary all belong in the consular enquiry. [Decree 5497](https://www.gacetaoficialdebolivia.gob.bo/normas/verGratis_gob/280992) · [Entry guide sources](../../content/bolivia/en/entry-bolivia.json)
- **The route.** All five destination guides were retained. Leave the Chapare and the Brazilian frontier out of the overland plan. La Paz's three nights are split around a night in Copacabana so that the evening lake-bus return and flight to Uyuni are on separate days. The remaining nights are two in Uyuni town, one in Potosí and two in Sucre. The one-day salt excursion fits the two town nights. The separate ten-night budget adds a three-day salar circuit with two lodge nights and omits the lake. For Potosí, the suggested visit is the mint and city centre. A working mine is optional and its hazards are explained. [Itinerary](../../content/bolivia/en/bolivia-10-days.json) · [Budget](../../content/bolivia/en/bolivia-trip-cost.json)
- **The fare offered and the bill at the gate.** Bolivia Hop's overnight lake product excludes the room, meals and the Yumani community charge. Posada Rossy distinguishes the BOB 350 day without Incahuasi from the BOB 400 day including its entry. The three-day Spanish-driver package starts at BOB 2,000 per person, with entrances extra. Keep those separate from the price and inclusions of a different company's Chile transfer. BoA publishes a La Paz–Uyuni starting fare and a reference maximum. The booking page showed a bot challenge, so a dated seat, departure time and bags for this trip remain open. [Bolivia Hop](https://bushop.com/bolivia/es/passes/2-day-trip-from-la-paz-night-copacabana/) · [Posada Rossy](https://www.rossyuyuni.com/tours/) · [BoA tariff](https://www.boa.gob.bo/wp-content/uploads/2026/01/COMUNICADO-BOA-TARIFAS.pdf)
- **Money, fuel and blockades.** BCB table 224-26 gives 11.90 bolivianos per US dollar for 30 November 2026. Use a bank or card quote for the actual amount paid. On 17 June 2026 YPFB reported that blockades delayed fuel tankers serving La Paz and El Alto. No past report establishes the availability of fuel, an open road or a crossable border on the travel date. UK, Canadian, German, French and US advisories were read. [BCB](https://www.bcb.gob.bo/librerias/indicadores/otras/otras_imprimir2.php?qaa=2026&qdd=28&qmm=11) · [YPFB](https://www.ypfb.gob.bo/index.php/node/585) · [Health and safety sources](../../content/bolivia/en/health-and-safety-bolivia.json)
- **Hotels, food and events.** The stay guide identifies three properties in each of five areas. Published hotel tariffs apply to the room type and occupancy cited. Same-date availability, taxes and cancellation terms across all 15 require separate quotes. Several hotel sites supply a room description without a public amount. Festival traditions and annual observances are distinguished from a ticketed 2027 programme. Future admission times, access to the Potosí mint during roof work, access down to the Cal Orck’o tracks and sailings to community land are separate decisions. See each guide's review notes.

### Photos and offers

All 68 Bolivia photographs have a checked Commons source page, named subject, credit and commercial-use licence or CC0 dedication. Each has a 1200 px and an 800 px WebP rendition. The photo editor opened the 68 smaller renditions, checked their credits and compared hashes with existing editions. No source file is reused and no difference-hash pair was within eight bits. The [photo ledger](../../content/bolivia/photos.json) records the individual licences and conversions. The drafts have no photo-approval date. Product listings are optional booking links. Live availability, operator credentials on the travel date and dated checkout prices remain for independent review.

### Reproducing the two budgets

The budget guide compares the same ten nights for two people, 15–25 January 2027. Its price table includes eight separately paid room nights and two lodge nights in the three-day circuit. Recalculating from the quoted rooms, meals, transfers, tickets and tour prices gives the following amounts in BOB. The international flight, unquoted local rides, drinks and applicable fees are additional. The Parador weekend offer includes the Sucre airport transfer.

| For two sharing | Saver | Mid-range | Private tour |
| --- | ---: | ---: | ---: |
| Eight room nights | 1,450 | 2,450 | 5,861 |
| Meals and drinks outside the tour | 2,336 | 2,708 | 2,962 |
| Domestic transport and priced transfers | 4,624 | 4,674 | 4,594 |
| Circuit, museum visits, route entries and data | 4,760 | 5,560 | 14,260 |
| Priced subtotal | 13,170 | 15,392 | 27,677 |
| With 10% for incidentals, rounded | 14,487 | 16,931 | 30,445 |
| Per person sharing, rounded | 7,244 | 8,466 | 15,223 |

In the nine-night itinerary, the illustrated rooms alone total BOB 1,920 for two. Changing the lake stay, the salar excursion or the number of nights changes the comparison. For both examples the January rooms and flights still need a same-date quote.

### Maps and draft rendering

The nine-night [route map](../../content/bolivia/routemaps/bolivia-10-days.json) is in the itinerary's normal location. The three additional department maps are prepared for the first-trip, season and accommodation guides. The production validator requires a published article for each file in the runtime area-map directory, so their checked files and exact destination paths are [staged with the map research](../research/area-maps/bolivia-drafts/README.md). A mobile reader test rendered the staged maps through the guide template. The production country stays hidden.

The festival guide has no dated 2027 ticket or event hotel searches. The calendar has no Bolivia event rows, and a first-nights box in the shared booking configuration requires a published gateway hotel base. Add those rows only when the relevant organiser dates and release requirements are met.

### Validation and remaining checks

The article and map revision is `6970e991dae6e4d35b0302d12a31ce8dff30ac94` on `codex/bolivia-english`. The edition log is the final documentation commit on [draft PR #21](https://github.com/YukiIkemori/latamvela/pull/21). The original 17 slugs and their booking decisions are all present.

| Writer-stage check | Result |
| --- | --- |
| Generate and validate with origin `https://latamvela.com` | 284 pages, 0 indexable. No production Bolivia article URL or sitemap. |
| Standard unit suite | 343 tests run, 1 skipped, 0 failures. |
| Edition lint, including URL mode | 17 articles, 0 errors, 0 warnings, 0 info. The URL sweep separately reported 13 non-2xx responses. |
| Per-article release check | All 17 returned only the missing `review.factCheckedOn` release error. The independent reviewer owns that date. |
| Reader preview | Opened 17 of 17 guides from the country hub through the regular English templates in Chromium at 390 px. Verified headings, page width, photos, source links and rendered credits. Opened the itinerary map and the three staged department maps in the draft preview. |
| Prices and lodging | Recomputed the three budget columns and both night counts. The stay guide has public room amounts for 9 of 15 properties. Six require a direct quote. |
| Source dates | 215 source entries across 17 guides, 127 distinct source URLs. All have `checkedOn`, and all guide sections have `asOf`. |

The final URL sweep returned HTTP 403 for Universidad para el Desarrollo y la Innovación and YPFB, 406 for the London embassy visa-group table, 500 for the consular portal, 502 for two Hotel Gloria sites, and 522 for the Banco Central cultural foundation. Six HTTP 503 responses covered two La Paz municipal pages, the BoA tariff, the official gazette and two UNESCO documents. The affected articles identify the specific links. Two earlier 404s were removed and the relevant claims narrowed or sourced elsewhere. Viator product matches are based on the listing title and URL; the URL checker skips that domain.

**For the independent reader.** Check same-date fares, bags, room taxes and January inventory before using either price example as a quote. Oruro Carnival and Gran Poder still need the organisers' 2027 procession dates and seat tariffs. The annual 24 January start of Alasita does not establish the 2027 closing date or hours. Check the intended travel history with a consulate for yellow-fever documents; check ABC, the operator and local communities for same-day roads, island access and salar conditions. Review the Potosí mint's opening during works and access to the Cal Orck’o tracks before promising either visit. The five named destinations are retained. No destination replacement was required.

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.

## Translation draft · 1 December 2026

The translation branch is `codex/bolivia-translation` ([draft PR #50](https://github.com/YukiIkemori/latamvela/pull/50)). The English source is the 17-guide edition accepted in PR #29, merged at `78f8ab58ee27beb93682b81deccfab4e603a5bee`. The branch started from `dd507ca6f0fbed973b6fcee9f702cf3e5c00f1f0`.

At translation content commit `f548b72dd6a055bdae07f6b83b2757068e9d82fb`, all 14 country hubs were present. Article counts out of 17 were de 17, fr 17, it 17, es 17, sv 17, nl 17, da 17, no 17, fi 17, pl 15, pt 17, cs 16, hu 11, ro 11. Article overlays carry the translator’s `translated` stamp. Full-edition precheck is in progress.

Cross-language checks restored the Bolivia tourist visa group and yellow-fever wording in entry metadata, and removed a direction added to the final airport transfer in the safety guide. The budget accounts for eight separately costed room nights across the towns and two lodge nights included in the Uyuni circuit. The local number checker proposed changing table identifiers 4.3–4.7 in the climate source to decimal commas. The identifiers retain the original dots.

## 2026-11-30 Translation precheck finished (Claude)

Codex ran out of quota while prechecking pl, cs, hu and ro, so Claude finished the precheck on the same
branch (`codex/bolivia-translation`, draft PR #50). Statuses stay `translated`; the independent review
is still to come.

- **Mechanical checks, all 14 languages:** `translation_check.py` 0 errors in every language (17 overlays
  each). `translation_numbers.py` proposed 14 changes, all to the climate table identifiers "4.3–4.7" in
  `best-time-bolivia` `sources[0].supports`; they are table numbers, so they were not applied.
  `translation_qa.py`: 0 short strings in every language. Register candidates (es 35, da 40, hu 52, others
  ≤5) were read: all false positives (es "cruce" = crossing and subjunctives, da "i" = in, hu verb endings
  such as "majd", "halad"). The "other language" hits are tables and quoted Spanish.
- **Independent full fidelity review of pl, cs, hu, ro** (every string of the 17 guides and country.json,
  two groups per language, one fresh reader per group, none of them the translator):

| Lang | Strings read | Real errors fixed | Booking-critical |
| --- | ---: | ---: | ---: |
| pl | 1,465 | 30 | 3 |
| cs | 1,407 | 25 | 0 |
| hu | ~1,636 | 33 | 1 |
| ro | ~2,750 | 19 | 0 |

  Booking-critical examples: pl "a mainland base for Isla del Sol" read as a base on the island; pl "ask
  at the departure point about the return" read as the route back; hu "The foreign reserve fee alone is
  BOB 150" read as "only 150".
- **Name consistency:** hu "Tiquinai-szoros" and "Német Szövetségi Külügyi Hivatal" in every guide; ro
  taxi sign "pe acoperișul mașinii" (was "plafon", a ceiling); cs "průliv Tiquina".
- **English sentences that were misread and are worth checking in the other ten languages:** "advises
  against all but essential travel" (read as recommending essential travel), "passport groups" (as visa
  groups), "fake taxi drivers and fake police" (second "fake" dropped), "no night travel in Sud Lípez
  without an authorised agency" (advice turned into a legal ban), "especially if the flight is your
  connection home" (an extra change of planes added), "Which ticket should I price before the hotel in
  Uyuni?", "keep the lake and fly home from La Paz", "the one-day salt-flat outing gives you the option of
  coming back to a room you chose yourself".
- de, fr, it, es, sv, nl, da, no, fi and pt were prechecked by Codex before it stopped (commits "Add
  checked … Bolivia translation drafts"); they were not re-read here.

## 2026-11-30 Translation review (Claude)

**Status: all 14 languages `reviewed`** (17 guide overlays each; `reviewedAt` 2026-11-30). `liveLanguages` stays `["en"]`, so the translated pages are built noindex until Yuki adds a language. Translator: Codex (draft PR #50); pl/cs/hu/ro precheck finished by Claude in another thread. Reviewer: Claude, a separate thread, none of the workers being the translator or the prechecker.

Method: mechanical checks (translation_check 0 errors in every language; translation_numbers again proposed only the climate-table identifiers "4.3–4.7", not applied; 0 short strings; register candidates read as false positives) -> full fidelity review of the ten languages the precheck had not read (two fresh readers per language) -> one fresh reader per language: strict 150-row residual sample (seed `3301`; acceptance at most 5 real errors and at most 1 booking-critical, every meaning change counted) plus every title, description, searchIntent, answer and FAQ question -> the five languages that failed got a second full review by new readers and a new sample (seed `4402`); French failed again (6 rows), got a third full review and passed seed `5503` -> three cross-language sweeps of every translation of the English sentences misread in any language (about 60 sentences, all 14 languages).

| Language | 1st full review (booking) | Sample 3301 | 2nd full review (booking) | Resample | Cross-language fixes | Result |
| --- | ---: | --- | ---: | --- | ---: | --- |
| de | 26 (4) | 5 (1) | – | – | 27 | pass (at limit) |
| fr | 14 (2) | 6 (2) fail | 20 (3); 3rd: 38 (11) | 4402: 6 (1) fail; 5503: 1 (0) | 0 | pass |
| it | 27 (1) | 6 (1) fail | 31 (9) | 4402: 5 (0) | 28 | pass (at limit) |
| es | 29 (1) | 2 (0) | – | – | 34 | pass |
| sv | 33 (2) | 3 (2) fail | 12 (2) | 4402: 1 (0) | 10 | pass |
| nl | 26 (2) | 4 (1) | – | – | 27 | pass |
| da | 34 (1) | 3 (1) | – | – | 18 | pass |
| no | 23 (8) | 3 (2) fail | 23 (6) | 4402: 1 (0) | 18 | pass |
| fi | 26 (4) | 4 (1) | – | – | 12 | pass |
| pl | precheck 30 (3) | 2 (2) fail | 24 (4) | 4402: 3 (1) | 29 | pass |
| pt | 31 (3) | 3 (0) | – | – | 33 | pass |
| cs | precheck 25 (0) | 4 (1) | – | – | 29 | pass |
| hu | precheck 33 (1) | 5 (1) | – | – | 19 | pass (at limit) |
| ro | precheck 19 (0) | 1 (0) | – | – | 36 | pass |

Recurring misreadings (check these in the next country): "starting fare / tariff / prices" calqued as an initial, departure or flag-fall price (should be the lowest "from" price); "nightly / per night" tariffs as night-time rates; "dated" rate or ticket as "outdated"; "before entry fees" as a time instead of "excluding"; "either filling at BOB 12" as both together; "The lake operator" as an operator based at the lake; "fake taxi drivers and fake police" losing the second "fake"; "Salar de Uyuni and Potosí mine tours" losing "tours" (37 strings in six languages) and "well-established" losing "well"; "highways through it" (Chapare) narrowed to main roads; "full British citizen passports" as ordinary/regular passports; "especially if the flight is your connection home" and "a tight airport connection" as a change of planes; "Leave that road route out of a Santa Cruz connection" as a flight layover; "Give up a sightseeing day before risking a blocked road" as a time order instead of "rather than"; "Canada / the UK says to" softened to "recommends"; "while road access is disrupted" hardened to closed; "If the driver appears impaired" as merely unfit; "after dark" as dusk or sunset; "regular, sometimes fatal, accidents" as scheduled; "especially on overnight services" as "at night"; "rainy season" as "while it rains"; "For a visit later in the fair" as a second visit; "Keep any 2027 hold refundable" as an order to book; "ride the Red Line for BOB 3 on the first line" as "Line 1 costs 3"; "A weekend morning works better than an afternoon arrival" narrowed to weekend times; "The reserve appears on the three-day product" as the fee being included; "Copacabana room extra" as a separate room; "the mint" as "the coin" (da); "twin" and "Twin/double" collapsed into one room type; "The biggest upgrade" as the biggest extra cost; "This is a room subtotal" with an added "only"; the UK Foreign, Commonwealth & Development Office losing "Development".

No English edits were made. Checked and left: the where-to-stay answer's "at the lake, a hotel double with breakfast is listed at BOB 470" is right (Hotel Gloria Copacabana lists BOB 470, as Hotel Gloria La Paz does).


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/bolivia/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-bolivia | 1,107 | 2,329 | 9 | 6 | 20 | 7.5 |
| first-trip-bolivia | 1,023 | 2,506 | 8 | 6 | 37 | 7.5 |
| bolivia-trip-cost | 1,709 | 2,350 | 7 | 6 | 53 | 7.5 |
| where-to-stay-bolivia | 751 | 2,512 | 8 | 6 | 48 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/bolivia/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| copacabana-and-isla-del-sol | 877 | 2,127 | 7 | 6 | 25 | 7.5 |
| la-paz | 801 | 2,486 | 8 | 6 | 36 | 7.0 |
| potosi | 623 | 2,090 | 8 | 6 | 31 | 7.3 |
| salar-de-uyuni | 921 | 2,329 | 8 | 6 | 25 | 8.0 |
| sucre | 649 | 2,304 | 7 | 6 | 39 | 7.7 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): La Paz night after the evening Sucre flight: the route is now eleven days, ten nights; flight text without aggregator names; Uyuni transfers; totals and per-day averages recomputed (first-trip, trip-cost, where-to-stay).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/bolivia/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-bolivia | 636 | 2,095 | 7 | 6 | 28 | 8.0 |
| bolivia-10-days | 1,515 | 3,712 | 11 | 6 | 68 | 8.0 |
| festivals-and-events-bolivia | 841 | 2,226 | 8 | 5 | 41 | 7.5 |
| food-bolivia | 605 | 2,002 | 8 | 6 | 29 | 7.5 |
| health-and-safety-bolivia | 1,207 | 2,486 | 9 | 6 | 17 | 7.5 |
| money-bolivia | 754 | 1,986 | 9 | 6 | 19 | 7.0 |
| solo-female-travel-bolivia | 1,005 | 2,143 | 8 | 6 | 19 | 7.0 |
| transport-bolivia | 990 | 2,515 | 9 | 6 | 33 | 8.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): the ten-day route night for night, with a last La Paz night when the flight home leaves the next day (trip-cost, first-trip, where-to-stay); Sucre-La Paz typical one-way USD 82-146, with USD 55-94 labelled as recent deals (trip-cost, first-trip, sucre); El Alto airport 4,070 m and the yellow-fever certificate for arrivals from Peru, Brazil or Argentina (entry, first-trip); the mint takes payment by QR, the only method it lists (potosi); Todo Turismo at 21:00, USD 34-49 (salar-de-uyuni); Dinobus times from the park's timetable page (sucre).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check bolivia cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 1/0. The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

3 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

7 Hungarian overlays of the current English (bolivia-10-days, bolivia-trip-cost, copacabana-and-isla-del-sol, festivals-and-events-bolivia, la-paz, money-bolivia, transport-bolivia) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: copacabana-and-isla-del-sol.
## French wave 2 (2026-12-06, claude/fr-wave2)

1 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check bolivia fr` 0 errors; marked reviewed, then published.

## Family, connectivity and day-trip guides published, 2026-12-12 (Claude, integration branch claude/project-thread-l0h8xq)

Accepted independently of the writers (Yuki, 12 December 2026: publish every existing guide). Booking-critical claims were re-read on their official or operator pages (entry and minors' rules, admission and child bands, fares, airport taxis, SIM/eSIM plans); unconfirmable items stay written as "not published, ask the operator". `translation_check` 0 ERROR in all 14 languages. English, registry and all 14 overlays set to published in one go (15 languages at once).
Fixes: family-bolivia no longer gives KAYAK averages for La Maison de la Bolivie and El Museo (no direct rate; ask for a quote), and day-trips-from-sucre's dated strike paragraph (30 Nov-10 Dec) is now general advice to check both legs on the day for strikes and blockades. Not re-read: lapaz.bo (connection dropped).
