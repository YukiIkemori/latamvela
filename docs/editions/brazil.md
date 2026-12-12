# Brazil edition log

## Family, SIM/eSIM and day-trip guides · translation-reviewed · 12 December 2026

English source `4f62478f372d4be3f5b8b83cd192b4383fc91f0c`, reviewed overlays `e07f34af310ec5f6e5ac21ae83a3f0e3919250b4`. All 70 translations are `reviewed`. English and registry entries remain `drafted`. No release. The existing 22 guides in each language are unchanged.

Independent readers compared all 873 strings per language with English, then a fresh reader checked all 368 long strings including sources. A separate judge checked 150 long strings without sources plus 30 short strings per language. The three sample columns count errors before corrections, with booking errors included in the long count. Each first sample passed (at most five long errors, at most one booking error). Corrections and [cross-language checks](brazil-family-sim-daytrips/phase7-crosscheck.md) did not change the scores. The requested medium effort applied to the judges too. No external translation service.

| Language | Seed | Long | Booking | Short | Errors | Warnings (5) | Warnings (27) |
|---|---:|---:|---:|---:|---:|---:|---:|
| de | 26121200 | 0 | 0 | 0 | 0 | 7 | 61 |
| fr | 26121201 | 0 | 0 | 2 | 0 | 4 | 69 |
| it | 26121202 | 3 | 0 | 1 | 0 | 4 | 61 |
| es | 26121203 | 1 | 0 | 0 | 0 | 4 | 37 |
| sv | 26121204 | 2 | 0 | 0 | 0 | 14 | 45 |
| nl | 26121205 | 2 | 1 | 1 | 0 | 0 | 22 |
| da | 26121206 | 1 | 0 | 1 | 0 | 0 | 18 |
| no | 26121207 | 2 | 0 | 0 | 0 | 14 | 38 |
| fi | 26121208 | 2 | 1 | 0 | 0 | 9 | 67 |
| pl | 26121209 | 2 | 0 | 0 | 0 | 8 | 62 |
| pt | 26121210 | 1 | 0 | 0 | 0 | 5 | 51 |
| cs | 26121211 | 4 | 1 | 0 | 0 | 23 | 114 |
| hu | 26121212 | 3 | 0 | 1 | 0 | 0 | 26 |
| ro | 26121213 | 3 | 1 | 0 | 0 | 10 | 66 |

The 70 overlays have 0 translation errors and 102 warnings. Readers checked number formatting, centuries, names and negation or limitation cues. The number tool's suggestions for clause numbers and Brazilian legal identifiers were excluded. No short or cross-language duplicate candidates remain in scope. Register matches were ordinary Hungarian suffixes, Danish prepositions, Spanish subjunctives or app names and Italian references to Lei Áurea. Two Portuguese source notes triggered language detection in error. The independent samples found and corrected 26 long errors including four booking issues and six short errors.

Build and validation for `https://latamvela.com` passed with 4,276 pages, 4,156 indexable and 249 published articles per language. Validation reused the input cache for unchanged published translations and reported 6,467 existing translation warnings. A separate private Chromium preview followed each language home page through the Brazil hub to the five guides at 390 px. All 70 passed checks for headings, image decoding, tables, page width and Stay22 link attributes and campaigns. No live booking or payment was attempted.

The translation commits did not change English, the registry, photos, existing guides or shared code. The branch had no conflicts with main at `64ebef86`. Keep the PR in draft. Before a separately authorised release, recheck the TUPA age boundary, time-sensitive December 2026 taxi exception and gaps in the English log below.

## Family, SIM/eSIM and day-trip guides · English acceptance · 12 December 2026

Branch `codex/brazil-family-sim-daytrips-en-review`. English source `4f62478f372d4be3f5b8b83cd192b4383fc91f0c`. All five articles and registry entries remain `drafted`. No translation, publication, PR, CI or merge. Use this English commit for the next separately authorised translation stage. Keep all 15 languages together for release.

The branch starts at main `64ebef86`. The Brazil registry, original drafts, photos, independent checks and handoff were carried over with source commit references from `cb61190f`, `d0a5ee37` and `5d48139f` on `claude/project-thread-fu5vl9` (tip `df17d565`). The Stay22 rules from `f1484aaa` were already on main. The final RESUME note was retained and the generated 8 December freshness reports were omitted. The original handoff branch is unchanged.

### Independent checklist

Five editors worked separately on the [original findings and fact reports](../handoff/brazil-family-sim-daytrips/). A sixth reviewer checked only those findings. No new scores. A gap means that the guide names an unconfirmed detail and gives the reader a practical next step. The named hotels are intentional under Yuki’s Stay22 rule.

