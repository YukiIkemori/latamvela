# Mexico edition log

## 2026-11-30 Translation precheck and review (Claude)

**Status: all 14 languages `reviewed`** (23 guide overlays each and the country hub; `reviewedAt` 2026-11-30). `liveLanguages` stays `["en"]`, so the translated pages are built noindex until Yuki adds a language. Translator: ChatGPT (Codex), draft PR #48 from English `1574c00` (Mexico English unchanged since). Reviewer: Claude (main account), the Colombia method with the strict counting rule, planning two full reviews from the start.

Method: mechanical checks (0 errors; the es/da/hu register candidates were all false positives) -> one full-fidelity reviewer per language over all 23 guides and country.json, with the misreading list from Chile, Brazil and Colombia -> a second full review per language by a new worker that first checked every misread English sentence found in round 1 in its own language -> one fresh reviewer per language: 150-row residual sample (seed `4417`; at most 5 real errors and at most 1 booking-critical, every meaning change counted) plus a sweep of every title, description and searchIntent and of the round-2 misreadings. German, Czech and Danish failed that sample and got a third full review and a new sample (seeds `5525`, `5524`, `5523`). Two cross-language checks then took every booking-critical sentence found by any sample or third review into all other languages.

| Language | Review 1 (booking) | Review 2 (booking) | Sample 4417 | Review 3 (booking) | Resample | Result |
| --- | ---: | ---: | --- | ---: | --- | --- |
| de | 41 (15) | 42 (17) | 6 (1) fail | 6 (3) | 5525: 5 (0) | pass (at limit) |
| fr | 38 (12) | 23 (7) | 2 (1) | | | pass |
| it | 31 (14) | 37 (16) | 2 (1) | | | pass |
| es | 20 (3) | 34 (21) | 2 (1) | | | pass |
| sv | 47 (23) | 24 (11) | 2 (0) | | | pass |
| nl | 11 (9) | 31 (23) | 2 (0) | | | pass |
| da | 42 (13) | 63 (40) | 3 (2) fail | 16 (5) | 5523: 0 (0) | pass |
| no | 30 (5) | 45 (19) | 0 (0) | | | pass |
| fi | 25 (13) | 16 (3) | 3 (1) | | | pass |
| pl | 37 (20) | 30 (17) | 1 (1) | | | pass |
| pt | 20 (6) | 37 (27) | 5 (0) | | | pass (at limit) |
| cs | 25 (6) | 32 (13) | 5 (3) fail | 35 (9) | 5524: 1 (0) | pass |
| hu | 25 (8) | 17 (7) | 3 (1) | | | pass |
| ro | 29 (14) | 30 (19) | 1 (0) | | | pass |

Sweeps and cross-language checks after the samples fixed about 220 more strings (2-17 per language in the sweeps; 0-8 per language in each cross-language check).

Recurring misreadings (check these in the next country): "MXN 530 before transport, guiding or food" and every other "before X" in a price total rendered as a time instead of "excluding"; "return transport / a return transfer / a Mexico City return / ordinary adult visitor return / Reserve a return from Valladolid" (round trip) read as the way back, and "arrange the return / ride back" (to the hotel) read as the trip home; directions added to neutral items ("Cancún airport coach", "Its airport services connect with", "airport pickup", "Which airport should my transfer use?", "a Mexico City ticket", "the Chetumal transfer", "Oaxaca airport transfers", "Can I use the Playa coach to reach a Cancún flight?"); "Felipe Ángeles (NLU) needs its own pickup" read as a ride to NLU; "Canada says to carry the record", "The UK says to be very cautious after dark", "Germany says to avoid second- and third-class buses", "France asks visitors to keep close to the Zócalo" softened to "recommends"; "for two sharing a room / six shared hotel nights" read as a dorm; "The nine-night mid-range total of MXN 20,830 each" read as a nightly rate; "Its web package ... includes American breakfast at MXN 1,000" (the price belongs to the package); "Choosing MXN alone does not settle either fee" (settle = remove); "An early reserved return transfer" read as booked early; "Playa is one hour ahead of Valladolid" read as distance; "outward trip" read as leaving the country; "interterminal hours"; "the Moon Pyramid closed until further notice" put in the past; "Before buying a long return ticket" (= for a long stay); "Plan the southern arrival" read as arriving from the south; "Book a daylight ADO coach" read as booking in daylight; "exposed" paths (no shade) read as unprotected; "Keep this route on the west side of Oaxaca" read as a fact about Highway 190; "service" (charge) read as serving; "ride-hailing apps" shortened to "apps"; short fields dropping "festivals", "right", "named", "Peninsula", "real", "Great", "medical", "entry", "tourist" and "season".

