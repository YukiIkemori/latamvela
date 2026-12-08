# Writer brief: one new Argentina guide for LatamVela (English, drafted)

You own ONE guide end to end. Your slug and your git worktree are given in the task message.
Work only inside your worktree (a checkout of YukiIkemori/latamvela on a local branch). Do not push, do not
open PRs, do not touch any other worktree or /home/user/latamvela itself. Commit your work on your branch at the end
(and at sensible points along the way). Commit message: plain English, no model names.

## Read first
1. `CLAUDE.md`, `.claude/skills/latamvela-write-english/SKILL.md` (follow it, except: skip step 1 set-up, step 4
   old URLs, and the blind self-score loop at the end of step 3: an independent reviewer scores once afterwards).
2. `docs/english-edition-rules.md` sections 1-12, 14, 15 and the finish gate.
3. Models (read the JSON, copy the shape and the depth):
   - AsiaVela in /home/user/mononippon/asiavela/content/: `thailand/en/family-thailand.json`, `japan/en/family-japan.json`,
     `thailand/en/day-trips-from-bangkok.json`, `japan/en/day-trips-from-tokyo.json`, `thailand/en/connectivity-thailand.json`.
   - AfricaVela's newest SIM guide (published today, the closest model for SIM): /home/user/africa/content/south-africa/en/connectivity-south-africa.json
     and its edition log notes in /home/user/africa/docs/editions/south-africa.md.
   - LatamVela's own Argentina guides in your worktree `content/argentina/en/*.json` (voice, links, and the facts
     already published: do not contradict them; if you find one of them wrong, say so in your final report, do not edit it).
4. `docs/editions/argentina.md` (open items and known facts for Argentina).

## The guide
- File: `content/argentina/en/<slug>.json`, `kind: "planning"`, `region: ""`. The registry row already exists.
- Fields like the models: slug, region, name, kind, title, description (<=160 chars), intro, answer (two key
  prices in bold), duration, base, season, searchIntent, keywords, sections (each with title, paragraphs, optional
  bullets, `asOf` where facts change), faqs, airport, cta, related, province, coordinates, publishedAt/modifiedAt
  = 2026-12-08, review {status: "drafted", notes: [...]}, sources (label, url, supports, checkedOn), photos.
- Links inside text use the site form `[anchor](argentina/<slug>)`. Link the related Argentina guides where a reader
  needs them (entry, transport, money, health-and-safety, the city guides, where-to-stay-argentina).
- Stay22 (the only partner; no Viator/GYG/Klook/12Go, no `offers`, no `searchQuery`):
  - family-* and day-trips-from-*: give `hotelBases` with the SAME real hotels as `where-to-stay-argentina.json`
    (copy the district entries you need exactly: name, address, note, and the `hotels` list with names, addresses,
    bands) - for day trips, the district(s) of the base city; for the family guide, the districts of the cities the
    guide recommends (e.g. Palermo in Buenos Aires plus one or two more). Set `staySection` to the section after which
    the box fits (the one about where to sleep / choosing a base). You may name these hotels in the text only for facts
    their own pages state (e.g. family rooms, cots), with that page as a source.
    Day trips also take `stayProfile: "route"` and a `stayText` like day-trips-from-bangkok's.
  - connectivity-argentina: NO hotelBases (the generator adds a "rooms for your first nights" box automatically).
- No invented prices, timetables, hours or rules. Prices and plans: read them today on the operator's / venue's /
  official page (`python3 tools/readpage.py URL "regex"`), record them with `checkedOn: "2026-12-08"`. Blocked page:
  do not claim it; use another official page or drop the claim; note it in review.notes. Never get around a 403.
  Argentine prices move fast (inflation): give ARS with the date, and a USD hint only if the source gives one.
- Photos: >=4 real, location-correct, commercially licensed Wikimedia Commons photos, none already used anywhere on
  the site (`LATAMVELA_SCRATCH=.work/photos python3 tools/photos.py search argentina <slug> "q1" "q2"`, look at the
  contact sheets, `approve`, then open the -800.webp files). After approving, run `python3 tools/edition_lint.py argentina`
  and replace any photo that duplicates another guide's. Commons needs a descriptive User-Agent (the tool sets it).
- Before writing, write a must-cover list for the topic (what a reader expects) and cover it.

## Topic notes per slug
- family-argentina: entry for minors (Argentine rules on children travelling with one parent/without parents apply to
  Argentine-resident minors - check Migraciones and say exactly who it applies to), passports/forms per child, airport
  (EZE/AEP) to the city with children and luggage, car seats in taxis/remises/hire cars (official rule), rooms
  and occupancy, late dinner hours and how families eat, health (heat, altitude in the north-west, sun in Patagonia,
  mosquitoes/dengue in Iguazú), what works with kids: Buenos Aires (parks, Tecnópolis/museums if verifiable), Iguazú
  (trails, train in the park, child ticket prices from the park's official tariff), Bariloche/Patagonia, Mendoza;
  long distances (fly vs overnight bus with kids), a family week and a second week, costs for a family of four.
- connectivity-argentina: Claro, Movistar, Personal (tourist / prepaid plans and prices from their own pages today),
  buying a SIM at EZE/AEP or in town, ID/passport registration rules (ENACOM), eSIM support by each operator, roaming
  vs local SIM vs travel eSIM (no eSIM brand links, no affiliate), top-ups (recarga), coverage on the road and in
  Patagonia/Iguazú/the Andes, Wi-Fi, WhatsApp as the default channel, apps that need data (SUBE, Cabify/Uber, maps),
  cost for two.
- day-trips-from-buenos-aires: Tigre and the Paraná Delta (Tren de la Costa / Mitre line, boats), Colonia del
  Sacramento in Uruguay (Buquebus / Colonia Express / Cacciola ferries: crossing time, passport, migration at the
  port, prices read today), San Antonio de Areco (gaucho town, bus), La Plata, estancia days, Luján; what needs a
  night; costs for two.
- day-trips-from-mendoza: Luján de Cuyo and Maipú wineries, the Uco Valley, the Alta Montaña road to Potrerillos,
  Uspallata, Puente del Inca and the Aconcagua Provincial Park (entry permits/fees from the official page, season,
  altitude), Cacheuta hot springs; driving vs tours vs buses; what needs a night; costs for two.
- day-trips-from-salta: Quebrada de Humahuaca / Purmamarca (Jujuy), Cafayate via the Quebrada de las Conchas,
  Cachi via the Cuesta del Obispo and Los Cardones, Salinas Grandes; distances and altitude; car hire vs tour vs bus;
  the Tren a las Nubes (check its current status officially); what really needs a night; costs for two.

## Finish (all must pass in your worktree)
```
python3 tools/article_check.py argentina <slug>
python3 tools/edition_lint.py argentina        # 0 errors for your slug; warnings fixed or explained in review.notes
python3 tools/edition_lint.py argentina --urls # explain 403/000 in review.notes
```
To see the page built, temporarily set review.status to "published", run
`cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`,
look at `site/dist/en/argentina/<slug>/index.html`, then set the status back to "drafted". Do not commit
site/dist. Commit only your article JSON, the photos.json entries and the photo assets for your slug.

## Report (your final message, plain English, short)
Commit hash; the must-cover list and where each item is covered; the key prices with their sources; review.notes
(blocked pages, gaps); any contradiction you found with an existing Argentina guide.
