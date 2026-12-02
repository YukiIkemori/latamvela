# English expansion, December 2026 (Yuki, 2 December 2026)

Yuki asked for a full rewrite and expansion of every English guide ("ラタムベラは、刷新する。全面加筆修正").
The editions written on 29-30 November 2026 are correct but thin: the median guide body (intro, answer,
sections, FAQs) is about 730 words with 4-5 sections, against about 2,100 words and 7 sections on MenaVela.
The goal is MenaVela depth: a reader should be able to plan and book from the guide alone.

This brief is for the writer of each guide (one agent owns a guide end to end) and for the checker (another
agent). Everything in `CLAUDE.md` and `docs/english-edition-rules.md` still applies; this file only adds the
targets and the procedure for an expansion of a guide that is already live.

## 1. Targets

Count the body: `intro` + `answer` + every section paragraph + FAQs.

| Kind | Body words | Sections | FAQs | Model guides (MenaVela, read one before writing) |
|---|---|---|---|---|
| entry, first trip, transport, money, health and safety | 1,900-2,600 | 7-9 | 5-6 | `entry-jordan`, `first-trip-jordan`, `transport-jordan` |
| trip cost | 1,800-2,400 | 7 (totals, the trip, three levels, one day each, flights) | 5-6 | `jordan-trip-cost` |
| where to stay | 1,900-2,600, 4-6 areas or towns, 3 named hotels each | 6-8 | 5-6 | `where-to-stay-jordan` |
| destination | 1,800-2,400 | 6-8 | 5-6 | `petra`, `amman`, `wadi-rum` |
| best time, festivals, food, solo female travel | 1,700-2,300 | 6-8 | 5-6 | `best-time-jordan`, `festivals-and-events-jordan`, `jordan-food`, `solo-female-travel-jordan` |
| itinerary | 3,000-3,800 | 9-12 (book the nights, day blocks, food along the way, all-in cost, at a glance) | 5-6 | `jordan-10-days`, `jordan-7-days` |

The models are in `YukiIkemori/menavela` (`/home/user/menavela/content/jordan/en/`). Copy their shape and depth,
never their facts. Length is the result of covering the topic, not a goal: no padding, no repetition, no
generic travel advice that would fit any country.

## 2. What "expand" means

1. **Write the must-cover list first** (rules section 14, Taiwan lessons): the places, experiences, rules and
   transport a reader expects from this topic in this country. Compare it with the current guide and with the
   MenaVela model's sections. Everything missing is the work.
2. **Keep what is right.** The current facts were fact-checked on 29-30 November 2026. Keep correct sentences
   (improve the voice where they read like a manual) and keep their sources. Do not drop a booking-critical fact.
3. **Add depth with sources.** Every new fact (price, fee, time, rule, distance, opening hours, operator,
   frequency) comes from an official or operator page you opened yourself with
   `python3 tools/readpage.py URL "regex"`, recorded in `sources` with a `supports` line that lists only what
   that page states and `checkedOn` = the day you read it. Never from memory. A blocked page (403, Cloudflare,
   TLS) is not read: use another official page or leave the fact out, and note it in `review.notes`.
4. **Describe, then advise** (rules section 15): what the reader sees and why it is worth the time, then the
   access facts. Destination guides need real description of each main sight; practical guides need the
   concrete procedure (which counter, which form, which app, which bus terminal).
5. **Voice:** a travel-magazine editor writing for a friend; full sentences; each caution once, where it
   changes a booking; the source is not the subject; no "checked on" in sentences (use the section `asOf`);
   no relative time words; no research narration. Banned in reader copy: verified, confirmed, unstated,
   practical, realistic, sensible, invented, "confirm inclusions", "date-specific quote required".
6. **Hotels** (where-to-stay guides, trip-cost guides and itineraries only): real hotels, street address,
   band, a one-sentence reason and a dated rate from the hotel's own page or a booking-site page for that
   hotel, or "about" with its basis. Where-to-stay guides: 3 per area (budget, mid, upper). Practical guides
   name no hotel and carry no hotel or food box (rules section 9).
7. **Budgets** follow "All-in budgets" in the rules: local, dated prices; three levels in the trip-cost guide;
   totals table first.
8. **Links:** inline links `[anchor](country/slug)` to the country's other guides where the reader needs them
   (at most 2 per paragraph, each guide once per section). Every target must exist.

## 3. What not to change

- `slug`, `kind`, `region`, `publishedAt`, `photos` and the photo files. `title` and `description` only if they
  are wrong or no longer describe the expanded guide (they are live in Search Console; keep the main keyword).
- `review.status` stays `published` (a guide that is not `published` drops off the live site).
- Itineraries keep their route, bases and nights unless one is wrong. If the route changes, update
  `routemaps/<slug>.json` and `hotelBases` with it.
- Do not edit another guide's file, `site/`, `tools/` or another country. Do not run `site/generate.py` (other
  writers share the build folder); `tools/article_check.py` and `tools/edition_lint.py` need no build.

## 4. Dates and review fields

- Writer: set `modifiedAt` to the day of the edit. Do not touch `factCheckedOn` or `publishedAt`.
  Add one `review.notes` item: `"2026-12 expansion (writer, DATE): from N to M words; added: ...; pages not
  opened: ...; claims resting on search snippets: ...; gaps: ..."`.
- Checker: after the claims check, set `review.factCheckedOn` to the check day (it must not be older than any
  source's `checkedOn`; `validate.py` fails otherwise) and add one `review.notes` item with the counts.

## 5. Writer's finish gate (per guide)

```bash
python3 tools/article_check.py COUNTRY SLUG     # OK
python3 tools/edition_lint.py COUNTRY           # no error for this guide; warnings fixed or explained in review.notes
```

Then reread the guide against the four questions at the end of the rules and against section 14/15.

## 6. Checker (another agent)

The checker did not write the guide. Per country, after the writers:

1. `python3 tools/claims.py extract COUNTRY SLUG ...` (orchestrator only; unchanged sentences keep their verdicts).
2. Verify every claim without a verdict against its source with `readpage.py`, writing verdicts to a worker file
   and `claims.py merge`; fix or soften the sentence where the page does not support it.
3. Blind editor score with `.claude/skills/latamvela-review-english/briefs/editor.md` (the guide and the rubric
   only). Fix until 8.5 or two rounds.
4. Set `factCheckedOn`, run the finish gate, record the result in `docs/editions/<country>.md`.

## 7. Order and publishing

Waves, each across all eleven countries: (1) entry, first trip, trip cost, where to stay; (2) destinations;
(3) itineraries, transport, money, health and safety, best time, festivals, food, solo female travel.
Merged per wave through one PR (draft while working, one CI run). The 14-language overlays of an expanded guide
are stale until retranslated; the site then serves the English text at those URLs, noindex
(`site/generate.py` `load_country`). Retranslation follows the English, by country, at a lower effort.