- **family-brazil** — Pass. F1 gives GIG counters, tariff bands, the temporary December exception and vehicle limits. The linked airport fare PDF could not be read, so the fixed fares use the reproduced municipal resolution. Ask the operator about SUV pricing and pushchair space. F2 distinguishes both parks and the Argentine student conditions. F3 retains hotels and removes restaurant names. F4–F8 cover room occupancy, Praia Vermelha, whale locations, the Centro warning, national repellent guidance and a daytime coach.
- **connectivity-brazil** — Pass. F1–F2 disclose two gaps, the start of an early Claro purchase and passport-only activation at Aerochip. Buy and activate on arrival, or use a Claro shop for a physical SIM. F3 adds Vivo and TIM pricing from their now-readable pages. F4–F5 preserve the previous two-person correction and removal of market shares. The physical SIM price remains unconfirmed. F6–F7 state the regional coverage limits and both roaming exclusions.
- **day-trips-from-rio-de-janeiro** — Pass. F1 uses Cometa’s journey range for the same route. Única’s duration is unconfirmed. F2 adds two sights. F3 is partial, with a meal and rides included but no confirmed distance or exact station-to-park fare. F4–F7 add two walks, correct the Niterói half-day arithmetic, advise cash and remove another operator’s boarding charge. Check terminal fees and the last Teresópolis bus for the actual date. F8 is the hotel exception.
- **day-trips-from-salvador** — Pass. F1–F2 add the Recôncavo private trip and two named schooner options with booking details. F3 is partial. The Praia do Forte model includes food and excludes castle admission and a possible detour charge. Cachoeira lunch and itinerary changes are unpriced. F4–F6 add the Mar Grande walk, distinguish the airport bus from the Águas Claras coach and explain return arrangements. Águas Claras fares and running times remain uncertain. F7 is the hotel exception. F8 removes the unequal comparison because the Ilha Bela terminal charge is unclear.
- **day-trips-from-sao-paulo** — Pass after a second pass on F4. F1–F2 give the tourist train booking channel and return, bus 424 on weekends and holidays, and the weekday alternative. Later sales dates, train fares and Line 10 journey time remain unconfirmed. F3 excludes the closed aquarium. F4 now includes both museums and two lunches using an August 2026 village buffet estimate, about R$180 in total. F5 prices the Embu bus. F6 names the operator and terminal but lacks confirmed fares, running times and frequency for Campos do Jordão and São Sebastião. F7 distinguishes the 2026 Holambra coach example from the 2027 show tickets. F8 is the hotel exception.

All nine critical findings were fixed or explicitly qualified. The independent reviewer counted 6/6 other findings fixed for family, 5/5 for connectivity, 5/6 for Rio, 4/5 for Salvador and 4/5 for São Paulo, excluding hotel-only findings. The three partial items are Rio F3, Salvador F3 and São Paulo F6. Only São Paulo needed two passes.

### Checks and limits

- All five article checks passed. Brazil edition lint across 27 articles found 0 errors and 8 warnings. Four concern product spellings in these drafts (WhatsApp twice, YouTube and LiraBus). The other four concern existing published articles (one Rio personal recollection and three WhatsApp spellings). No edits to those articles.
- The 26 images were visually reviewed and have distinct source hashes. Commons author and licence spot checks covered at least three per guide. Some individual file pages were inaccessible, so other photos in the same guide were sampled. The GRU photo now credits Arne Müseler’s website. The existing named hotel records match the stay guide. Connectivity keeps the generated first-nights box.
- Chromium ran from the English home page through the Brazil hub to all five drafts at 390 and 1366 px. Only the isolated browser session received the extra cards and pages, generated with the normal renderer. Horizontal tables scrolled to the last column. No page overflow, broken local article links or failed article images. Stay22 links retained `aid=mononippon`, article-specific campaigns and sponsored/noopener. The regular build omits the drafts from the Brazil listing, output directories and sitemap. Live draft pages, external booking flows and an exhaustive source URL scan were not tested.
- Local build and full validation used `--origin https://latamvela.com`. The initial full check covered the existing published site. The final build reused validation results only for unchanged inputs. 4,276 pages, 4,156 indexable, 249 published guides, 0 errors and 6,467 translation warnings on existing content and site copy. No overlays for these five drafts were involved.

For later maintenance only, check the existing Rio and transport guides against the temporary December 2026 taxi exception. Earlier handoff flags for the Pantanal Discovery 2027 dorm price and Salvador’s intercity terminal remain outside this batch. No edits were made to published guides.

## Translation draft · 30 November 2026

