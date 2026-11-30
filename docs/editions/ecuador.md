# Ecuador English edition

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

Each of the 19 articles has four distinct location photos. The [photo ledger](../../content/ecuador/photos.json) records all 76 original file pages, authors, commercial-use licences, provenance hashes, captions, alt text and changes. The two derivatives per image are 1200 px and 800 px WebP at quality 75. All original source pages and all converted compositions were inspected. Compared with 412 images in other country ledgers, the minimum perceptual-hash distance across editions or within Ecuador was 10; no image source repeats. Licences comprise 46 CC BY-SA 4.0, 12 CC BY-SA 2.0, nine CC BY-SA 3.0, three CC BY 2.0, three CC BY 3.0, one CC BY 4.0 and two CC0. The displayed credit includes the title where the licence requires it and requested attribution wording where applicable.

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
