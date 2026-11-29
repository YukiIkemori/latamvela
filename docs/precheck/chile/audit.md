# Chile English acceptance audit — 29 November 2026

Acceptor: Claude (did not write or precheck the edition). Starting point: Codex precheck head `db437e2a`.

| Measure | Seed | Result |
|---|---|---|
| `claims.py check` | – | 0 problems (414 claims at start) |
| `claims.py verify` 60 quotes | 9191 | 51 found automatically; 9 opened by hand: 6 found, 1 wording miss (entry answer said "ordinary passports", the consular table does not), 2 blocked (valledelaluna.com bot challenge, iberia.com 403) |
| 40-claim recheck | 4242 | 38 agree, 2 miss (Transfer Pampa "shared" → the operator says "regular"; Santiago museum "university students" → "foreign tourist students") — within the 2-of-40 limit |

Patterns found and fixed across the edition in the full-text pass:
- Safety wording looser than Canada's advice in city, stay and solo guides (after-dark areas, daytime armed robbery, demonstrations, book taxis rather than hail).
- Conditional rules written as unconditional (proof of funds "if requested").
- Missing booking conditions: no-refund rules (Pases Parques, Rapa Nui park), concession rates (Valle de la Luna, La Sebastiana), minors' travel documents, SAG penalties.
- Closures simplified to Mondays when public holidays also close; one-off "example" ferry times where the crossing runs 24 hours.
- Dated "operator advertised on …" sentences (rule 5); titles saying N days beside N nights (Chiloé, Santiago).
- Sources whose `supports` line backed nothing in the body (4 removed, others re-pointed).