Branch `codex/brazil-translation`. Source English commit `1a2a01172c3e3a968160a2178101e9a532ea037c`. Compared all 22 English articles with main at `1574c009ddc253a16e8b6fd50ebd6ddf18f4e98f`. Each language contains 22 translated article overlays and a country hub. The drafts use the stable-ID source packets. The normal site build retains its English-only publication controls. Local reader previews exercised the production overlay merge and renderer for every article and hub. The English data supplies any costSummary.

The cross-language checks cover BRL and foreign-currency comparisons, the nationality of the passport holder, departure country, destination, regional advisory scope, and per-person and shared prices.

The ten-day descriptions distinguish the five nights in Rio and four in São Paulo, consistent with the English itinerary. Two accepted guides use different MASP senior thresholds (over 60 and 60 or older). Recheck the museum rule before publication. The number-format tool can propose changing the aviation identifier SBFI AD 2.2. Keep the identifier verbatim. All 308 article overlays and 14 hubs rendered locally. The normal build and validator passed with 420 pages and 244 indexable.

The structural checker and number-format patch check ran separately for every language. Structural warnings include lexical negation or number-expression candidates. Register and language detections are reported as candidates. Independent review and publication decisions remain pending.

| Language | Guides | Errors | Structural warnings | Number patches | Short | Register candidates | Other-language candidates |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| de | 22 | 0 | 4 | 0 | 0 | 0 | 0 |
| fr | 22 | 0 | 0 | 1 | 0 | 0 | 0 |
| it | 22 | 0 | 21 | 1 | 0 | 4 | 0 |
| es | 22 | 0 | 12 | 1 | 0 | 8 | 0 |
| sv | 22 | 0 | 10 | 1 | 0 | 0 | 0 |
| nl | 22 | 0 | 1 | 0 | 0 | 0 | 0 |
| da | 22 | 0 | 11 | 1 | 0 | 37 | 0 |
| no | 22 | 0 | 17 | 1 | 0 | 0 | 0 |
| fi | 22 | 0 | 15 | 1 | 0 | 0 | 0 |
| pl | 22 | 0 | 10 | 1 | 0 | 0 | 0 |
| pt | 22 | 0 | 8 | 1 | 0 | 2 | 0 |
| cs | 22 | 0 | 29 | 1 | 0 | 0 | 0 |
| hu | 22 | 0 | 11 | 1 | 0 | 59 | 0 |
| ro | 22 | 0 | 1 | 1 | 0 | 0 | 1 |

## English acceptance — 30 November 2026 (stage `english-reviewed`)

