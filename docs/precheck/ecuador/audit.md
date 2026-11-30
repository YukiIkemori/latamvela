# Ecuador English acceptance audit — 30 November 2026

Acceptor: Claude (did not write or precheck the edition). Starting point: Codex precheck head `835cee2`.

| Measure | Seed | Result |
|---|---|---|
| `claims.py check` | – | 0 problems (539 claims at start) |
| `claims.py verify` 60 quotes | 3011 | 47 found automatically; 13 opened by hand: 8 found, 1 partial (the national SITREP records the Baltra-road flooding on 21 November, not October), 4 blocked (Cancillería TLS, Avianca 403, travel.state.gov 403, LATAM reset) |
| 40-claim recheck | 41107 | 33 agree, 4 miss, 3 blocked (aeropuertoquito.aero, Iberia, Japanese embassy) |

The four misses were source attribution, not wrong facts: the USD 20 transit card cited to the park-fee page (two guides), the 180-day South American stay attributed to the immigration service instead of the 2025 reform of Article 56 of the Organic Law on Human Mobility, and an operator page read as saying more than it does (Cotopaxi lodge transport). Over the 2-of-40 limit, so the claims work was redone across the edition in the full-text pass.

Patterns fixed across the edition:
- Canada's "avoid local or intercity public buses" is stricter than the French and German lines the guides cited; every guide that suggests a coach now names it and offers a booked daylight car (transport, Baños, Otavalo, Cuenca, the 7-day route, the stay guide).
- The Galápagos biosecurity declaration is required for every traveller over 18 and opens 72 hours before travel (it read as optional or as a deadline).
- Santa Cruz flooding: one wording from the UK advice (road closures and disruption to travel to Baltra Airport) plus the 21 November flooding of Puerto Ayora and the Baltra road.
- Decree 532: the decree names eight provinces, but the UK and Canada still list the three cantons the Constitutional Court excluded; the safety guide now says both.
- Hiking: Rucu Pichincha and the Quilotoa loop carry the UK advice to hire an accredited guide.
- Entry: South American citizens (not only the Andean Community) can enter with a national identity card; Decree 538 directs the labour ministry to set the 2027 wage (it does not set it).
- CDC/UK/French/German/Canadian advisory lines, every park fee category, the cost arithmetic and both itineraries' night counts were rechecked and are correct.
