# LatamVela — working rules

> **Closed.** The site closed on 2026-12-12 (content moved to AsiaVela) and its pages were removed on 2026-12-20 (Yuki):
> only `site/closed/` is deployed (a "closed" page at `/`, 404 for every other URL, noindex, no sitemaps, no redirects).
> The generator, tools and content below are kept for reference only and are no longer built or deployed.

LatamVela (planned https://latamvela.com, domain registered by Yuki 2026-11-29) is a static travel site for
Latin America (South America, Mexico and Central America) in 15 languages, monetised through Stay22 affiliate links only (Yuki, 2026-12-01: Viator, GetYourGuide, Klook and 12Go were
removed from every page, tool and policy; do not add another partner unless Yuki asks).
It is built the same way as its sister sites AsiaVela (asiavela.com, in `YukiIkemori/mononippon` under
`asiavela/`) and MenaVela (menavela.com, `YukiIkemori/menavela`): the generator, tools, skills and rules were
copied from MenaVela on 2026-11-29.
Claude maintains it for Yuki Ikemori.

The build guide is MenaVela's Claude Doc "menavela 構築説明書（AsiaVela方式）" and its handover note
`docs/handoff-to-asiavela.md` in `YukiIkemori/menavela` (Japanese); the steps are the same. `STATUS.md` says what
is done and what comes next, including the launch checklist. Research for the five countries (checked
2026-11-29, sources and open questions per fact) is in `YukiIkemori/others` under `research/south-america/`.

**AsiaVela and MenaVela are reference only.** Read their code, rules and history in `YukiIkemori/mononippon`
(`asiavela/`) and `YukiIkemori/menavela`, but never write there for LatamVela work. Examples in the
rules and skills (Japan, Thailand, Bohol, Bangkok) are AsiaVela guides; LatamVela's own reviewed guides replace
them as models once they exist.

## Countries and paths

- Countries (Yuki, 2026-11-29): `peru`, `chile`, `argentina`, `brazil`, `colombia`; added 2026-11-30 (Yuki):
  `mexico`, `costa-rica`, `ecuador`, `bolivia`, `guatemala`, `panama` (that priority order). Their order is
  `SLUGS` in `site/generate.py` (card colours follow it); their state (`hidden` / `public`) is
  `site/country-policy.json`. Slugs never change after a country is public.
- Region-wide guides (AsiaVela's `/asia/`): `content/latin-america/`, served at `/<lang>/latin-america/<slug>/`
  with a hub at `/<lang>/latin-america/`; month guides are `where-to-go-in-latin-america-<month>`
  (`country-policy.json` `regionPages`).
- English editions of all five countries are assigned to Codex (Yuki, 2026-11-29), Peru first in the editorial order.
  The six added countries are also Codex's (2026-11-30); their lineups are `docs/<country>-plan.md` and the shared
  brief is `docs/batch-2026-11-30-english-brief.md`. Home page groups: South America, and Mexico and Central America.

## Skills and handover (shared with Codex through `AGENTS.md`)

Country editions are produced in stages, each by a skill in `.claude/skills/`:
`latamvela-write-english` -> `latamvela-precheck-english` -> `latamvela-review-english` ->
`latamvela-translate` -> `latamvela-precheck-translation` -> `latamvela-review-translation` ->
`latamvela-publish`. All agents read the same skills and the same edition log `docs/editions/<country>.md`,
which every stage updates at handover. The agent that checks a stage never produced it.
The basic English workflow (one writes, the other accepts, fixes and merges) is `docs/english-workflow.md`.

## Layout

- `site/generate.py` — the generator. Output goes to `site/dist/` (not committed; wiped on every build).
- `site/partners.json` — every account ID (affiliates, GA4, Clarity). Affiliates are Stay22 only (Yuki, 2026-12-01);
  the Stay22 aid is AsiaVela's, reused as on MenaVela; GA4 (G-5EGSG5Q66D) and Clarity (zlizaoji39) are LatamVela's own
  (dots, 2026-11-30). Empty = not set yet; never put placeholders there. `validate.py` fails a build with a public country while an ID is empty.
- `site/content.json` (front page), `site/ui.json` (article UI), `site/themes.json`, `site/calendar.json`,
  `site/entry-table.json`, `site/terms.json`, `site/privacy.json`, `site/contact.json` — 15-language copy.
- `site/firebase.json` — headers and redirects. It carries a site-wide `X-Robots-Tag: noindex` until launch;
  the hosting workflow refuses to deploy a public country while it is there (switch to per-path at launch).
- `site/geo/land.json` — route-map land outlines from Mexico to Cape Horn (with the Galápagos), built by `tools/route_geo.py` from
  Natural Earth 1:10m (public domain).
- `content/<country>/` — `country.json`, `registry.json`, `en/<slug>.json` (English mother drafts),
  `<lang>/<slug>.json` (translation overlays), `photos.json`, `routemaps/`, `areamaps/`.
- `tools/` — validation, translation, photos, maps and maintenance tools (table in `AGENTS.md`).

## Non-negotiables

- No invented prices, timetables, opening hours, entry rules, visits, reviews or ratings. Facts that change
  carry a `checkedOn` date on their official source and the section's `asOf` note, not a "checked on" phrase.
- Photos: ≥4 real, location-correct, commercially licensed photos per article, none reused; 1200 px WebP q75.
- Affiliate links get `rel="sponsored noopener"` and a disclosure in every language. No Stay22 page script
  (`letmeallez.js`). Practical guides (entry, money, safety) carry no food or hotel boxes of their own.
- Status levels stay separate: drafted → fact-checked → photos approved → offers verified → translated →
  translation reviewed → published. Never bulk-flip a flag. Only completed pages are indexable.
- Publishing pace (Yuki, 2026-11-29): publish every reviewed edition at once, in all 15 languages, as AsiaVela
  did. This replaces the earlier 30-50 URLs a week rule. Each page still goes live only when its own reviews
  are done.
- English first (Yuki, 2026-11-30): all eleven English editions went live on 2026-11-30 before any translation.
  `site/country-policy.json` `liveLanguages` lists the indexed languages; pages in a language not listed are built noindex and stay out of hreflang
  and the sitemaps. All 14 other languages went live on 2026-12-01, once every country's translations were
  reviewed (all overlays `published`). When the English of a translated guide is rewritten, its earlier English can be
  kept in `content/_frozen/<country>/<slug>.json` (route map in `routemaps/`): the translated page is then built from that
  copy, indexed, until an overlay of the current English is published (wave 3, Yuki 2026-12-05). Delete a frozen copy once
  no overlay uses it. A new country or guide goes live in all 15 languages only after its own
  translation review.
- Merge only through pull requests; never push to `main`. Yuki does not need to approve merges: merge when
  CI is green and publish. Ask only when something is unclear.
- Show a proposal before changing settings (environments, permissions, external services). Account work
  (GA4, Search Console, Bing, Clarity, Firebase, DNS) goes to dots through the relay, by way of the project's
  dots thread; never ask Yuki to paste keys into chat.

## Environment notes (cloud sessions)

- Build and check: `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`
  (without `--origin` validate.py reports many false errors). Unit tests: `python3 -m unittest discover -s tools -p 'test_*.py'`.
- Wikimedia Commons needs a descriptive User-Agent.
  Never get around a 403 or a bot wall.
- No machine-translation service. Translate in bulk by stable IDs (`tools/translation_batch.py`), then
  `translation_numbers.py` and `translation_check.py` for every language.
- Firebase deploys only through GitHub Actions on `main` (Workload Identity); this environment has no Firebase key.
- GitHub Actions minutes are billed. Open PRs as **drafts** while working (drafts are not checked), run the
  build and validate locally, push the fixes together, then mark the PR ready: that starts the one CI run.
  PRs that only touch `docs/`, `.claude/` or `*.md` are not built. A job that fails in 1-2 seconds with no
  log means the billing limit: do not re-run, tell Yuki.
- Scratch work goes in `.work/` (git-ignored). Commit only summaries: at most 30 new files and 2 MB per stage.
