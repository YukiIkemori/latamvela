# Ecuador English edition

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 19 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. Acceptor: Claude, from the precheck head `835cee2`. Merged in [PR #24](https://github.com/YukiIkemori/latamvela/pull/24) as `2eae327` (2eae32722b0c9f89e5eb373f2e77b522247d6b52); translation starts from it.

**Measured first** ([audit](../precheck/ecuador/audit.md)): verify 60 quotes (seed 3011), 40-claim recheck (seed 41107) 33 agree, 4 miss (attribution; fixed), 3 blocked.

**Full-text fact check of all 19 guides** in four packets, booking-critical guides (entry, safety, transport, first trip, Galápagos, cost, money, both itineraries) at the deepest effort, then a cross-guide pattern sweep. About 42 string fixes: Canada's intercity-bus advice wherever a coach is suggested, the Galápagos biosecurity declaration as a requirement, Santa Cruz flooding wording, Decree 532 versus UK/Canadian canton lists, accredited guides for Rucu Pichincha and the Quilotoa loop, South American identity cards, Decree 538 wording, sources repointed to the pages that state the address, two Viator URLs normalised. Ledger after acceptance: 547 claims, 404 ok, 134 general, 9 unverifiable (advice sentences, kept), 0 problems.

**Photos and offers.** Photos rely on the precheck's check of all 76 Commons pages and licences. Viator offers checked by product code in search results only (viator.com blocks scripts): 146543P2, 329441P1, 62552P3 found; 114084P8, 403394P3, 419687P1, 100978P15 and 389221P4 not found in search and need a manual check before launch.

**Follow-up (30 November, after the merge):** Guayaquil airport's operator (TAGSA FAQ) says an international arrival connecting to a domestic flight, including Baltra and San Cristóbal, collects checked bags, clears customs and checks in again upstairs. That is outside the UK's airside-only exception, so transport, Galápagos and first-trip now tell readers to fly to the islands from Quito (pointed out by Codex through dots). Translation starts from this follow-up's merge commit.

**Open items:** travel.state.gov and aeropuertoquito.aero block scripts (US advisory lines and the airport taxi organisations rest on the writer's reading); Galápagos park fee at exactly age 12; actual 2027 extension charge; Decree 539 text; LATAM and Iberia fares; travel-date operations on Santa Cruz.

## Independent English precheck · 30 November 2026

Stage: `english-prechecked`. Claude’s full-text acceptance is pending. The independent review started at draft PR #18, branch `codex/ecuador-english`, head `8aeda33bd0ff1f9dc2412e73ab9a9f7ff19e75f6` against base `ac1bb50f453271e82948bf0cbf3bc3a05a42ad21`. The 19 planned slugs, kinds and booking topics are present: 11 planning guides, six destinations and two itineraries. The English articles and registry rows are drafted. Ecuador is hidden.

### Booking decisions corrected

- Ecuador signed Decree 532 on 11 November. Its 30-day renewal began when the initial 60-day term ended. It covers eight provinces including Pichincha. The Constitutional Court excluded La Maná, Camilo Ponce Enríquez and Las Naves. The 1–10 November overnight curfew applied to five provinces. The dated Ecuadorian legal texts take priority for the decree’s scope where foreign summaries differ. [Official Register, Decree 532](https://www.registroficial.gob.ec/quinto-suplemento-no-408/) · [Constitutional Court decision](https://www.registroficial.gob.ec/edicion-constitucional-no-324-2/)
- Checked the Quito–Otavalo return, Machachi–Cotopaxi lodge–Baños–Río Verde and back to UIO, inland Cuenca–Cajas and Ingapirca outings, and the GPS–Santa Cruz–San Cristóbal–UIO route. None of those planned stops or approach corridors requires an advised-against area in the five advisories read. The UK exception in Guayas is airside transit at GYE. Baggage reclaim, a street transfer and a city overnight fall outside it. Canada distinguishes the Guayas east bank, Durán, named city districts, the Colombian 20 km band and the 2 km mine-risk band in four southern cantons. The US lists Nueva Prosperina, Pascuales and Guayaquil south of Portete at Level 4; the remaining northern city is Level 3. France discourages intercity public transport and Germany advises against overnight overland travel. Canada’s 48 hours is a possible wait for evacuation. [UK](https://www.gov.uk/foreign-travel-advice/ecuador/regional-risks) · [Canada](https://travel.gc.ca/destinations/ecuador) · [US](https://travel.state.gov/en/international-travel/travel-advisories/ecuador.html) · [France](https://www.diplomatie.gouv.fr/fr/information-par-pays/equateur/conseils-aux-voyageurs-securite) · [Germany](https://www.auswaertiges-amt.de/de/service/laender/ecuador-node/ecuadorsicherheit/223232)
- Clarified the land-border certificate’s country of issue and the 2027 example for a mainland extension. The published wage basis gives USD 500 ÷ 3 ≈ 166.67. Actual collection remains open. The island tourist year starts on first island entry. The USD 20 TCT is required but free under age two. The standard foreign nonresident adult park fee is USD 200; qualifying nonresident foreign students at Ecuadorian institutions pay USD 50. Both charges together are USD 440 for the example pair. The electronic goods declaration opens 72 hours before travel, and the receipt is presented on island arrival. [Park categories](https://galapagos.gob.ec/tributo-de-ingreso/) · [Council TCT procedure](https://gobec-dev02.gobiernoelectronico.gob.ec/cgreg/tramites/emision-tarjeta-control-transito-turistas-transeuntes) · [Biosecurity agency](https://abgalapagos.gob.ec/galapagos-retira-el-formulario-fisico-de-declaracion-juramentada-de-mercancias/)
- Distinguished free entry to the research station from the agency reservation and authorised guide at the Fausto Llerena breeding centre. Applied the reservation rule to Las Grietas in the budgeted bay tour. Identified the Santa Cruz water-taxi price quoted by the named seller (USD 0.80). Confirmed the three stages of the Baltra transfer. The park and airport publish different estimates for the Santa Cruz road leg. [Airport transfers](https://ecogal.aero/en/transportation/) · [Passenger boat operator](https://www.ferry-galapagos.com/es/faqs.php)
- Confirmed each coach fare in both directions in the ANT tariff annex and the USD 0.20 passenger charge at both Quito interprovincial terminals after the October controls. The Otavalo day trip in the budget uses a hotel pickup. The private outing does not incur the terminal fee. Corrected the implication that an Otavalo shopper returning to a Quito hotel must change coach terminals. The market operator gives two Saturday time ranges on the same page. Cuenca’s food map describes aged, crumbled quesillo for mote pillo. [Quito municipality](https://quitoinforma.quito.gob.ec/2026/10/30/municipio-de-quito-refuerza-los-controles-a-buses-interprovinciales-durante-el-feriado/) · [Otavalo market](https://www.plazaponchosotavalo.com/) · [Ecuadorian food map, pp. 34–35](https://www.cancilleria.gob.ec/wp-content/uploads/sites/86/2021/06/Mapa-gastron%C3%B3mico-espa%C3%B1ol.pdf)

### Sources and independent samples

The writing head has 280 dated citations to 173 unique URLs. The repository URL check again flagged the same 11 URLs. A separate GET pass returned 161 HTTP 200s, five 202s, one redirect loop, four 503s and two timeouts. The five 202 pages were opened for a content check. These are observations from two methods; a status alone does not establish reader access or factual support.

| Writing-head URL(s) flagged | Editorial outcome |
| --- | --- |
| Mercure executive lunch | The hotel offer could be read through the official page’s indexed text. It gives USD 7.50/10.50 and Monday–Saturday noon–15:00. The direct redirect loop remains a reader-facing problem. |
| ANT tariff index | The municipal index and its 2026 annex were read separately. Four directional rows confirm USD 3.59 Quito–Otavalo and USD 6.11 Quito–Baños. |
| TelefériQo tariff and FAQ (two) | The current tariff page supports the last-ticket times and fare; use that page for hours. The FAQ supports 4,050 m and contains an older timetable. |
| Cooperativa Baños and Hotel Otavalo (two) | The operator identifies both Quito terminals; the hotel gives Roca 504. Their pages do not guarantee a dated seat or room. |
| Ecuadorian food map PDF | The original URL’s indexed official booklet supports the Cuenca dishes at pp. 34–35. A 503 persisted for the direct download. |
| Quito municipal terminal notice | A newer municipal notice confirms USD 0.20 after the October controls. Updated the citation in the transport guide. |
| Interior Ministry extension PDF and Labour Ministry wage PDF (two) | Read the signed extension procedure or its official rendering. The wage announcement and Decree 538 establish the 2026/2027 calculation bases. Traveller eligibility and payment at checkout remain open. |
| Australian travel advice | The Australian government’s own page confirms the tourist allowance and extension guidance. A direct request timed out. |

The [two textual sample records](../precheck/ecuador/english-samples.json) retain the sentences, row IDs, methods, source URLs and judgements. The [claims ledger](../precheck/ecuador/english-claims.json) covers the repository extractor’s checkable text, including questions, day headings and itinerary arithmetic.

| Independent measurement | Result |
| --- | --- |
| Fixed-head body sample, seed `ecuador-precheck-8aeda33-40-v1` | Two per article plus the two lowest remaining FNV-1a ranks. 36 matched, one contradicted the ABG window, one was partial and two were editorial judgements. |
| Corrected-draft residual sample, seed `830019` | 40 drawn from the frozen, ordered 406-ID pool. Automatic quote search located 24/40. Independent readers assessed all 40: 38 matched, one booking-order recommendation was partial and one FAQ question was unrated. An itinerary match concerns the proposed nights; a price match concerns the stated tariff or arithmetic. |
| Claims gate after reconciliation | 524 extractor rows at the fixed head; 539 in the corrected text. 396 supported, 134 editorial/general and nine open. Structural errors: zero. Ten guides exceed the tool’s 25% general threshold, including FAQ questions and proposed day headings. |
| Photo source and duplicate checks | All 76 Commons file pages, seven commercial-use licence types, credit wording, captions and visible modifications checked. 28 originals have GPS; location for the other 48 was compared against the source description and image. All 152 derivatives reproduced byte-for-byte (1200 px q75 and 800 px q78). Comparing 76 Ecuador images with one another and 412 prior images gives 34,162 pairs, minimum dHash distance 10 and no repeat source. Ten photo IDs selected with `random.Random(830018).sample(sorted(photo_ids),10)` all matched. |
| Cost, lodging and itinerary arithmetic | The ten-night example for two has six Quito and four Santa Cruz nights. Before airfare, the three totals with 10% are USD 2,091.80 / 2,834.26 / 3,781.36. The named hotels include the breakfast allowance once. Adding the hypothetical USD 540.94 airfare before applying 10% gives USD 2,686.84 / 3,429.29 / 4,376.39. Both LATAM minima were visible on the route pages. Passenger eligibility, bags and two matching seats remain unpriced. The lodging guide has 18 named properties across six bases. |

### Build, maps and acceptance

The normal generator and validator passed with 284 pages, zero indexable pages and 103 previously published articles. The Ecuador hub carries `noindex,follow`; its 19 article URLs are absent from the normal output and Ecuador has no translations. The test run reported 343 tests, one skipped, zero failures. Both edition lint modes gave zero errors, warnings and info; the corrected text has 288 citations and 178 distinct URLs, 11 flagged by URL lint. The 19 separate article checks each reported only the release-only `review.factCheckedOn` condition.

In a private 390 px preview, the hub opened all 19 guides with a loaded hero, no horizontal overflow and all source and photo credit destinations present in the markup. All 17 inline targets and 88 related targets resolved within the edition. No Ecuador draft points to an absent `/latin-america/` hub or a legacy `/asia/` URL. The regional content directory has no guides at this revision. The shared `/en/editorial-policy/` link appears twice in each preview article and is generated only at the public-site stage; check it on the first release build. Both route figures rendered with 3+1+2 and 3+4+2 nights. Compared the airport points with Ecuador’s AIS airport reference points and the Cotopaxi lodge with the proprietor’s map. The airport differences were 519 m (UIO), 55 m (GPS) and 9 m (SCY), appropriate for a schematic. [UIO](https://www.ais.aviacioncivil.gob.ec/ifis3/aip/AD%202%20SEQM) · [GPS](https://www.ais.aviacioncivil.gob.ec/ifis3/aip/AD%202%20SEGS) · [SCY](https://www.ais.aviacioncivil.gob.ec/ifis3/aip/AD%202%20SEST) · [Lodge directions](https://www.tierradelvolcan.com/es/como-llegar/)

Claude should review the nine open rows and the partly supported phrases in the samples, then do the acceptance read. Booking-sensitive gaps include the park fee at exactly age 12, island insurance inspection practice, open land crossings on the travel date, the actual 2027 immigration charge, local 2027 festival programmes, island passability after flooding, and dated nonresident fares and inventory. For the reported 27 November–1 December land-border restriction, the signed text of Decree 539 was not obtained. No trip in the edition requires a land-border crossing.

## 30 November 2026 · English writing

Stage: `english-drafted`. Branch: `codex/ecuador-english`. Work began on `034a717bf46c9013d905e81113e5d1f22441a5ce` (PR #16). The writer saved the first Ecuador changes in `f837ef3`, then merged PR #17’s main revision `ac1bb50f453271e82948bf0cbf3bc3a05a42ad21` into this branch with merge commit `2c138f19cd74b1d1fef66fb45c6a8f22a66420ab`. The regional-page correction required no Ecuador link edits.

The [country plan](../ecuador-plan.md) has 11 planning guides, six destinations and two itineraries. The [writing brief](../ecuador-writing-brief.md) links the government advice and the booking conditions behind the routes. No substitution or deletion. The public status remains hidden. Article and registry records are drafted. The independent precheck and Claude’s acceptance are later stages.

## Decisions affecting a booking

- **Mainland entry.** Use the ordinary passport and the traveller’s previous stays. Canada gives a different six-month passport-validity reference point from the UK. A 90-day stay, a discretionary extension and the island tourist limit are separate decisions. The Interior Ministry procedure gives an application window of days 80–90 for the regular extension and a fee linked to the basic salary. The 2027 fee and individual approvals are open. Ecuador’s foreign ministry service catalogue and passport-specific authorities cover the named nationalities. A complete current consular list and the live immigration checkout were unavailable.
- **Safety.** The UK, Canada, Germany, France and the US advice were readable. The localised warnings and time-limited decrees permit the planned highland destinations under their stated conditions. A flight connection in Guayaquil requires a through-ticket arrangement that keeps the traveller airside. Quito is the alternative. For Santa Cruz, separate the October transfer interruption from the later 21–22 November flooding. Travel-date road, boat and flight operations remain open.
- **Islands.** Each eligible nonresident adult on the standard foreign rate budgets USD 200 for national park entry and USD 20 for the TCT. The age and nationality/residence concessions are listed separately in the island guide. The park’s table and the collection rule both omit age exactly 12; get the park’s ruling for that child. A 60-day tourist year, onward ticket, lodging or invitation and biosecurity checks are independent of the mainland admission. Ecuador’s special-regime law and UK guidance cover foreign tourists’ insurance. Carry the policy. The timing and practice of airport inspections after a postponement and the repeal of a subsequent provincial resolution remain open.
- **Highlands.** The published standard coach fares are USD 3.59 between Quito and Otavalo and USD 6.11 between Quito and Baños, per passenger in each direction. Terminal charges and dated seats are extra checks. The Cotopaxi slope and park gate, conditions at Quilotoa and the waterfall route out of Baños depend on the trip day. At Ingapirca the two institutional price tables agree on the USD 2 fee for ages 18–64 and disagree on younger admission categories and group size. The guide quotes only the shared adult category.
- **Events and meals.** Carnival falls on 8–9 February 2027 on the national calendar. Municipal parade times, concert tickets and Peguche visitor access still depend on the 2027 programmes and local invitations. Restaurant house prices belong to a named kitchen, with the serving and tax basis where stated. Market stalls set their own prices.

## Prices for two

The cost guide prices **ten nights** for two nonresident British adults sharing a room, including five Quito nights before the islands, four in Puerto Ayora and one last Quito night. Ground spending with the 10% allowance comes to **USD 2,091.80 / 2,834.26 / 3,781.36** for the budget, mid-range and comfort examples. Meals use local menus, with the included Otavalo lunch counted once. Ground travel covers both directions through the Baltra transfer and four airport legs in Quito. The alternative with domestic flights uses two published LATAM one-way minima only to illustrate the arithmetic. No quote established two eligible nonresident seats with bags on matching dates. Iberia’s London example covers a longer trip. Street or market prices, travel-date insurance, hotel taxes where the tariff is silent and live room inventory remain open. The stay guide groups 18 named hotels across six bases.

## Photographs

Each of the 19 articles has four distinct location photos. The [photo ledger](../../content/ecuador/photos.json) records all 76 original file pages, authors, commercial-use licences, provenance hashes, captions, alt text and changes. The 1200 px WebP uses quality 75 and the 800 px WebP uses quality 78. All original source pages and all converted compositions were inspected. Compared with 412 images in other country ledgers, the minimum perceptual-hash distance across editions or within Ecuador was 10; no image source repeats. Licences comprise 46 CC BY-SA 4.0, 12 CC BY-SA 2.0, nine CC BY-SA 3.0, three CC BY 2.0, three CC BY 3.0, one CC BY 4.0 and two CC0. The displayed credit includes the title where the licence requires it and requested attribution wording where applicable.

## Writing-stage checks

Each guide was scored by a worker who had not edited it. The second readings followed changes to the lodge walk, regional warnings, solo arrival, cost basis, island stay and airline booking details.

| Planning | Score | Places and itineraries | Score |
| --- | ---: | --- | ---: |
| First trip | 8.6 | Quito | 8.5 |
| Entry | 8.7 | Otavalo | 8.8 |
| Transport | 8.8 | Cotopaxi and Quilotoa | 8.8 |
| Best time | 8.7 | Baños | 8.5 |
| Where to stay | 8.7 | Cuenca | 8.8 |
| Festivals and events | 8.6 | Galápagos | 8.8 |
| Food | 8.7 | Seven days | 8.6 |
| Money | 8.7 | Ten days | 8.7 |
| Health and safety | 8.7 | | |
| Solo female travel | 8.6 | | |
| Trip cost | 8.8 | | |

- Standard `site/generate.py` and `tools/validate.py` with origin `https://latamvela.com` both passed. The generated site has 284 pages, zero indexable pages and 103 previously published articles across other countries. Ecuador’s country page carries `noindex,follow`; none of its 19 draft article URLs are emitted. There are no Ecuador translations.
- Standard unit discovery ran 343 tests, one skipped and no failures. All 19 individual `article_check.py` calls exited 1 solely for the release-only `review.factCheckedOn`. The independent reviewer owns that field. There were no article, image or link-target errors in addition to that release condition.
- The private preview passed the 19 drafted records directly to the regular generator’s article and country-page renderers. At a 390 px viewport, a browser clicked each guide from the Ecuador hub, loaded its hero image, and opened the sources and credit sections. All 19 guides carried noindex, the original file and licence links were present for all 76 photographs, and no article overflowed the viewport. Both itinerary maps followed the booked nights (3+1+2 and 3+4+2). The route figures were also inspected with the English, Polish and German interface labels. This preview is local scratch output.
- The 19 guides have 280 dated citations across 173 distinct source URLs. Every section carries its writing-stage `asOf` date. `edition_lint.py ecuador` and the `--urls` run both reported zero errors, warnings or info. On the last URL run, 162 sources returned HTTP 2xx. One source returned 301 (Mercure’s redirect loop), one 403 (the municipal ANT tariff index), four 406 (two TelefériQo URLs, Cooperativa Baños and Hotel Otavalo) and five 503 (Cancillería’s food-map PDF, Quito’s municipal terminal notice, the Interior Ministry extension PDF, Australia’s travel advice and the Labour Ministry wage PDF). Each affected guide records its link-check outcome in its own review notes. The automated link check leaves fresh access to those 11 URLs open. Other research-only gaps, including inaccessible booking engines, are recorded next to the affected guide.
- Verified content revision: `4a21b6fe2d53d4352fc8bf1eed48af7346bf6b60`. The photo commit is `17b5b8b`. A subsequent documentation-only commit records these revisions and results.

## 2026-11-30 Translation completed for review (stage `translated`)

Branch `claude/project-thread-wlosz6`, draft PR #58. English source: `f14fc71e` (the Guayaquil follow-up after PR #24); every overlay's `sourceModifiedAt` matches it. Statuses stay `translated`; the independent review of all 14 languages is still to come.

- **es pt fr it sv da no** were translated by another account's Claude on branch `claude/clever-wright-jufgf6` (7 commits, no PR) before it hit its limit. Only mechanical work was added here: food-ecuador and festivals-and-events-ecuador have two English keywords and `translation_check.py` needs three, so each language got a third keyword in the overlay (local search phrase for "Carnival in Ecuador 2027" / "typical Ecuadorian food"). `translation_batch.py apply` rebuilds keywords from the English count, so a re-apply of these two guides drops the third keyword again (`.work/kw3.py` in the session re-adds it; or give the English a third keyword). These seven languages had no independent fidelity read.
- **de nl fi pl cs hu ro** were translated by Claude (translator stamp "Claude"): 1,702 strings per language (19 guides + country.json) in four chunks, each by a separate worker. Then an independent fidelity read of every string by fresh workers (two per language, never the translator), then a cross-language sweep of 30 misreadings found in other languages.

| Lang | Strings read | Fidelity fixes | of which booking-critical | Sweep fixes |
| --- | ---: | ---: | ---: | ---: |
| de | 1,702 | 41 | 7 | 12 (+1) |
| nl | 1,704 | 54 | 2 | 27 (+2) |
| fi | 1,698 | 70 | 6 | 7 |
| pl | 1,702 | 44 | 3 | 28 (+1) |
| cs | 1,702 | 49 | 1 | 10 (+1) |
| hu | 1,702 | 67 | 8 | – (read with the full pattern list) |
| ro | 1,702 | 74 | 2 | 13 |

Fix counts include name-consistency fixes across the four chunks (Galápagos Governing Council, Biosecurity Agency, Tourism Observatory, UK FCDO labels, risk agency, Itabaca Channel and barge, Mariscal Sucre airport).

- **Checks now:** `translation_check.py` 0 errors in all 14 languages (19 overlays each; remaining warnings are checked false positives: negation prefixes, "noon" as 12:00, "24 de ore din 24"). `translation_numbers.py` applied (8 fi strings). `translation_qa.py`: 0 short strings in every language; hu "register" 103 are suffix false positives ("USD", "majd", "marad"). Build and validate with origin pass (420 pages); unit tests 345 OK.
- **For the reviewer, sentences misread in at least one language** (check them in all 14, including the seven not read here): ecuador-7-days `answer` "Reserve the two southern transfers" (not a direction; one runs north); Guayaquil "checks in again on the second floor" (= upstairs; galapagos sources[24], first-trip, transport); transport `faqs[2].a` "includes Quito city or the airport in its USD 110 sedan rate" (one or the other); solo-female "you may wait up to 48 hours"; cuenca "park ticket"; ecuador-10-days "Price the outward and return sectors for each passenger's residence category" and "protected itinerary"; trip-cost "before the buffer" (= excluding the 10% allowance) and "If they cannot get you through" (the operator); galapagos "nonresident foreign adult", "Digital declaration from 72 hours before travel"; entry "The island tourist year runs from the first entry" (to the islands), "Canada tells … to", "The health ministry directs … to complete it"; "parish" (administrative); "fresh cheese"; "Lobito bus" (operator); "A double or matrimonial room"; health-and-safety "The Tulcán corridor is for imperative journeys" (no added "only"); country.json "A highland road trip".
- **Not fixed here (Codex-era languages):** country.json descriptions over 170 characters in pt (178) and fr (197); `translation_check.py` does not test country.json.

## 2026-11-30 Translation review, all 14 languages (stage `reviewed`)

Reviewer: a separate, fresh Claude session (thread "エクアドル翻訳レビュー"), branch `claude/project-thread-cip75z`, which contains the PR #58 commits. **Exception approved by Yuki (2026-11-30):** de nl fi pl cs hu ro were translated by Claude, so Claude reviewing Claude's work breaks the usual "the checker never produced it" rule. Yuki approved a separate, fresh Claude session as reviewer. No worker in this review translated or read Ecuador before. All 266 overlays are now `reviewed`. `liveLanguages` stays `["en"]`, so nothing new is indexed.

Method (strict, every language):
1. **Two full fidelity reviews (r1, r2)** of every string, two fresh workers per language per round (Group A: country.json, first-trip, entry, transport, health-and-safety, money, trip-cost, best-time, solo-female, galapagos; Group B: the other ten guides). The r2 workers checked the growing watchlist first and did not revert r1 fixes.
2. **Cross-language sweep:** every string fixed in any language (476–500 rows per language) was re-read in all 14.
3. **Short-field sweep:** every string whose English is under 120 characters (1,328 rows per language: titles, descriptions, labels, supports, alt text, hotel and food fields).
4. **Strict 150-row sample** per language (acceptance: at most 5 rows with a real error, at most 1 booking-critical), counted before fixing.
5. **Targeted sweep** of every string with a neutral airport transfer, ride or journey (55 per language), because samples kept finding a direction added.
6. Mechanical: `translation_check.py` 0 errors in all 14 languages; country.json descriptions shortened to 170 characters or fewer in every language (pt and fr flagged earlier; de it es nl hu ro were also over).

Strings patched per stage (one error can touch two fields):

| Lang | r1 | r2 | Cross | Short | Sample (seed 7301) | Result |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| de | 30 | 37 | 5 | 10 | 2 / 0 bc | pass |
| fr | 98 | 56 | 7 | 31 | 1 / 0 | pass |
| it | 81 | 60 | 21 | 27 | 2 / 1 | pass |
| es | 57 | 64 | 13 | 5 | 2 / 2 → **fail**; transfer sweep; seed 7403: 3 / 0 | pass |
| sv | 116 | 71 | 20 | 13 | 1 / 0 | pass |
| nl | 11 | 42 | 16 | 18 | 4 / 0 | pass |
| da | 82 | 99 | 9 | 10 | 5 / 1 (limit); confirmation seed 7402: 1 / 0 | pass |
| no | 88 | 90 | 12 | 9 | 1 / 0 | pass |
| fi | 19 | 37 | 5 | 8 | 1 / 0 | pass |
| pl | 15 | 43 | 10 | 4 | 1 / 0 | pass |
| pt | 74 | 50 | 13 | 5 | 1 / 0 | pass |
| cs | 17 | 50 | 4 | 5 | 0 / 0 | pass |
| hu | 24 | 57 | 9 | 2 (+14 room types) | 1 / 0 | pass |
| ro | 36 | 28 | 4 | 6 | 2 / 0 | pass |

The transfer sweep fixed 33 more strings (fr it no ro pt es nl pl cs fi hu; de sv da clean). pt uses você with European vocabulary throughout (no tu forms found).

English sentences misread in at least one language (check them first in any later re-translation):
- Price wording: "before X" = excluding X; "starting price / starting fare" = the lowest advertised price, not a taxi flag-fall or a "departure" fare (ro, hu, sv, no, da); "each way" = per direction; "Price X" = find the price, not set it.
- Direction: neutral "airport transfer", "airport rides", "whole airport journey" got "from/to the airport" in almost every language; "the two southern transfers" is not a direction; "Quito–Baños city transfer" = between Quito city and Baños; "return transfer" in trip-cost = hotel to Baltra (correct as one-way).
- Names: "Ecogal airport" = Ecogal, operator of Baltra airport; "Ministry of Government" ≠ Ministry of the Interior; "Official Register" one name per language.
- Galápagos: "Island sailing conditions" = around the islands, not between them; "island flights / airfares" = flights to the islands; "nonresident" = not resident in Ecuador; "airside" on a domestic connection is not an international transit zone; "included in its own ticket" = the ferry company's ticket; "island-grown beans" = coffee; "seafood" ≠ fish only; "against a land-based stay" (not the mainland).
- Modifiers dropped: "public" in "local and intercity public buses"; "longer" village-to-village hike; "standard" fare; "restaurant" prices; peanut in "nut allergy"; shellfish includes octopus.
- Others: "double" vs twin (hu "kétágyas"); US "second floor" = upstairs; "civic" = municipal/secular; "parish" = parroquia; "late procedure" = for late applications; "For either season" (not "both"); "when to wait for a local programme" (advice); "Arrange a late taxi" (late in the evening); "If they cannot get you through" (the operator).

Checks at handover: `translation_check.py` 0 errors in all 14 languages (remaining warnings checked: "24 heures sur 24", "noon" as 12:00, 2027 in the festivals answer, negation cues carried by prefixes/suffixes). Build and validate with origin pass (420 pages, 244 indexable). Unit tests: 345 OK (1 skipped).

Left as is (consistent and correct, noted for a later style pass): it "airside" used as a loanword (15×) and "pranzo fisso"; da "airside" loanword; health-and-safety sections[4].title in de fr it no ro sv says "to the airport" where the paragraph is about reaching Baltra.

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/ecuador/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-ecuador | 995 | 2,512 | 9 | 6 | 35 | 8.4 |
| first-trip-ecuador | 775 | 2,515 | 8 | 6 | 47 | 8.0 |
| ecuador-trip-cost | 1,360 | 2,321 | 8 | 5 | 54 | 8.1 |
| where-to-stay-ecuador | 656 | 2,541 | 9 | 6 | 47 | 7.4 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/ecuador/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| banos | 607 | 2,232 | 7 | 6 | 29 | 7.6 |
| cotopaxi-and-quilotoa | 708 | 2,301 | 7 | 6 | 25 | 7.0 |
| cuenca | 664 | 2,282 | 7 | 6 | 31 | 7.7 |
| galapagos | 1,075 | 2,339 | 8 | 6 | 47 | 8.2 |
| otavalo | 521 | 1,953 | 7 | 6 | 13 | 7.5 |
| quito | 554 | 2,322 | 8 | 6 | 36 | 8.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): Cuenca with more time, flying from Quito; new Otavalo and Quilotoa Loop bases; Galápagos and seven-day totals recomputed (where-to-stay, first-trip, trip-cost).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/ecuador/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-ecuador | 674 | 2,007 | 8 | 6 | 26 | 8.3 |
| ecuador-10-days | 1,104 | 3,671 | 12 | 6 | 66 | 8.5 |
| ecuador-7-days | 794 | 3,295 | 10 | 6 | 53 | 8.0 |
| festivals-and-events-ecuador | 587 | 2,220 | 7 | 6 | 32 | 7.6 |
| food-ecuador | 613 | 2,204 | 8 | 5 | 24 | 8.0 |
| health-and-safety-ecuador | 1,004 | 2,523 | 9 | 6 | 25 | 7.5 |
| money-ecuador | 535 | 2,005 | 8 | 6 | 32 | 7.0 |
| solo-female-travel-ecuador | 726 | 2,219 | 8 | 6 | 23 | 7.7 |
| transport-ecuador | 903 | 2,509 | 9 | 6 | 31 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): trip-cost and first-trip say what the itineraries add (the TelefériQo; the full-day car through Cotopaxi, about USD 1,730 for two for the mid-range week); island flights USD 317-415, out to Baltra and home from San Cristóbal (galapagos, first-trip); Mama Negra in September and November (cotopaxi-and-quilotoa); La Casona de la Ronda and Hacienda Los Mortiños as the itineraries' hotels, Llullu Llama's VAT line and the state of emergency by its start date (where-to-stay).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check ecuador cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 0/0. The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

6 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

4 Hungarian overlays of the current English (best-time-ecuador, entry-ecuador, health-and-safety-ecuador, money-ecuador) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: ecuador-trip-cost, health-and-safety-ecuador, money-ecuador, where-to-stay-ecuador.
## French wave 2 (2026-12-06, claude/fr-wave2)

2 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check ecuador fr` 0 errors; marked reviewed, then published.

## Family, SIM/eSIM and day-trip guides (2026-12-08, branch claude/project-thread-5et4uy)

Four new practical guides, published in all 15 languages: `family-ecuador`, `connectivity-ecuador`,
`day-trips-from-quito`, `day-trips-from-cuenca`. Stay22: family and day-trip guides carry `hotelBases` with the
same named hotels as `where-to-stay-ecuador` (shared rule for the 11 countries: `edition_lint` and
`answer_booking_allowed` accept `family-` and `day-trips-` slugs); the SIM guide gets the generated
"rooms for your first nights" box (`FIRST_NIGHTS_RE` now includes `connectivity-`).

- English: written by four independent writers, blind-scored once (family 7.5, SIM 6.5, Quito 7.5, Cuenca 7.5),
  one editing pass to that list, independent fact-check of every guide and of the round-1 additions, closed by
  checklist (no re-score). Open gaps stated in the text: Movistar/CNT sites unreachable (Claro only), no official
  Mindo coach terminal, no published taxi tariffs (Quito; Cuenca minimum only), no official El Chorro de Girón
  height. English issue for later: the Baltra Lobito bus child age is "under 11" on the park page and "under 12"
  on Lobito's own page (guides follow the park).
- Translations: Claude Sonnet, one worker per language; independent full fidelity read of all ~736 strings per
  language (about 160 fixes in total, hu 29, no 25, da 21, fi 19); cross-language check of 13 risky sentences
  (72-hour declaration window, one-way Papallacta car, Ruta Shuttle free cancellation, Quilotoa "one to three
  nights", TelefériQo standard fares, directionless airport transfer, Galápagos cruise signal); residual sample
  seed 8812, 150 long rows per language: serious errors sv 1, it 1, da 1, nl 1, pl 1, all others 0 (all PASS,
  Yuki's rule 0-1). Overlays marked reviewed, then published.

## 12 December 2026 — published guide corrections (codex/ecuador-dec12-facts)

Base `64ebef86`. Seven existing guides. Checks below use 12 December 2026 UTC. Only the changed facts
were reviewed. All other source dates and the publication status of each overlay remain as before.

- **Safety.** [Registro Oficial, fifth supplement 408](https://www.registroficial.gob.ec/quinto-suplemento-no-408/)
  published Decree 532 on 12 November. It extended the state of emergency for 30 additional days in eight
  provinces, including Pichincha. [The Constitutional Court](https://www.corteconstitucional.gob.ec/dictamen-6-26-ee-26/)
  limits the original Decree 498 to the eight provinces. The [UK](https://www.gov.uk/foreign-travel-advice/ecuador)
  dates the extension from 11 November. [Germany’s advice](https://www.auswaertiges-amt.de/de/service/laender/ecuador-node/ecuadorsicherheit/223232)
  still lists those provinces on 11 December, with the text unchanged since 1 December.
  I could not establish a precise expiry or a subsequent measure from the Ecuadorian texts available,
  including [issues 426 and 427](https://www.registroficial.gob.ec/245427-2/) and the accessible
  [supplements](https://www.registroficial.gob.ec/255776-2/). The PDF of the fifth supplement to 427
  did not open. The safety guide no longer gives 10 December as the end. Quito, both itineraries and
  where-to-stay now direct readers to local notices and checkpoint instructions. Recheck new decrees
  before giving a current end date or describing restrictions as lifted.
- **Baltra.** The [national park](https://galapagos.gob.ec/informacion-de-interes-para-la-llegada-a-las-islas/)
  lists USD 5 per adult and USD 2.50 for children under 11 for the bus from Baltra airport to the Itabaca
  Channel (about ten minutes). The barge costs USD 1 separately. [Lobito](https://lobitogalapagos.com/)
  previously listed under 12 on 8 December. Its homepage now showed a challenge and the [ticket terms](https://tickets.lobitogalapagos.com/terms)
  required JavaScript. No new operator verification date was assigned. Both the family and transport guides
  ask readers to check the fare for age 11 with Lobito. The unconfirmed departure frequency was removed.
  The children in the family example are 6 and 9, so USD 15 for four bus tickets and USD 49 with the
  barge and pickup remain correct.
- **Translation review.** Direct changes by stable ID from the existing published overlays, no translation
  service. An independent reader compared all 12 changed IDs in each of 14 languages (168 comparisons).
  Clarified the Czech pickup capacity, fixed a Portuguese resident-fare phrase and explicitly attributed
  the German advisory in every language. A second check compared the changed IDs and the untouched overlay
  fields with the base. No status changes, no new guides. Register scan matches on these IDs were Danish
  sentence-initial `I` and Hungarian currency, names and suffixes. No short, duplicate or wrong-language
  candidates on the changes. All seven English article checks passed. See the draft PR for final build,
  translation and generated-route results.
