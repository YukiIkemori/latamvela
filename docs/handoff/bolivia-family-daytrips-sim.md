# Bolivia: family, SIM/eSIM and day-trip guides — paused work memo (2026-12-08)

Paused on Yuki's instruction (2026-12-08 17:08 UTC: stop all LatamVela threads and save). Do not merge yet.

- Branch: `claude/project-thread-hf8gmy` (from main 5230b58). No PR opened yet.
- Guides (kind `planning`, registry status `drafted`, review.status `drafted`):
  `family-bolivia`, `connectivity-bolivia`, `day-trips-from-la-paz`, `day-trips-from-sucre`.
- Shared code (11-country rule from the coordinator, identical wording in every country thread):
  `FIRST_NIGHTS_RE` gains `connectivity`; edition_lint 5a allows hotelBases on `family-` / `day-trips-`;
  `answer_booking_allowed` allows `family-` / `day-trips-`.
- Stay22: family and day-trip guides carry `hotelBases` with the same named hotels as where-to-stay-bolivia;
  the SIM guide gets the generated "first nights" box.

## Done
1. English written (one writer agent per guide), finish gate passed (only the missing factCheckedOn).
2. Independent fact check (7 fixes, all in la-paz/sucre day trips) and photo check (Chacaltaya photo replaced
   by day-trips-from-la-paz-6). Lint 0 errors, build + validate OK.
3. One blind editorial score per guide (the contract lists below; do NOT re-score).

## Next steps
1. Editing pass to the contract lists below (max 2 rounds), then close by checklist (fixed/open, nothing new);
   pass = every [critical] fixed and ≥80% of the rest.
2. Set review.factCheckedOn / photosApprovedOn / offersCheckedOn; keep English unpublished until the 14 languages
   are reviewed (a new guide goes live in all 15 languages together).
3. 14-language translation (one Sonnet worker per language), full fidelity check, acceptance sample ~150
   sentences per language (0-1 serious errors), cross-language check, known patterns (one-way/return,
   "within 24 h" vs "24 h before", sv middagstid, pl lodża, "night of the Nth").
4. Merge main, PR, CI, merge, check the live site. Update docs/editions/bolivia.md.

## Open questions from the fact check
- Flights Santa Cruz–Sucre and Uyuni–La Paz rest on KAYAK only (boa.bo 403, ecojet.bo unreachable).
- Haqqi Tours figures (Chacaltaya USD 67 + BOB 55, Laguna Esmeralda, cholitas, Titicaca day) are seller pages.
- Valle de la Luna BOB 15 and hours: Bolivia Hop only (lapaz.bo unreachable). Tigo: Cloudflare 403, no prices.
- Germany's advice reports an indefinite transport strike from 30 Nov 2026 (day-trips-from-sucre): recheck.
- Parque Cretácico pages conflict on the shuttle times (hours page used).
- Old guides (not edited): transport-bolivia gives cable-car ride times its source does not state;
  bolivia-10-days should link Tiwanaku to day-trips-from-la-paz.

## Contract lists (blind scores, 2026-12-08)
### family-bolivia — 7/10
1 [crit] child-fare table is Todo Turismo (night coach the guide advises against); give 6 de Octubre rule or "not published"; replace that price in the answer box.
2 [crit] flights: "a short flight with BoA or EcoJet", add a fare range and the child/infant rule.
3 [crit] add a dated model budget for a family of four following the 8-9 nights.
4 [crit] yellow fever: one rule for arrivals; source difference once; say whether the Santa Cruz night suits a baby under 9 months; align FAQ 6.
5 [crit] blockades: one sentence + link transport-bolivia; fallback flight or spare day.
6 [crit] say the Sucre–Uyuni road passes Potosí (4,090 m) by day.
7 short low-altitude alternative for under-7s.
8 cut government attributions (29 mentions); France under-7 advice only in answer + section 1.
9 drop Jardines de Uyuni as the authority; editorial voice.
10 everyday logistics: carrier not pram, nappies/formula, toilets on the salt day, evacuation insurance.
11 4x4: "USD 300 for a family of four (USD 75 each), plus USD 80 guide".
12 cut the "ask" infant line; add Ritz Deluxe USD 85; trim restaurant/shop prices to dishes + food-bolivia link.
### connectivity-bolivia — 7/10
1 [crit] give at least one Entel Multicentro address/hours in La Paz (and Sucre, Santa Cruz), else point to Viva Sopocachi in the answer.
2 [crit] ordered purchase steps: chip + passport/IMEI, load credit, *10# pack, test before leaving.
3 [crit] foreign cards in the Viva app not confirmed: say so, carry cash; intro "packs you buy from the phone".
4 [crit] add Entel Ilimitado PRO BOB 50 (12 days) and BOB 80 (20 days) rows + one comparison line.
5 Viva BOB 27 and BOB 20 rows in the table; use Viva's own pack names (Prepago Yeii).
6 cut the filler Wi-Fi section / merge.
7 remove research narrative ("publishes no general price", "publishes no map").
8 airport no-shop line 3x -> answer + FAQ only.
9 trim the QR-phishing paragraph to one sentence.
10 add what to do if the line fails (support codes, Recupera tu número).
11 footnote: "Thu to 18:00" applies only to the La Paz stores.
### day-trips-from-la-paz — 7.5/10
1 [crit] Tiwanaku minibus return time contradiction (before 16:00 vs 16:00-17:00).
2 [crit] El Alto: arrival day vs second day contradiction.
3 [crit] Death Road table: about 12 hours (07:00 to about 19:00).
4 [crit] Gravity teen price wording; say what Barracuda's USD 90 includes.
5 [crit] usable return from Coroico (terminal, fare) or keep the tour's return seat.
6 [crit] Valle de la Luna Sunday/Monday (partly done in the fact check: "ask your hotel").
7 [crit] Laguna Esmeralda table time ~6 h or operator duration.
8 [crit] name the Tiwanaku minibus stop street.
9 [crit] Chacaltaya BOB 55 fee scope.
10 Death Road advisory pile-up -> one checklist sentence + health link; insurance once.
11 table Tiwanaku time cell: travel only.
12 answer box: what to book first.
13 one worked model budget for the recommended days.
14 Sopocachi hotel rates from KAYAK averages -> own-site dated rates.
15 one food line for Tiwanaku and Coroico.
16 (old guide) bolivia-10-days Tiwanaku link.
### day-trips-from-sucre — 7.5/10
1 [crit] mint: pay by QR only, camera BOB 20; adjust Potosí total.
2 [crit] Cal Orck'o Oasis tour: take the 09:00 departure; 11:00 Dinobus for the 12:00 walk.
3 [crit] Potosí: arrival at Nueva Terminal, taxi to the mint; where seats are sold.
4 [crit] weekend Potosí: 06:00 coach only.
5 [crit] Maragua: second operator or Oasis booking details; drive time and Chataquila altitude; rename table column.
6 remove research narrative (4 lines).
7 rains 4x and mine caution 2x -> once each.
8 [crit] strike sentence: scope + source, or link transport guide; recheck.
9 [crit] Siete Cascadas: "go with a local guide rather than alone".
10 food: Tarabuco lunch, chorizo chuquisaqueño at Mercado Central (sourced).
11 mine-tour sentence wording.
