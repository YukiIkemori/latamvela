Score: 8/10

Must-cover list (written before scoring): Maipú wineries (wine bus, bike, public bus, private tour); Luján de Cuyo / Chacras de Coria;
Uco Valley as a day or a night (where to sleep there); Route 7 high-mountain day: Potrerillos (reservoir, rafting), Uspallata
(Bóvedas), Los Penitentes, Puente del Inca, Aconcagua / Laguna de Horcones ticket, Las Cuevas and Cristo Redentor; winter road
closures and chains; altitude; Cacheuta hot springs; Villavicencio; San Rafael / Cañón del Atuel (to say it needs a night);
how to go for each (tour, coach, hire car, transfers) with times; cost of each day for two; drink-driving; family rules
(age limits, free children); base and nights; the cycling-safety advisory once.
Covered well: all of the above except San Rafael, a usable bike/public-bus option for Maipú, a base for the Uco night and the
minors/children rules at Horcones. Sights are described (Bóvedas, Puente del Inca, Séptima, Zuccardi), prices are dense,
dated and sourced, the four day budgets add up (389,000 / 510,000 / 229,800 / 156,000 checked), voice is mostly direct.
Consistent with mendoza.json, argentina-7-days and argentina-10-days on the wine-bus fares, Wolcen tour, Horcones and
Puente del Inca fees.

Findings:
1. [booking-critical] Answer box gives base, what to book first and two prices but no nights: "both from a hotel in central
   Mendoza". Fix: add "three nights in central Mendoza for the wine and mountain days, four to add Cacheuta or the Uco Valley"
   (the figure section 9 already gives).
2. [booking-critical] Factual/geography error: "A few kilometres on, **Puente del Inca**" follows the Uspallata paragraph, but
   Uspallata is about 105 km from Mendoza (Bóvedas 108 km, 5 km from the village) and Puente del Inca about 180 km: roughly
   75 km apart, past Los Penitentes. (The Mendoza Turismo wording "a pocos kilómetros" was carried over; mendoza.json has the
   same sentence.) Fix: "About 75 km beyond Uspallata, past the ski area of Los Penitentes, Puente del Inca ..." and fix mendoza.json the same way.
3. [booking-critical] Shared tour plus Horcones ticket: the guide says "The Horcones walk is not included, so buy its ticket
   online before the day", but the ticket is for a time slot and the guide never says when the tour reaches Horcones or
   whether its stop is long enough for the "about two hours there and back" trail. Wolcen's page lists the walk as an optional
   "Caminata opcional a la Laguna de los Horcones". Fix: say the walk is an optional stop on the tour and which slot fits the
   tour's arrival time (or that the tour's stop allows the walk), so readers do not buy a slot they cannot use.
4. [booking-critical] The Uco Valley night is recommended three times ("give the Uco Valley a night", "sleep in the valley",
   stayText "the one trip worth a night of its own") but the guide names no area, no lodging and the only hotelBase is central
   Mendoza. Fix: name where to sleep (Tupungato / Tunuyán / Vista Flores, e.g. winery lodges on Route 89 or 94) with a
   dated rate, and add a second `hotelBases` entry for the Uco Valley; or drop the "night" advice.
5. [booking-critical] Uco by hire car is offered in the table ("a private tour or a hire car") and the night is justified by
   "not ... 100 km of driving" after a tasting lunch, but Argentina's drink-driving limit is never stated. Fix: one sentence
   with the legal limit (national zero-alcohol law 27.714 and whether Mendoza applies it) where the hire-car option appears;
   keep "Do not drive to wineries" once.
6. [other] "Private winery days and the bike question" answers the bike question with only the France advisory. No bike
   rental, no price, no public bus to Maipú or Chacras de Coria (Mendotran lines, SUBE card), so the cheapest classic Maipú day
   is missing. Fix: one paragraph on how to reach Maipú's wine road by city bus and what a bike hire costs at a named
   rental, then the advisory once.
7. [other] Aconcagua permits office: "permits issued in person in Mendoza, at the tourist office at the Caballitos de Marly
   roundabout" — the official park page names Caballitos de Marly for processing but says the permit is collected at
   "Edificio EMETUR – Av. Peltier 793, al lado de la Enoteca" (Mon–Fri 08:00–17:30, weekends 09:00–12:30). Fix: give both
   steps or the current collection office with hours.
8. [other] Family rules at Horcones are missing although the guide sells Cacheuta as a family day: the park page says under-13s
   enter free (if named on the booking) and under-16s go only as far as the Quebrada del Durazno bridge with parents.
   Fix: add one sentence after the ARS 15,000 fee.
9. [other] Budget counts missing prices as zero: Aconcagua "**ARS 229,800**, plus lunch" and "Lunch at Las Cuevas ... not priced
   here"; self-drive "about USD 43 a day, fuel extra" in dollars beside peso totals. Fix: an "about" lunch estimate from a Las
   Cuevas or Uspallata menu, a fuel estimate for 370 km (YPF pump price x typical consumption), the car in pesos or both, and
   a total line for the self-drive day.
10. [other] Winter consistency: this guide says the Laguna de Horcones trail "is open all year, weather permitting";
   argentina-10-days says it "closes for snow and avalanche risk until conditions improve". Fix: one shared wording in all guides.
11. [other] Table column "Time on the road" holds non-times: "Half a day or a full day" (Maipú) and "A day, 10:00 to 18:00 at
   the pools" (Cacheuta). Fix: give the drive time or distance-based estimate (about 30–40 minutes; about 1 hour to Cacheuta)
   and move the day length to its own column.
12. [other] Cacheuta transfer: "the park's own return transfer from Mendoza adds ARS 33,000" with no pickup point or departure
   time. Fix: add where and when it leaves (from the springs' booking page), or the public bus alternative.
13. [other] Must-cover gap: San Rafael and the Cañón del Atuel (about 230 km south), the third classic Mendoza excursion, is not
   mentioned. Fix: one sentence that it is a long day by tour or better a night, so readers know why it is left out.
14. [other] One operator carries every non-public option (Wolcen for the high-mountain tour, three winery tours, the Zuccardi
   day and the airport car). Fix: name at least one other shared high-mountain operator with its price, so the tour choice
   is not a single business.
15. [other] Research phrasing in reader copy: "from Mendoza, where the national weather service's observatory stands at 827 m".
   Fix: "Mendoza lies at about 830 m" (and the same in the shared wording of mendoza.json, the itineraries and the
   health guide).