Open (English, meaning unchanged, not edited): `solo-female-travel-mexico` sources[5].supports "ADO city transport" is ambiguous (it means ADO coaches into the city, as sections[0].paragraphs[1] says); the Finnish and Hungarian misreading came from it. Portuguese uses você forms throughout (checked for tu forms as on Costa Rica; Bolivia pt on main also clean).

Checker note: the currency check reads "MXN 950 per adult in 2026 and MXN 1,050 in 2027" (bacalar) as three MXN amounts; Hungarian passes only with "MXN 950, 2026-ban; 2027-ben MXN 1050".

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


## 2026-12 English expansion, wave 1 (2 December 2026)

Rewritten and expanded to MenaVela depth under `docs/expansion-2026-12.md`: one writer agent per pair of guides,
a separate checker (claims ledger `docs/precheck/mexico/english-claims.json`, every new claim read against its page),
a blind editor score, one fix round by the writers, then a re-check of every changed sentence by the checker.
Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| entry-mexico | 1,053 | 2,382 | 9 | 6 | 24 | 8.3 |
| first-trip-mexico | 1,001 | 2,531 | 9 | 6 | 44 | 8.0 |
| mexico-trip-cost | 2,040 | 2,373 | 8 | 6 | 62 | 8.0 |
| where-to-stay-mexico | 982 | 2,525 | 8 | 5 | 48 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in
`review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays of these four guides
are stale until re-translated; the site serves the English text at those URLs, noindex.
Cross-guide follow-ups for the itineraries and other guides: `docs/expansion-2026-12-followups.md` (waves 2-3).

## 2026-12 English expansion, wave 2: destinations (2 December 2026)

Same procedure as wave 1 (`docs/expansion-2026-12.md`): one writer agent per group of guides, a separate checker
(every new claim in `docs/precheck/mexico/english-claims.json` read against its page), a blind editor score, one fix round
by the writers, then a re-check of every changed sentence by a checker who did not write it. Gates at handover:
`claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn` 2026-12-02.
Destination guides name no hotel in their text; rooms are in the where-to-stay guide.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| bacalar | 819 | 2,349 | 8 | 6 | 35 | 7.5 |
| cancun | 885 | 2,338 | 8 | 6 | 35 | 7.5 |
| chichen-itza-and-valladolid | 637 | 2,331 | 8 | 6 | 30 | 8.0 |
| merida | 696 | 2,143 | 8 | 6 | 28 | 7.0 |
| mexico-city | 957 | 2,334 | 8 | 6 | 40 | 7.9 |
| oaxaca | 980 | 2,322 | 8 | 6 | 36 | 6.8 |
| playa-del-carmen | 897 | 2,316 | 8 | 6 | 37 | 7.5 |
| puebla | 977 | 2,342 | 7 | 6 | 28 | 7.5 |
| teotihuacan | 903 | 2,194 | 7 | 6 | 26 | 7.8 |
| tulum | 912 | 2,332 | 8 | 5 | 38 | 7.5 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex.

**Wave-1 guides brought in line with the destination guides** (re-checked the same way): Mexico City base moved from the Centro to Roma Norte and Condesa (France advises against colonia Centro); new Bacalar base; Ekab minivan to Chichén Itzá at every level; Oaxaca airport taxi MXN 200-300; totals recomputed (where-to-stay, first-trip, trip-cost).

## 2026-12 English expansion, wave 3: planning and practical guides (5 December 2026)

Same procedure as waves 1 and 2 (`docs/expansion-2026-12.md`): four writer groups (itineraries; transport, money and
health; best time and festivals; food and solo female travel), a separate checker (every new claim in
`docs/precheck/mexico/english-claims.json` read against its page), a blind editor score, one fix round by the writers, then
a re-check of every changed sentence by a checker who did not write it, with an alignment pass on the wave-1 and wave-2
guides. Gates at handover: `claims.py check` 0 problems, `article_check` OK, `edition_lint` 0 errors. `factCheckedOn`
2026-12-05. Practical guides name no hotel; the itineraries take theirs from the where-to-stay picks.

| Guide | Words before | Words after | Sections | FAQs | Sources | Editor score before the fix round |
|---|---|---|---|---|---|---|
| best-time-mexico | 764 | 2,166 | 8 | 6 | 26 | 8.0 |
| festivals-and-events-mexico | 726 | 2,225 | 8 | 5 | 32 | 7.5 |
| food-mexico | 722 | 2,167 | 8 | 5 | 41 | 8.5 |
| health-and-safety-mexico | 1,070 | 2,171 | 8 | 6 | 12 | 7.5 |
| mexico-10-days | 1,721 | 3,488 | 12 | 6 | 71 | 8.0 |
| mexico-7-days | 1,124 | 3,452 | 10 | 6 | 70 | 8.5 |
| money-mexico | 697 | 2,057 | 8 | 6 | 39 | 7.5 |
| solo-female-travel-mexico | 1,025 | 2,216 | 8 | 5 | 23 | 7.5 |
| transport-mexico | 1,165 | 2,512 | 7 | 6 | 53 | 8.0 |

The editor scores are from the blind read before the writers' fix round; every finding was applied or answered in `review.notes`, and the fixed guides were re-checked but not re-scored. The 14 language overlays are stale until re-translated; the site serves the English text at those URLs, noindex (Yuki, 5 December 2026: no re-translation for now).

**Wave-1 and wave-2 guides brought in line with the wave-3 guides** (re-checked the same way): France's advice on Mexico City's Centro in one shared wording (first-trip, mexico-city, where-to-stay); peninsula season December to March and Mérida's rain rising from May (first-trip, merida, chichen-itza-and-valladolid); visitor fee MXN 1,158 from 1 January 2027 (entry); INAH's MXN 105 rate is for national visitors (oaxaca, teotihuacan); Valladolid-Tulum from MXN 238 (chichen-itza-and-valladolid, tulum); Ultramar child fare MXN 340 / 680 (playa-del-carmen); Volaris fares stated as the 2 December search and the budget for two MXN 36,870 (trip-cost).

## Italian (it) re-translation, 2026-12-06

Re-translated from the expanded English (wave 1-3) in six chunks by Sonnet 5.5 workers, then checked by separate workers: full fidelity read of every guide (two groups per country), checker triage, and two residual samples (seeds 7391 and 4417, 14 rows per country). Samples: 2/154 and 5/154 rows with a real error, 0 booking-critical (pass). Overlays that pass `translation_check` are `published`; the rest stay `translated` (checker false positives on Italian number format, or English-side "fewer than 3 keywords").

## Czech retranslation (2026-12-06, PR #82)

Czech (cs) was retranslated from the current wave 1-3 English, read in full against the English by fresh workers (not the translators; about 500 fixes across the 11 countries), and marked reviewed and published. `translation_check mexico cs` reports 0 errors. Residual sample (150 rows, seed 61, rows with a real error / booking-critical): 6/0 FAIL, then seed 62: 0/0 PASS (global fixes between). The other 13 languages are unchanged and still stale (English fallback, noindex). Handover: `docs/handover/cs-retranslation.md`.

## Romanian wave 2 (2026-12-06)

4 held ro overlays of the current English were read independently (numbers, qualifiers, weekdays and negations compared with the English; booking-critical paragraphs read in full), checked (0 ERROR, local number formats fixed), marked reviewed and published. Romanian overlays of this country are now all published.
## Finnish (fi) held overlays re-reviewed and published, 2026-12-06

The fi overlays held at `translated` (retranslated from the current English) were read by an independent reviewer (not the translator): checker warnings and flagged strings read in full against the English, plus a 150-row random pool sample across the 45 held guides weighted to trip-cost, where-to-stay and itineraries (seed 20261206). Result: 3 minor real errors, 0 booking-critical (pass); fixed (a typo, a trajinera-fare phrase, one search description); `translation_check` 0 errors; marked reviewed then published with `--mark`. Post-merge fresh-seed sample follows.


## Hungarian (hu) held overlays, 2026-12-06

5 Hungarian overlays of the current English (bacalar, entry-mexico, first-trip-mexico, mexico-trip-cost, money-mexico) were read by an independent reviewer (not the translator): all `translation_check` ERROR-free, warnings triaged against the English, plus a 80-row fidelity sample over the held guides (0 real errors). Marked reviewed and published (one Bacalar Sailing Colibrí price phrase reworded).
## Spanish (es) wave-2 overlays published, 2026-12-06 (branch claude/es-wave2)

Independent review (not the translator): checker round 4 clean (0 ERROR), automated number/weekday/negation/qualifier parity over every string, plus a 170-row fidelity read across the 27 held overlays (1 minor fix: Bariloche Turisur age boundary "13 or over"; 0 booking-critical). Marked reviewed then published via `--mark`: first-trip-mexico, mexico-city, mexico-trip-cost, transport-mexico.
## French wave 2 (2026-12-06, claude/fr-wave2)

4 held fr overlays read sentence by sentence against the current English by an independent reviewer (not the translator): small fixes (keywords, a gender, a currency format, one mistranslation), no invented or dropped facts or numbers, none booking-critical. `translation_check mexico fr` 0 errors; marked reviewed, then published.

## Family, SIM/eSIM and day-trip guides (2026-12-08, branch claude/project-thread-d8s1ri)

Five new guides, all `kind: planning`, published in 15 languages: `family-mexico`, `connectivity-mexico`,
`day-trips-from-mexico-city`, `day-trips-from-cancun`, `day-trips-from-oaxaca`. Stay22: first-nights box on the SIM guide;
hotel bases from where-to-stay-mexico on the family and day-trip guides.

- English: written by one worker per guide; independent fact and photo check (17 fixes, 1 photo replaced); one blind
  editor score (7, 7, 7, 7.5, 7); editing round to the findings and a second round inside the checklist; closed by
  checklist: all booking-critical findings fixed; day-trips-from-mexico-city 6/8 other findings (Avenue of the Dead
  length, Tepoztlán market food: no official source), family-mexico F11 (baby supplies) and day-trips-from-cancun F6/F7
  (unpriced lunches, car hire, 180D toll) stated as gaps.
- Translations: Claude Sonnet, one worker per language; independent full read per language by another worker plus an
  acceptance sample (mostly seed 20261208; ro 8127): all 14 PASS with 0 serious errors (about 60 fixes); cross-language
  check of the hard sentences in all 14 languages (about 31 more fixes: Holbox length, cenote signal ellipsis, hepatitis A
  sentence, "late in the week", "arrive by late morning", reservoir vs dam, France's Morelos advice in hu).
- Unreadable: telcel.com and xcaret.com (403): Telcel package details and Xcaret Xailing fares are left out.

Open in existing guides (not changed here; each needs a 15-language update):
- cancun: Ultramar Isla Mujeres child fare 320/640 -> 289/578 (ultramarferry.com, 2026-12-08).
- playa-del-carmen, mexico-10-days: Winjet 640/544 -> MXN 645 adult return, 505 child 6-11 (winjet.mx, 2026-12-08).
- transport-mexico, first-trip-mexico, chichen-itza-and-valladolid, mexico-trip-cost: Ekab Valladolid-Chichén Itzá van
  3,798 return -> 6,209.82 one way on its page.
- first-trip-mexico: Cozumel "about 45 minutes" source is the airport drive (the crossing is 45 min on the Cozumel page);
  transport-mexico: ADO Cancún airport-Playa "about 1 hour" -> about 1 h 15 or more.
- entry-mexico: the 14 November 2026 minors rule covers any adult with minors, not only one parent.
- oaxaca: Museo de las Culturas hours conflict between its sources.

## Existing guide corrections, 12 December 2026

Draft branch `codex/mexico-fares-dec12` from `64ebef86`. This supersedes the open fare and policy notes above for the same routes. Eleven existing guides in English and all 14 published overlays, including the same Valladolid fare in the itinerary and accommodation guides. No change to publication state. The following checks were made on 2026-12-12. Undated fare tables are snapshots, with no guaranteed end date.

- [Diario Oficial, publication of 13 November](https://sidof.segob.gob.mx/notas/5803838) and [General Tourism Law, art. 58 X Ter and transitional provision](https://sidof.segob.gob.mx/notas/docFuente/5803838). In force from 14 November 2026. Tourism providers must check accompanying adults’ family or legal ties to minors and must refuse service and notify investigators if these cannot be established. [Mexican embassy in Germany](https://embamex.sre.gob.mx/alemania/index.php/es/viajar-con-menores) also describes this scope. The German guidance for solo or single-parent travel is separate from this service requirement.
- [Ultramar](https://ultramarferry.com/en/routes-and-departures) lists Isla Mujeres child fares of MXN 289 one way and 578 return up to 1.20 m, with a free infant boarding pass. For Ultramar and the embassy, the official text was available through indexed results, direct opens were unavailable.
- [Winjet homepage](https://winjet.mx/) has two regular return tables for Playa del Carmen–Cozumel, MXN 730/490 and MXN 645/505 (adult/child aged 6–11), ages 0–5 free. The [fare page](https://winjet.mx/tarifas/) is also inconsistent. Confirm at checkout. Only a sample timetable for 11 December 2026 was verified. The budget allows MXN 730 plus the 2026 sanitation fee of MXN 23.46 on the outbound sailing. Confirm inclusion in the final price.
- [Ekab](https://ekab.mx/es/costo-transporte/valladolid/chichen-itza) lists MXN 6,209.82 one way and 12,419.64 return **per private minivan for 1–8**, Valladolid–Chichén Itzá. The displayed distance of 202.8 km conflicts with the [state tourism board’s 45 km](https://yucatan.travel/cultura/pueblo-magico-de-valladolid/). Confirm both pickups and price before payment. No fixed departure is assumed. [Ek Balam](https://ekab.mx/es/costo-transporte/valladolid/ek-balam) showed blanks, so its old matching price is removed. Other routes such as Mérida–Uxmal and Cancún airport–Hotel Zone are separate.
- [ADO route](https://tickets.ado.com.mx/ado-bus/cancun-airport-to-playa-del-carmen) gives about 75 minutes to Quinta Avenida and 90–110 minutes in its FAQ. The [airport guide](https://tickets.ado.com.mx/ado-bus/cancun-airport-bus-guide) gives shorter estimates including a different station. The return to the airport is separate. [Cozumel](https://mexicancaribbean.travel/destinations/isla-cozumel) and [Playa](https://mexicancaribbean.travel/destinations/playa-del-carmen) both explicitly give about 45 minutes for the passenger crossing.
- [INAH](https://lugares.inah.gob.mx/es/node/4252) and [SIC](https://sic.gob.mx/ficha.php?table=museo&table_id=105) disagree on the Museo de las Culturas de Oaxaca. The shared window is Tue–Sat 10:00–16:00. Confirm any visit outside it. SIC gives general admission MXN 210, Mexican citizens and foreign residents MXN 105 with valid original ID.
- [Volaris MEX–OAX](https://www.volaris.com/es-mx/vuelos-desde-mexico-df-a-oaxaca-mx) and [MEX–MID](https://www.volaris.com/es-mx/vuelos-desde-mexico-df-a-merida). Daily one-way minima for 17–27 December 2026 inclusive, MXN 1,839–4,552 (median 3,749) and 2,148–7,343 (median 5,827) respectively. Availability changes. The model retains December MEX TUA separately and the existing early December room examples. Recheck airfares before 27 December and accommodation for Christmas. Ten-day model for two, including the revised van, transport and 10% non-room buffer, MXN 48,600 / 71,160 / 113,520. Itinerary with extra visits and its own hotels, MXN 51,690 for ten days or 29,210 for seven.
- Independent cross-language review covered 95 English paths × 14 languages. 1,326 changed overlay strings, with four existing pier translations already correct. Fixed the ferry subject, median terminology, room/flight dates, museum eligibility and Polish pier wording. No machine translation. The numbers scan proposed 16 changes outside these paths, left untouched. No new publication workflow was run.
- `article_check.py` passed for 11 guides. `translation_check.py mexico` passed for 392 published overlays with zero errors. Changed paths had no short, duplicate or number-format fixes. The language and register heuristics flagged 11 and 30 paths respectively. Checked route names, numbers, units, grammatical subjects and direct address. `freshness.py` had no expired Mexican items. Arithmetic checks cover the two airfare series, both itinerary tables and all three ten-day cost columns.
- Built for https://latamvela.com and opened all 165 changed pages over local HTTP, checking language, canonical, indexability and updated values. All passed. No checkout or production deployment tested.
