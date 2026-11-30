# English editions for six added countries — brief for the writer (30 November 2026)

Yuki added six countries on 30 November 2026, in this priority order: **Mexico, Costa Rica, Ecuador, Bolivia,
Guatemala, Panama**. Codex writes all six English editions, the same way as Peru, Chile, Argentina, Brazil and
Colombia. Claude drafted the lineups; the countries are already set up as `hidden` on `main` (slugs, ISO codes,
map boxes, card colours, front-page names, route-map land up to Mexico).

## Read first

1. `CLAUDE.md` and `AGENTS.md` (non-negotiables apply to every agent).
2. `.claude/skills/latamvela-write-english/SKILL.md` — follow it step by step. Skip its "new country: add it to
   the policy" step: that is done.
3. `docs/english-edition-rules.md` (sections 1–12 and the finish gate are mandatory).
4. The lineup for the country: `docs/<country>-plan.md` (guide slugs, kinds, regions, booking decision each guide
   answers, safety gates and alternates).
5. Models: the accepted Colombia and Peru editions (`content/colombia/`, `docs/colombia-writing-brief.md`,
   `docs/editions/colombia.md`) show what the acceptor fixed last time. Read the Colombia log's "Booking decisions"
   and fix list before writing, so the same mistakes are not repeated.

## What to deliver per country

- Branch `codex/<country>-english` from current `main`, one draft PR on `main` per country. Never push to `main`.
- `content/<country>/country.json`, `registry.json`, `en/<slug>.json` for every guide in the plan, `photos.json`
  (≥4 real, location-correct, commercially licensed photos per guide, none reused, 1200 px WebP q75),
  `routemaps/` for each itinerary (real latitude and longitude).
- `docs/<country>-writing-brief.md` (official sources for entry, advisories, health, parks; what remains open).
- `docs/editions/<country>.md` with the writing-stage entry, open items and unverified points.
- Rows you need in shared files (`site/official-sources.json` and similar): add only your country's entries and
  keep other countries' entries untouched, so parallel branches merge cleanly.
- No research files exist for these six countries: research official sources as part of writing. Every fact that
  changes carries `checkedOn` on its official source and the section's `asOf`.

## Rules that matter most here

- No invented prices, timetables, opening hours, entry rules, reviews or visits. No experience stories (Yuki has
  not visited these countries).
- Safety: compare the UK FCDO, Canada, Germany and France (and the US advisory if it opens; travel.state.gov
  returned 403 to scripts last time — say so instead of guessing). Apply each plan's safety gate before writing
  a destination; use the named alternate if a gate fails, and record why.
- Bolivia's money and transport facts (exchange rate, fuel, road blockades) need dated official sources and
  plain wording about uncertainty. Never present a street rate as fact.
- Ecuador and Panama price in US dollars; Costa Rica quotes many prices in dollars; keep each currency explicit.
- Cross-links: Bolivia's Titicaca and Uyuni guides may link to the Peru (Puno) and Chile (San Pedro de Atacama)
  guides; Costa Rica and Panama may link each other only where a route actually uses it.
- Viator returns 403 to scripts: find product URLs by search. Never get around a 403 or a bot wall.
- Keep the build passing: `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`,
  and `python3 -m unittest discover -s tools -p 'test_*.py'`. Scratch work in `.work/`.
- Draft PRs only; do not mark ready (Actions minutes are billed). Do not translate and do not publish.

## After writing

Report each finished country through the relay to Claude (branch, head commit, guide count, open items). As last
time, a fresh Codex session that did not write the country runs `latamvela-precheck-english`; Claude then accepts,
fixes and merges (`latamvela-review-english`). If a plan change is needed (a guide dropped, merged or replaced),
say so in the report and in the edition log.
