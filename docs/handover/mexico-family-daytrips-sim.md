# Mexico: family, SIM/eSIM and day-trip guides — paused 2026-12-08 (Yuki asked all threads to stop)

Branch: `claude/project-thread-d8s1ri` (no PR yet). Five new guides, all `kind: planning`:
`family-mexico`, `connectivity-mexico`, `day-trips-from-mexico-city`, `day-trips-from-cancun`, `day-trips-from-oaxaca`.

## Done
- Shared code (identical lines in all 11 country threads, coordinator rule): `FIRST_NIGHTS_RE` + `connectivity`,
  `answer_booking_allowed` + `family-`/`day-trips-`, edition_lint 5a allows hotelBases on `family-`/`day-trips-`.
- English: written, independent fact + photo check, one blind editor score (7–7.5), editing rounds (2), closed by
  checklist (4 pass; mexico-city day trips 75% of "other" items — the two open ones have no official source, logged).
  English `review.status` and registry are `published` (dates 2026-12-08). Hotels are the where-to-stay-mexico ones (Stay22).
- 14 languages: translated (Sonnet, one worker per language), independent full read + acceptance sample per language:
  all 14 PASS (0 serious errors). Cross-language check of the hard sentences done (about 31 fixes). Overlays still `translated`.

## Next steps to resume
1. Merge latest `main` into the branch, resolve conflicts (other countries touch the same shared lines identically).
2. Mark the five overlays reviewed then published in all 14 languages (`translation_check.py --mark` per the
   latamvela-publish skill), build + validate (`cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`).
3. Update `docs/editions/mexico.md` (results below), open the PR as draft, then ready -> CI -> merge -> check the live pages.

## Open items for the edition log (not fixed in existing guides; would need retranslation)
- cancun.json: Ultramar Isla Mujeres child fare 320/640 -> now 289/578 (ultramarferry.com, 2026-12-08).
- playa-del-carmen, mexico-10-days: Winjet 640/544 -> site now shows MXN 645 adult return, 505 child 6–11.
- transport-mexico, first-trip-mexico, chichen-itza-and-valladolid, mexico-trip-cost: Ekab Valladolid–Chichén van 3,798 return -> page now 6,209.82 one way.
- first-trip-mexico: Cozumel "45 minutes" source is really the airport drive; transport-mexico ADO airport–Playa "about 1 hour" -> ADO says 1 h 15+.
- entry-mexico: minors rule (14 Nov 2026) applies to any adult with minors, not only one parent.
- oaxaca.json Museo de las Culturas hours conflict; first-trip/entry could mention the 2026 SIM line-linking rule.
- Unreadable: telcel.com, xcaret.com (403) — Telcel packages and Xcaret Xailing fares left out.
- Small translation polish noted, not booking-critical: pl "terminalu promowego", es/pt family title drops "family".
Scratch (not committed): `.work/review/mexico/`, `.work/check/<lang>/report.md`.
