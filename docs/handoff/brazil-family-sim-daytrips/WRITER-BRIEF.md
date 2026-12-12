# Writer brief: Brazil family / SIM / day-trip guides (LatamVela, 2026-12-08)

Repo: /home/user/latamvela (branch claude/project-thread-fu5vl9; already checked out). Site: https://latamvela.com.
FOUR OTHER WRITERS work in the same checkout at the same time on sibling guides. Therefore:
- Write ONLY your own file content/brazil/en/<SLUG>.json (and its photo assets). Do NOT edit registry.json (entry already exists,
  status drafted), generate.py, tools, docs, other guides. If you think another file must change, say so in your final report.
- Photo approvals write content/brazil/photos.json: always run them as
  `flock /tmp/brazil-photos.lock env LATAMVELA_SCRATCH=.work/photos-<SLUG> python3 tools/photos.py approve ...`
  (and search with LATAMVELA_SCRATCH=.work/photos-<SLUG>).
- The build wipes site/dist: run it only as
  `flock /tmp/latam-build.lock sh -c 'cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com'`
  Validation errors in OTHER new guides that are still being written are not yours; ignore them.
- No git commands (no commit, no checkout, no stash). The lead commits.

## Read first
1. CLAUDE.md, then .claude/skills/latamvela-write-english/SKILL.md (follow it; skip plan/registry/old-URL steps; the blind
   8.5 editor score step is replaced: an independent acceptor scores later, so instead reread against rules section 14/15 once).
2. docs/english-edition-rules.md (sections 1-12, 14, 15, finish gate).
3. Models (AsiaVela, same kind of guide; read with `git -C /home/user/mononippon show origin/main:asiavela/content/<path>`):
   asiavela/content/thailand/en/family-thailand.json, day-trips-from-bangkok.json, connectivity-thailand.json; also
   /home/user/africa content/kenya/en/connectivity-kenya.json (AfricaVela SIM guide published today, PR 66). Copy their shape
   (fields, section types, tables, FAQs, sources, answer box with two key prices), not their facts.
4. Existing Brazil guides for consistency: content/brazil/en/*.json (rio-de-janeiro, sao-paulo, salvador, paraty, florianopolis,
   foz-do-iguacu, transport-brazil, money-brazil, health-and-safety-brazil, where-to-stay-brazil, brazil-trip-cost,
   first-trip-brazil). Use the same wording and figures for facts they share (or flag a conflict in review.notes if the
   official page now says something else). docs/editions/brazil.md has the advisory history.

## Rules that matter most here
- Facts from official / operator pages read today with tools/readpage.py; sources[] with `supports` and checkedOn 2026-12-08.
  No invented prices, timetables, hours. A gap = one plain sentence. No "checked on" in sentences (section asOf instead).
- Advisory: Foz do Iguaçu sits inside Canada's 20 km Paraguay-border band (see docs/editions/brazil.md); follow the
  foz-do-iguacu guide's treatment (Argentine side base, Puerto Iguazú, no Brazilian base). Follow the UK/Canada/US line the
  health-and-safety-brazil guide uses for Rio favelas, Salvador etc.; never send readers into an advised-against area.
- Stay22 is required (Yuki): only Stay22, no Viator/GetYourGuide/Klook/offers/searchQuery.
  * family-* and day-trips-*: kind "planning", region "", with `hotelBases` = the base city districts the guide recommends,
    each district with the SAME three named hotels (budget/mid/upper, same names, addresses, notes, rates) as
    content/brazil/en/where-to-stay-brazil.json; set `staySection` to the section the box should follow and a fitting
    `stayProfile`/`stayText` like day-trips-from-bangkok. The lint now allows hotelBases on family-/day-trips- slugs and the
    generator shows the answer-box booking button for them.
  * connectivity-*: NO hotelBases (the generator adds the "rooms for your first nights" box automatically).
- Photos: >=4 real, location-correct, commercially licensed Wikimedia Commons photos, none reused from photos.json of any
  Brazil guide (check with tools/edition_lint.py brazil after approving). First = bright natural hero. Open each converted webp.
- Write for translation (section 11): plain sentences, no idioms.
- review.status "drafted", publishedAt/modifiedAt 2026-12-08, no factCheckedOn. review.notes: pages you could not open,
  snippet-only claims, gaps.
- related: 4-8 existing Brazil slugs (plus sibling new slugs if useful: family-brazil, connectivity-brazil,
  day-trips-from-rio-de-janeiro, day-trips-from-sao-paulo, day-trips-from-salvador). Inline links as [text](brazil/<slug>).

## Finish gate (yours only)
python3 tools/article_check.py brazil <SLUG>; python3 tools/edition_lint.py brazil (0 errors for your slug; explain
warnings in review.notes); python3 tools/edition_lint.py brazil --urls (your slug); the flocked build+validate (0 errors for
your slug).

## Final report (your last message, under 300 words)
Slug, word count, sections, photos approved (ids), sources count, hotels used, open items/gaps, finish-gate result.
