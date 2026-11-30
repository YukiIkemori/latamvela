# Brazil English acceptance audit — 30 November 2026

Acceptor: Claude (did not write or precheck the edition). Starting point: Codex precheck head `6d51468`.

| Measure | Seed | Result |
|---|---|---|
| `claims.py check` | – | 0 problems (421 claims at start) |
| `claims.py verify` 60 quotes | 29996 | 50 found automatically; 10 opened by hand: 3 found, 7 blocked (visitbrasil.com and Museu do Amanhã behind Cloudflare, Iberia 403, LATAM reset, Rio SMTR PDF behind a WAF) |
| 40-claim recheck | 17225 | 34 agree, 1 miss (Jaé fare row cited a page without the card/app condition; ledger source re-pointed, text was right), 5 blocked (Cloudflare) |

Patterns found and fixed across the edition in the full-text pass:
- Safety wording looser than the UK and Canada: city beaches after dark, no street-hailed taxis, Canada's named São Paulo after-dark areas and Salvador high-crime advice, drink spiking.
- Cash declaration for arrival only (also on departure, Receita Federal); minors' travel authorisation missing.
- Concession and child rates dropped (MASP, Corcovado, Sugarloaf, Iguaçu, LIESA, Pantanal tour); MASP holiday closures; Corcovado capacity halved by the escalator works to May 2027; Paineiras refund window.
- Dated "advertised / quoted / sold out on …" sentences and year-bound wording.
- Sources whose `supports` line backed nothing removed or re-pointed.
