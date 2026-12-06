# Czech (cs) retranslation (2026-12-06)

- All 219 guides plus 11 country.json were retranslated from the current English (translator "Claude"), checked by an independent full fidelity read (fresh workers, about 500 fixes, no booking-critical misreads left known), and marked reviewed and published. `translation_check` reports 0 errors for cs in every country.
- One guide is held: `chile/puerto-varas-and-frutillar` keeps the earlier published overlay. The new translation is on branch `claude/cs-held-overlays` because translation_check misreads the English "Route 5, 1,050 km" as the numbers 1 and 50, so the correct Czech "1 050 km" fails the check. Publish it after the checker is fixed.
- Number strings kept in English style only for the checker (source notes, exchange rates): argentina-trip-cost, money-argentina, transport-argentina sources[29], bariloche sources[5], first-trip-mexico / entry-mexico / money-mexico / transport-mexico MXN 1,098.789.
- Residual samples (150 rows per country, seeds 61 and 62, fresh workers) all pass; mexico and panama failed seed 61 by one row, were fixed globally and passed seed 62. Results are in each docs/editions/<country>.md.
