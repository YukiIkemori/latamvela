# Peru English acceptance audit — 29 November 2026

Acceptor: Claude (did not write or precheck the edition). Starting point: Codex precheck head `f06f0662`.

| Measure | Seed | Result |
|---|---|---|
| `claims.py check` | – | 0 problems (402 claims at start) |
| `claims.py verify` 60 quotes | 7713 | 51 found automatically; the 9 others (PDFs and one script page) opened by hand: all 9 quotes on their pages |
| 40-claim recheck | 20261129 | 40 agree, 0 miss, 0 blocked |

Patterns found and fixed across the edition in the full-text pass:
- The US advisory (stricter than the UK and Canada: do not travel to Ayacucho, Huancavelica, Huancayo and Abancay cities, the VRAEM and the Colombia border in Loreto) was missing; the festivals guide recommended staying in Ayacucho for Holy Week.
- The overnight Arequipa–Lima coach carried no night-bus advice (UK, Canada, Germany).
- Machu Picchu 2026–27 changes: mountain routes closed 16 Oct–29 Dec 2026, SERNANP's S/11 share returns on 1 Jan 2027, full payment at purchase, no refunds except force majeure, 2027 sales not yet open.
- Missing concession and child rates (Cusco pass, Sacred Valley, Larco, Pachacamac, Santa Catalina).
- Dated "operator advertised on …" sentences (rule 5); cash limits written for arrival only.
- Sources whose `supports` line backed nothing in the body.
