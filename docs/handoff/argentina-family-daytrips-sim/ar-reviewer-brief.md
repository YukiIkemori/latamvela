# Reviewer brief: one drafted Argentina guide (LatamVela)

You are the independent reviewer of ONE guide that another agent wrote. Slug and worktree are in the task message.
Work only in your worktree; commit there (plain message, no model names); do not push; do not touch other worktrees.
Edit only `content/argentina/en/<slug>.json`, and photos.json / photo assets only for this guide's own photos.
Do NOT edit any other Argentina guide (their translations would go stale): list errors you find in them in your report.

Read: `CLAUDE.md`, `.claude/skills/latamvela-review-english/SKILL.md` (steps 1, 2, 2b, 3, 4) and its briefs
`fact-check.md`, `photo-check.md`, `photo-fix.md`; `docs/english-edition-rules.md`; the guide's review.notes.

Steps
1. Mechanical: `python3 tools/edition_lint.py argentina`, `--urls`, `python3 tools/article_check.py argentina <slug>`.
2. Fact check the whole guide with `fact-check.md` (highest care on fares, times, entry/permit rules, ferry/border
   steps). Open the official pages yourself (`python3 tools/readpage.py URL "regex"`). Fix clear errors; a fact you
   cannot confirm is softened or removed, never invented. Never get around a 403.
3. Photos with `photo-check.md`: open every image of this guide; replace wrong/weak ones (photo-fix.md). Keep >=4.
   If `tools/photos.py approve` reformats photos.json, restore the original format and keep only this guide's entries
   changed. Then `edition_lint` must show no duplicate photo.
4. The contract: `/home/user/latamvela/.work/score-<slug>.md` is the one blind score's findings list. Fix every
   finding you can with facts from official pages (at most two editing rounds). Exceptions agreed by the project:
   - family-* and day-trips-* guides keep hotelBases with the same named hotels as where-to-stay-argentina (that is
     the site's Stay22 rule); you may trim the box to the base the guide recommends, but keep named hotels.
   - Do not add booking/affiliate links other than the generated Stay22 boxes; a CTA must not promise a product the
     site does not sell (point it at a guide instead).
   - Findings that need edits to OTHER guides: do not edit them; list them in your report.
   For each finding write a line FIXED / OPEN (reason) into `/home/user/latamvela/.work/contract-<slug>.md`.
5. Mark reviewed (SKILL step 4): set review.factCheckedOn, photosApprovedOn, offersCheckedOn = "2026-12-08",
   add one review.notes line on what was checked and what could not be, modifiedAt "2026-12-08",
   review.status "published". Do NOT change content/argentina/registry.json (the lead does that).
6. Gate: article_check and edition_lint 0 errors for the guide; build and validate
   (`cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`;
   the registry row still says drafted - that is fine, report any validate error that is about your guide).
   Look at the built page `site/dist/en/argentina/<slug>/index.html` (Stay22 box present, links rel="sponsored noopener").
   Commit.

Report (short): commit hash, count of factual errors fixed (with the 3 most important), photo changes,
the contract tally (fixed / open, with every open booking-critical item), and errors in other guides.
