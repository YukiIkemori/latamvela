# LatamVela status

**2026-11-30: live in English** (Yuki: English first). All eleven countries `public`, `liveLanguages: ["en"]`,
site-wide noindex removed. Front photos, share images and thumbnails made; budget data (`costSummary`) for every
trip-cost guide; theme hub copy rewritten in English (the other 14 languages still carry MenaVela's theme copy: rewrite
with the translations). Not built yet: the festival calendar and the entry-requirements table (no rows; the pages
and their links appear once rows exist). Peru translation sent to Codex on 2026-11-30 (relay 92062db8).

Updated 2026-11-29. Steps follow MenaVela's build guide ("menavela 構築説明書（AsiaVela方式）" and
`docs/handoff-to-asiavela.md` in `YukiIkemori/menavela`). [Yuki] / [dots] marks work that needs an account;
dots receives requests through the relay.

## Decided

- Countries (Yuki, 2026-11-29): Peru, Chile, Argentina, Brazil, Colombia, all `hidden` until published.
- Added countries (Yuki, 2026-11-30): Mexico, Costa Rica, Ecuador, Bolivia, Guatemala, Panama, `hidden`. Lineups in
  `docs/<country>-plan.md` (116 guides), English assigned to Codex with `docs/batch-2026-11-30-english-brief.md`.
  Route-map land now reaches Mexico (`tools/route_geo.py` box widened). Front-page names and card lines added in
  15 languages (needs the same independent language check as the first five).
- Languages: the same 15 as AsiaVela and MenaVela (en de fr it es sv nl da no fi pl pt cs hu ro).
- Domain: latamvela.com (registered by Yuki, 2026-11-29). Repository: YukiIkemori/latamvela.
- Region pages: `/<lang>/latin-america/` (renamed from `/south-america/` by Yuki's choice, 2026-11-30, before
  anything was public; no redirects needed). Brand: LatamVela.
- English editions of all five countries: Codex (Yuki, 2026-11-29), from the research in
  `YukiIkemori/others` `research/south-america/`. Editorial order there: Peru, Chile, Argentina, Brazil, Colombia.

## A. Preparation

- [x] Copy the generator, tools, skills, rules, runbooks and workflows from MenaVela; rename to LatamVela
      (2026-11-29). MenaVela's articles, photos, OG images, city maps, plans, research and edition logs were not copied.
- [x] Countries, ISO codes, map bounds (`tools/validate.py` GEO), route-map land (`site/geo/land.json`, Natural
      Earth 1:10m, mainland South America; Rapa Nui is outside the box) and currencies (PEN, CLP, ARS, BRL, COP).
- [x] Data files emptied (calendar rows, entry table rows, Americas cells, official sources, ministry pages,
      Stay22/Klook/12Go items, 12Go places, event markup, alerts, image licences, photo captions).
- [x] Front page copy (`site/content.json`: headline, title, intro, country names and card lines) rewritten for
      South America in 15 languages. Written by the same agent in every language: needs an independent language check.
- [x] Site-wide `X-Robots-Tag: noindex` back in `site/firebase.json` until launch.
- [ ] Region copy still MenaVela's in 15 languages: the theme hubs (`site/themes.json`, paths already
      `latin-america-*`), the festival calendar and entry table page copy (`site/calendar.json`,
      `site/entry-table.json`), and any Ramadan/Eid wording in them. Rewrite before the first country goes public.
- [x] Logo mark and icons: L mark (header, favicon, touch icon, 512 logo), 2026-11-30.
- [ ] Sister-site footer line names AsiaVela only (`ui.json` `sisterSite`): decide whether to add MenaVela.
- [ ] [Yuki] Ruleset on `main`: PR required, 0 approvals, required check `check`, no force push or deletion.

## B. Accounts and hosting (through dots)

Yuki 2026-11-30: build and connect the site now, without articles. The deploy removes the pages, photos and
search rows of every `hidden` country after validation (`latamvela-hosting.yml`), so only the front pages,
404 and the language gate go live, all noindex. Accepted English guides stay in the repository until their
country is published. Requested from dots on 2026-11-30 (relay event 045df4ec).

- [x] Firebase project and Hosting site `latamvela-a0bbc` on Blaze (dots, 2026-11-30).
- [x] (dots, 2026-11-30) Workload Identity for the two deploy workflows on `main` and the repository variables
      `FIREBASE_PROJECT_ID`, `FIREBASE_SITE_ID`, `GCP_WIF_PROVIDER`, `GCP_SERVICE_ACCOUNT`.
- [x] latamvela.com and www connected; www 301s to the bare domain with its own certificate (dots, 2026-11-30;
      www certificate issued 08:02 UTC, checked 09:04 UTC).
- [x] GA4 G-5EGSG5Q66D, Clarity zlizaoji39 in `site/partners.json`; latamvela.com and www
      added in Stay22 (dots, 2026-11-30).
- [x] Stay22 only (Yuki, 2026-12-01): Viator, GetYourGuide, Klook (site AID 145705, no longer used) and 12Go were
      removed from every guide, box, tool and policy page; `site/klook.json` and `site/twelvego.json` deleted.
- [ ] Terms, privacy, contact and editorial policy: copied from MenaVela (same operator); confirm before launch.
- [ ] Search Console (domain + 15 language prefixes), Bing, IndexNow at launch.

## C. Country editions