**Status: all 22 guides reviewed** (`review.status` and registry `published`); the country stays `hidden` until Yuki decides to launch. `foz-do-iguacu` was accepted on 2026-11-30 after Yuki chose to publish it (see below). Acceptor: Claude, from the precheck head `6d51468`. Merged in [PR #11](https://github.com/YukiIkemori/latamvela/pull/11) as `473bcdd` (473bcdd1d4f601fb1fbbc498aa07131886bb274b); translation starts from it.

**Measured first** ([audit](../precheck/brazil/audit.md)): verify 60 quotes (seed 29996), 40-claim recheck (seed 17225) 34 agree, 1 ledger-only miss, 5 blocked.

**Full-text fact check of all 22 guides**, booking-critical guides (entry, health and safety, transport, first trip, money, Rio, Foz, cost, 7 and 10 days, Pantanal, Lençóis, Manaus) a second time at depth. About 75 fixes: safety advice aligned with the UK and Canada in the national, city, stay and solo guides; cash limits on departure and minors' documents in entry and money; concession and child rates; MASP holiday closures; Corcovado works and Paineiras refund terms; Lençóis boat crossing charge; yellow-fever entry vs recommendation in Pantanal and Manaus; Florianópolis cash at terminals "during 2026"; dated fare and sold-out sentences softened. Cost arithmetic and the 7/10-day night counts recomputed: correct. The changed sentences have ledger verdicts: 442 claims, 276 ok, 161 general, 5 unverifiable, 0 problems.

**Foz do Iguaçu held as drafted.** Canada advises against non-essential travel within 20 km of the Paraguay border; IGU airport and the Brazilian park visitor centre are inside that band. The precheck removed the stay and flight fields, so the guide fails the release check (no hotel bases, no airport), and it would send readers into an advisory area. Decision for Yuki: keep it as a warning-only page without booking boxes (needs a generator exception), point readers to the Argentine side, or drop it.

**Foz do Iguaçu accepted 2026-11-30.** Yuki chose to publish it. The warning stays in the title, description, intro, answer and FAQs. The base and airport are now Puerto Iguazú and IGR in Argentina (Canada's Argentina page names cautions only for Greater Buenos Aires and Rosario). No Brazilian base is offered: Foz centre is about 1.4 km and the falls-side area of the Brazilian park about 14.9 km from Paraguay (straight line to INFONA's Alto Paraná polygon), both inside the 20 km band. No booking offers. A new section explains the choice; 6 changed sentences have ledger verdicts (446 claims, 0 problems).

**Photos and offers.** Photos rely on the precheck's opening of all 88 Commons pages and licences (9 replaced there). Viator offers checked by product URL and title only (viator.com blocks scripts).

**Open items (check before booking stays in the text):** visitbrasil.com, Museu do Amanhã and VFS e-visa pages blocked by Cloudflare (Museu do Amanhã price and Wednesday closure rest on the precheck read); LATAM and Iberia fares; whether visitors can use Pix (no official page); US advisory not readable by script (403); 2027 same-date purchasable totals; China ordinary-passport visa waiver extension.

## Independent English precheck • 29–30 November 2026

**Stage 2 has open items.** All 22 English articles remain drafted. Brazil is hidden. Final acceptance belongs to Claude. [Draft PR #4](https://github.com/YukiIkemori/latamvela/pull/4)

**Branch and revision.** `codex/brazil-english` started at `e19c855344ce979f9c9882eff69b08c9bfb9cb5a`. The content and ledger tested below are in [d05425f](https://github.com/YukiIkemori/latamvela/commit/d05425fd81032473bc05094c23428d6e303b39dc). The writer's PR had one commit and no review submissions or comments when checked. On resumption, the branch still matched that commit, while main had advanced 13 commits to `8f72a136c0aff8e3b33c746361a35104e8ddb560`. GitHub reported a merge conflict. Both histories add country rows at the same location in `site/official-sources.json`. Preserve all applicable rows during the later integration.

### Decisions that affect a booking

- **Foz do Iguaçu.** Canada advises against non-essential travel within 20 km of Brazil’s Paraguay border. The IGU aerodrome reference point and the Brazilian park visitor centre both lie inside the band. The article leads with that decision, including on its preview card. A direct flight or a day trip through this entrance still goes inside it. The two-night recommendation and the IGU flight search were removed. The private reader render has zero flight, accommodation or excursion booking boxes. The Argentine park has its own ticket and entry rules. [Canada, Risk levels](https://travel.gc.ca/destinations/brazil#risk)
- **Geographic check.** DECEA’s SBFI AD 2.2 gives the airport reference point as 25°36′01″S, 54°29′06″W, and the park operator gives the visitor centre as −25.613851, −54.479063. Their great-circle distances to the same Paraguayan river-boundary vertex at −25.56434, −54.59516 in INFONA’s Alto Paraná polygon are 11.75 km and 12.88 km respectively. Each distance gives an upper bound on the distance to the border. This establishes the result for those two points only. The SENATUR landmark PDF returned 403, so the published finding uses the independent official polygon. [DECEA](https://aisweb.decea.mil.br/eaip/A%2020-2026_2026_10_29/eAIP/AD%202%20SBFI-en-GB.html) · [Park visitor centre](https://cataratasdoiguacu.com.br/ajuda-e-cuidados/como-chegar/) · [INFONA department boundaries](https://visor.infona.gov.py/server/rest/services/sigi_limites/departamentos/FeatureServer/0)
- **Borders and Rio.** Canada’s 50 km Venezuela band and its seven 20 km border bands are distinct. Only the Bolivia item excludes Pantanal National Park. Canada advises avoiding all travel to Complexo da Maré and Complexo da Penha in Rio. For Galeão journeys it advises avoiding public transport, particularly buses. France’s Venezuela and other mapped frontier zones have different warning levels. France also strongly discourages Rio favela visits and staying in Centro. Germany distinguishes the immediate Venezuela frontier and Rio favela visits. UK regional advice names particular Amazonas river sections and tributaries. A departure from Manaus alone cannot settle whether a river trip follows one. [Canada](https://travel.gc.ca/destinations/brazil) · [UK](https://www.gov.uk/foreign-travel-advice/brazil/regional-risks) · [Germany](https://www.auswaertiges-amt.de/de/service/laender/brasilien-node/brasiliensicherheit-201092) · [France](https://www.diplomatie.gouv.fr/fr/information-par-pays/bresil/conseils-aux-voyageurs-securite)
- **Entry.** Ordinary US, Canadian and Australian tourist passport holders need visitor visas. The electronic option costs US$80.90 including the service charge before any applicable tax. Visa validity and length of stay are separate. The guide distinguishes the British, Irish, EU, Japanese chip-passport and Chinese rules. The Chinese tourist exemption in the diplomatic note runs through 31 December 2026. The separate Chinese e-visa channel is purpose-limited. A 2027 Chinese tourist exemption was not verified. San Francisco’s document checklist is attributed to that post. [VFS tourist application](https://brazil.vfsevisa.com/tourist-visa.html) · [Brazilian consulate](https://www.gov.br/mre/pt-br/consulado-sao-francisco/electronic-visitor-visa-e-visa) · [China exchange of notes](https://concordia.itamaraty.gov.br/ApiConcordia/Acordo/integra-acordo-html/13219)
- **Ten-day cost, two adults sharing.** The middle local allowance amounts to R$3,652.70 for meals, local transport including two shared Galeão taxi journeys, visits and prepaid phone credit. The R$7,299.31 illustration adds room and domestic flight allowances and a 10% cushion. Its Rio room reference is in Lapa and its dated domestic airfare is SDU–CGH. For the actual route, substitute Botafogo rooms and Sunday GIG–GRU seats with bags. The March 2027 lodging check returned R$920 before tax for one Hotel Paraíso standard double, 14–18 March, subject to hotel confirmation. The ibis Botafogo public booking page did not return a price for 9–14 March. No combined London–Rio / São Paulo–London fare was returned by the airline forms. A London–São Paulo return for other dates cannot supply that missing price. The full date-matched air-and-hotel total remains open. [Hotel Paraíso](https://sphotelparaiso.com.br/?reserva) · [Galeão taxis](https://www.riogaleao.com/passageiros/como-chegar-e-sair/taxis-e-aplicativos/) · [Aerotáxi return card](https://www.aerotaxirio.com.br/)
- **Events, seasons and access.** LIESA’s competitive parades are 7–9 February 2027 and the champions return on 13 February. Ticketmaster marked the specified grandstands, individual chairs and frisas sold out on 29 November. This observation does not determine hospitality availability. The Pantanal tour’s published 2027 per-person rates depend on occupancy. Exact room, pickup and boat places still require a dated response. ICMBio’s Pantanal national park requires advance authorisation. Federal Lençóis admission, municipal levies and accredited guiding or transport charges are separate. Current collection of the historic Barreirinhas rates, 2027 Parintins dates, and the 2027 Salvador/Olinda programmes remain open. Rio attraction and museum advice now distinguishes dated van prices, Sugarloaf peak slots, Corcovado access works, weekly and holiday closures, and compulsory reservations. [Ticketmaster Brasil](https://www.ticketmaster.com.br/event/riocarnaval/) · [LIESA](https://liesa.org.br/noticias/260909-ingressos.html) · [Pantanal lodge tour](https://gilspantanaldiscovery.com.br/tours/pantanal-jungle-lodge/)
- **Photos and reader copy.** The independent photo check opened all 88 original file pages and examined the 800-pixel images. Nine selections were replaced, including a disputed Foz credit, a Salvador image without reliable local provenance, and a safety photo with unclear reuse terms. Ten further records received credit or caption corrections. The final selection has 80 CC BY or BY-SA photographs, seven CC0 and one historic Manaus photograph identified as public domain in Brazil and the US. Licence versions, named credits, source links, modification notices, full and small WebPs, and reuse were cross-checked. Source hashes are unique for all 88. The festival guide now opens with a daylight image. [Brazil photo ledger](../../content/brazil/photos.json)
- **Wording for translation.** Airport advice and entry law now appear in separate sentences. The advice about a park day names the specific entrance. Visa validity is separate from stay duration. Rio taxi fares specify the direction, vehicle, tariff and return-card condition. The two itinerary lengths, maps and accommodation splits agree at three plus three, or five plus four nights. Price examples name the currency, party, inclusions and missing quote.

### Claims and independent random checks

The initial 383 ledger rows were all rejudged. After extraction and corrections, 421 current claims remain. Of these, 257 have primary-source support, 161 are editorial choices, questions or headings, and three are the trip-cost model amounts or table without a corresponding package quotation. The arithmetic for all three columns was independently reproduced. The ledger also retains 184 superseded sentences from successive extractions. It records 103 as fixed, two as softened and 79 as removed. These counts include wording and classification changes. Several guides trigger the ledger's advisory threshold for the share marked editorial, especially the itinerary day headings. The claims checker reports zero problems.

| Draw | Eligible supported rows | Automated quote matches | Independent sentence-level result |
| --- | ---: | ---: | --- |
| 1403161510 | 264 | 34/40 | 36 agreed, 4 misses. Three rows mixed source facts with editorial directions. The fourth missed Rio's temporary December 2026 taxi rule. |
| 3495115092 | 257 | 37/40 | 39 agreed, 1 miss. The official Portuguese menu calls the R$14 drink Nespresso coffee. The guide now gives that name and identifies the menu. Its arithmetic is unchanged. |

The first judge examined 30 distinct primary URLs. The two consulates returned 429, so previously read official copies and independent official materials were compared. All four misses were corrected before the second draw. The second judge reopened all 23 cited URLs and consulted five additional official pages. The second sample meets the limit of one miss in 40. Its single miss was corrected, re-extracted and verified separately against the Portuguese menu. The original sample scores are retained. [Sampled IDs and findings](../precheck/brazil/stage-2-samples.json) · [Portuguese breakfast menu](https://icsaopaulo.com.br/menu-cafedamanha-portugues/) · [Rio gazette, 26 November 2026, p. 10](https://doweb.rio.rj.gov.br/portal/edicoes/download/15026)

### Counts by guide

The first four columns describe the current extraction. The last three count superseded sentences.

| Guide | Active | Supported | Editorial | Unverified | Fixed | Softened | Removed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| best-time-brazil | 19 | 14 | 5 | 0 | 2 | 0 | 2 |
| brazil-10-days | 33 | 12 | 21 | 0 | 9 | 0 | 3 |
| brazil-7-days | 39 | 13 | 26 | 0 | 6 | 0 | 2 |
| brazil-trip-cost | 51 | 33 | 15 | 3 | 17 | 0 | 13 |
| entry-brazil | 27 | 20 | 7 | 0 | 8 | 1 | 4 |
| festivals-and-events-brazil | 19 | 12 | 7 | 0 | 3 | 0 | 6 |
| first-trip-brazil | 14 | 10 | 4 | 0 | 4 | 0 | 1 |
| florianopolis | 11 | 6 | 5 | 0 | 0 | 0 | 3 |
| food-brazil | 9 | 6 | 3 | 0 | 1 | 0 | 1 |
| foz-do-iguacu | 15 | 10 | 5 | 0 | 9 | 0 | 9 |
| health-and-safety-brazil | 14 | 12 | 2 | 0 | 6 | 1 | 3 |
| lencois-maranhenses | 21 | 14 | 7 | 0 | 5 | 0 | 1 |
| manaus | 11 | 7 | 4 | 0 | 3 | 0 | 4 |
| money-brazil | 9 | 4 | 5 | 0 | 3 | 0 | 1 |
| pantanal | 15 | 9 | 6 | 0 | 2 | 0 | 5 |
| paraty | 9 | 3 | 6 | 0 | 1 | 0 | 1 |
| rio-de-janeiro | 16 | 12 | 4 | 0 | 1 | 0 | 5 |
| salvador | 8 | 7 | 1 | 0 | 0 | 0 | 2 |
| sao-paulo | 23 | 15 | 8 | 0 | 1 | 0 | 5 |
| solo-female-travel-brazil | 11 | 7 | 4 | 0 | 5 | 0 | 6 |
| transport-brazil | 33 | 22 | 11 | 0 | 12 | 0 | 0 |
| where-to-stay-brazil | 14 | 9 | 5 | 0 | 5 | 0 | 2 |

### Source, photo and release checks

| Check | Result on the Brazil branch |
| --- | --- |
| Normal production-origin generation and validation | 91 pages. Zero indexable pages and zero published articles. Brazil is hidden in the build manifest. The sitemap and English article paths are absent in production output. Hosting retains its noindex header. |
| Article release checker | 22 of 22 drafts fail the required final fact-check date. Foz also reports missing accommodation and airport fields. Supplying IGU would recreate a flight booking button within the Canadian warning area. These release checks remain open for the acceptor. |
| Edition lint including URLs | Zero content errors, warnings or informational notices. Separate URL probe exceptions are listed below. |
| Unit suite | 343 tests run, one skipped, zero failures. |
| Private rendering | All 22 English drafts used the normal article template. At 390 px, images decoded, pages fit the viewport and the source and photo-credit disclosures opened. All 88 credits, related guides and two itinerary maps were checked. The Foz page has zero flight, hotel or excursion booking widgets. |
| Claims and permissions | Every original ledger row and every new extracted sentence received a verdict. All 88 final photos have distinct original hashes. Sources and licence credits render. No release approval dates have been set. |

**Link availability.** The final URL probe flagged 14 URLs separately from the zero editorial lint warnings. Two Nominatim lookups returned 403. Hotel Heritage, HMG, Malie and two Piuval pages returned 406. The San Francisco and Zurich consulates returned 429. The Rio gazette and two Rio taxi resolutions returned 503. Aerotáxi returned no HTTP status. The Barreirinhas gazette PDF returned 404 directly. Its municipal issue record was accessible and is linked in the article. The complete official gazette supported the historical rates. Actual collection remains open. Earlier checks also saw intermittent failures on a WMO station and the UNESCO Paraty PDF. The source checks distinguish those failures from facts directly read on an official page or in a full official document. The OSM lookup endpoints remained unavailable. The two route maps show city-level itinerary stops. [Barreirinhas issue 2253](https://transparencia.barreirinhas.ma.gov.br/index.php?class=export_file&method=export_file_pdf&token=1118&type=DocumentoDiario&extension=PDF)

**For final acceptance.** Refresh live advisories, arrival-document rules, taxes, event inventory, lodging and flight prices for the chosen dates. Review date-dependent offers and any party-size requirements with the operator before setting approval dates. The published-only route graph and final editorial score remain with the acceptor. Resolve the shared advisory-directory conflict at integration. The three budget rows remain unverified as bookable packages even though the calculations reproduce.

### Writer handoff

The writer delivered 22 drafts on 29 November 2026. The independent findings above supersede the draft figures. [Writer handoff and original scores](../runbooks/brazil-handoff-english.md) · [Country plan](../brazil-plan.md) · [Writing brief](../brazil-writing-brief.md) · [Current ledger](../precheck/brazil/english-claims.json)

## 2026-11-30 English live

Country set to `public` with English only (`liveLanguages: ["en"]`, Yuki 2026-11-30: English first). Translations follow country by country.

## 2026-11-30 Translation precheck and review (Claude)

**Status: all 14 languages `reviewed`** (22 guide overlays each; `reviewedAt` 2026-11-30). `liveLanguages` stays `["en"]`, so the translated pages are built noindex until Yuki adds a language. Translator: ChatGPT (Codex), draft PR #38. Reviewer: Claude (main account), lean method as for Peru and Argentina, with a stricter second round.

Method: mechanical checks (translation_check 0 errors in every language; translation_numbers proposed only "SBFI AD 2.2" -> "2,2", rejected: aviation identifier) -> one full-fidelity reviewer per language over all 22 guides and country.json -> one fresh reviewer per language: 150-row residual sample (seed `7319`, drawn after the fidelity fixes; acceptance at most 5 real errors, at most 1 booking-critical) plus a sweep of every short field and of the hard sentences misread in any language. Languages that failed, or whose sampler fixed rows without counting them, got a second full review by a new worker (fr, cs, it, da, sv, pl) and/or a strict resample (seed `8423`, every meaning change counted). Polish failed 8423 on two borderline booking rows (now fixed) and passed a third sample (seed `9531`).

| Language | Fidelity fixes (booking) | Sample 7319 | 2nd full review (booking) | Resample 8423 | Result |
| --- | ---: | --- | ---: | --- | --- |
| de | 31 (6) | 1 (0) | – | – | pass |
| fr | 19 (2) | 8 (3) fail | 9 (1) | 5 (1) | pass (at limit) |
| it | 42 (10) | 8 (2) fail | 29 (3) | 3 (1) | pass |
| es | 26 (2) | 4 (1), undercounted | – | 2 (0) | pass |
| sv | 65 (6) | 3 (0), undercounted | 13 (2) | 5 (0) | pass (at limit) |
| nl | 21 (4) | 5 (1), undercounted | – | 4 (1) | pass |
| da | 35 (9) | 8 (1) fail | 47 (1) | 3 (0) | pass |
| no | 27 (6) | 5 (0) | – | – | pass (at limit) |
| fi | 18 (1) | 4 (1), undercounted | – | 4 (1) | pass |
| pl | 21 (6) | 7 (1) fail | 12 (2) | 4 (2) fail; 9531: 2 (0) | pass |
| pt | 22 (5) | 3 (1), undercounted | – | 2 (0) | pass |
| cs | 26 (2) | 7 (1) fail | 31 (8) | 4 (0) | pass |
| hu | 32 (5) | 3 (0) | – | – | pass |
| ro | 29 (5) | 5 (1) | – | – | pass (at limit) |

Recurring misreadings (check these in Colombia): "before tax / drinks / extras / international flights / buffer" rendered as a time instead of "excluding"; twin and double rates read as prices per bed; "shared room" (two people sharing) read as a dorm; "starting fare" calqued as a taxi flag-fall or initial price; "the only affordable return" read as a round-trip ticket; "Japan's tourist exemption" / "the Chinese e-visa channel" read as destinations instead of passport holders; "the UK tells families to follow" softened to a recommendation; "compare its map and your insurer's terms" read as comparing one with the other; "check that registration and driver match (the booking)" losing "match"; "after dark" as dusk; "holidays" as weekends; "daytime/daylight visits" as day trips; "return ride" as the journey home from the country; directions added to neutral airport transfers and routes; "confirm its price" (the child ticket) losing "its"; "your chosen town" as your home town; short fields dropping "correct", "right", "full", "timed", "Amazon", "Metropolitan", "river stay", "before paying" and the Recife-vs-Rio contrast; "pepper" in acarajé fillings as black pepper; the Sambadrome "three-night pass" as overnight stays instead of parade evenings.

English edit made during the review (meaning unchanged): `brazil-10-days` description "Use nine nights for Rio's coast …" now reads "Spend five nights on Rio's coast and Praça Mauá, then fly to São Paulo for four nights … from one hotel", matching the itinerary; all 14 translations already said 5 + 4. Danish source labels "Visit Brasil" restored to the English labels. The MASP thresholds stay as each English sentence says ("over 60" in one guide, "60 or older" in another): recheck the museum rule before publication.


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/brazil/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-brazil | 679 | 2,343 | 8 | 6 | 31 | 8.5 |
| first-trip-brazil | 626 | 2,033 | 8 | 6 | 29 | 8.0 |
| brazil-trip-cost | 1,115 | 2,369 | 7 | 5 | 39 | 8.0 |
| where-to-stay-brazil | 431 | 2,519 | 8 | 6 | 46 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/brazil/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| florianopolis | 431 | 2,130 | 8 | 6 | 32 | 6.5 |
| foz-do-iguacu | 646 | 2,248 | 8 | 6 | 39 | 6.0 |
| lencois-maranhenses | 534 | 2,305 | 8 | 6 | 24 | 7.5 |
| manaus | 512 | 2,563 | 8 | 6 | 34 | 7.5 |
| pantanal | 587 | 1,919 | 8 | 6 | 26 | 7.0 |
| paraty | 465 | 2,206 | 7 | 6 | 28 | 7.4 |
| rio-de-janeiro | 552 | 2,331 | 8 | 6 | 47 | 8.2 |
| salvador | 493 | 2,341 | 8 | 6 | 37 | 7.7 |
| sao-paulo | 488 | 2,349 | 8 | 6 | 47 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): where-to-stay: Paraty luggage line and Manaus airport sentence follow the destination guides; first-trip and trip-cost already matched.

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/brazil/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-brazil | 471 | 2,161 | 8 | 6 | 23 | 8.0 |
| brazil-10-days | 622 | 3,514 | 11 | 6 | 72 | 7.5 |
| brazil-7-days | 644 | 3,189 | 10 | 5 | 63 | 8.0 |
| festivals-and-events-brazil | 441 | 2,291 | 7 | 6 | 44 | 7.5 |
| food-brazil | 398 | 2,215 | 8 | 5 | 41 | 8.0 |
| health-and-safety-brazil | 579 | 2,305 | 8 | 6 | 13 | 8.0 |
| money-brazil | 468 | 1,974 | 9 | 6 | 33 | 7.5 |
| solo-female-travel-brazil | 381 | 2,205 | 8 | 6 | 22 | 7.0 |
| transport-brazil | 657 | 2,514 | 8 | 6 | 67 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): seven-day week visits MASP by day on the Friday (R$85), so totals are R$2,690 / 4,320 / 6,600 a person (trip-cost, first-trip); the schistosomiasis swimming line of health-and-safety added to foz-do-iguacu and lencois-maranhenses; Manaus's wettest month is April (INMET 1991-2020).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check brazil cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 4/0. The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

3 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

1 Hungarian overlays of the current English (brazil-10-days) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: brazil-10-days, manaus, transport-brazil.
## French wave 2 (2026-12-06, claude/fr-wave2)

2 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check brazil fr` 0 errors; marked reviewed, then published.

## Family, connectivity and day-trip guides published, 2026-12-12 (Claude, integration branch claude/project-thread-l0h8xq)

Accepted independently of the writers (Yuki, 12 December 2026: publish every existing guide). Booking-critical claims were re-read on their official or operator pages (entry and minors' rules, admission and child bands, fares, airport taxis, SIM/eSIM plans); unconfirmable items stay written as "not published, ask the operator". `translation_check` 0 ERROR in all 14 languages. English, registry and all 14 overlays set to published in one go (15 languages at once).
Fix: Catavento half price is for people 60 or over (was "over-60s"), in English and 14 languages. The December 2026 Galeão tariff-2 exception (to 21:00 on 31 December 2026) in family-brazil must be removed or updated in January 2027. Not re-read: Museu do Café page (loads nothing readable).