| Country | Stage | Log |
|---|---|---|
| Peru | English: assigned to Codex | `docs/editions/peru.md` |
| Chile | English: assigned to Codex | `docs/editions/chile.md` |
| Argentina | English: assigned to Codex | `docs/editions/argentina.md` |
| Brazil | English: assigned to Codex | `docs/editions/brazil.md` |
| Colombia | English: assigned to Codex | `docs/editions/colombia.md` |
| Mexico | English: assigned to Codex (2026-11-30) | `docs/editions/mexico.md` |
| Costa Rica | English: assigned to Codex (2026-11-30) | `docs/editions/costa-rica.md` |
| Ecuador | English: assigned to Codex (2026-11-30) | `docs/editions/ecuador.md` |
| Bolivia | English: assigned to Codex (2026-11-30) | `docs/editions/bolivia.md` |
| Guatemala | English: assigned to Codex (2026-11-30) | `docs/editions/guatemala.md` |
| Panama | English: assigned to Codex (2026-11-30) | `docs/editions/panama.md` |

Per country, besides the guides: `country.json`, `registry.json`, official-sources and entry-table rows,
ministry pages in `site/readers.json`, country photo and licence, `make_og.py`, calendar rows.

## 2026-12-01 All 15 languages live

All 11 countries' translations (14 languages) were reviewed in separate threads (PRs #33, #37, #40, #46, #49,
#52-#56, #59, #61). Every overlay is now `published` and `liveLanguages` lists all 15 languages: 3,766 pages,
3,646 indexable. Theme copy for the 14 languages was rewritten for Latin America (#60). The festival calendar
and entry table are still not built (no rows; their copy is still MenaVela's and must be rewritten with the rows).

## 2026-12-02 English expansion (Yuki: 全面加筆修正), wave 1 published

All 219 English guides are being rewritten to MenaVela depth (`docs/expansion-2026-12.md`). Wave 1 (entry, first
trip, trip cost, where to stay; 44 guides, all 11 countries) went from a median of about 800 to about 2,400 words,
each written, claims-checked, editor-scored, fixed and re-checked by separate agents (edition logs). Yuki chose to
publish the expanded English first: the 14 overlays of these guides are stale, so the site serves the English text
at those URLs, noindex (616 URLs), until they are re-translated; the theme hubs whose every guide is stale stay
built, noindex. Next: wave 2 (78 destinations), wave 3 (the rest), then re-translation by country.
Follow-ups for other guides: `docs/expansion-2026-12-followups.md`.

## 2026-12-02 English expansion, wave 2 (destinations)

All 78 destination guides went from a median of about 650 to about 2,300 words, each written, claims-checked,
editor-scored, fixed and re-checked by separate agents (edition logs). The wave-1 guides were then brought in line with
them (new stay bases: Bacalar, Castro, Laureles, San Andrés, Otavalo, Quilotoa Loop, Salta, Ushuaia, Chichicastenango,
Lanquín, Tortuguero, Drake Bay; Mexico City base moved to Roma Norte/Condesa; Bolivia's route is now eleven days) and
re-checked. As with wave 1, the 14 overlays of these guides are stale, so their URLs serve English, noindex (1,708 URLs
in all after wave 2). Next: wave 3 (itineraries, transport, money, health and safety, best time, festivals, food, solo
female travel), with the items in `docs/expansion-2026-12-followups.md`.

## 2026-12-05 English expansion, wave 3 (planning and practical guides)

The last 97 guides, in all 11 countries (the itineraries, transport, money, health and safety, best time, festivals,
food and solo female travel), went from a median of about 700 to about 2,200 words (itineraries about 3,500), each
written, claims-checked, editor-scored, fixed and re-checked by separate agents (edition logs; working files in
`docs/wave3-state/` on branch `claude/latam-wave3-wip`). The wave-1 and wave-2 guides were then brought in line with them and re-checked. Every claims
ledger reports 0 problems, `article_check` and `edition_lint` 0 errors; `factCheckedOn` 2026-12-05. 2027 dates for
Candelaria, Oruro, Gran Poder and Parintins are in `site/calendar.json`. All 219 English guides are now expanded. The 97 wave-3 guides keep their reviewed
translations live and indexed (Yuki, 5 December): their earlier English is kept in `content/_frozen/<country>/` (with
its route map), and `generate.py` builds each translated page from that copy until a new overlay of the current English
is published, which then takes over by itself. The wave-1 and wave-2 guides still serve English, noindex (1,708 URLs).
Next: re-translation of all 219 guides, one thread per language (Yuki, 5 December); the dated items to re-read
are under "Freshness" in `docs/expansion-2026-12-followups.md`.

## 2026-12-06 Swedish (sv) re-translation of all 219 guides
All 219 sv overlays are translated from the current English (Claude Sonnet 5.5), checked by independent workers that
read every string against the English (49 groups), then a 154-row residual sample (3 real errors, 0 booking-critical)
and marked reviewed and published. `translation_check` 0 errors for all 11 countries. Deliberate checker workarounds
(English-style number spellings such as "1, 392 km" or "Avenida 8 300 m" in a few source notes) are listed in the PR.
Frozen copies in `content/_frozen/` are still used by the other 13 languages and stay.

## 2026-12-07 Entry rules for the reader's own passport
`site/entry-table.json` rows now carry `yours`: one line per language (11 countries x 14 languages) under each entry
guide's answer, saying what the reader's own passports get (visa, length of stay), with sources and `checkedOn`. Facts come
only from each row's official list; Brazil cites decree 12.864/2026 (EU and Swiss) and Brazil's MFA list (Norway);
Guatemala's German and French lines cite their foreign ministries, the others point to Guatemala's list. Checked line by
line by a separate agent. `readers.json` ministry `pages` now list the country-list URL for unverified countries.

## 2026-12-07 Frozen copies removed, gap fixes against AsiaVela
All 14 languages now carry overlays of the current English for all 219 guides, so no translated page uses
`content/_frozen/` any more: the 97 frozen guides and their route maps were deleted (Yuki, 7 December). The
`frozen_english` code path stays for a future rewrite. Gap fixes found by comparing with AsiaVela are listed in the PR.
