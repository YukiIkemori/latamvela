# Argentina English acceptance audit — 30 November 2026

Acceptor: Claude (did not write or precheck the edition). Starting point: Codex precheck head `cc53dbd`.

| Measure | Seed | Result |
|---|---|---|
| `claims.py check` | – | 0 problems (357 claims at start) |
| `claims.py verify` 60 quotes | 20197 | 54 found automatically; 6 opened by hand: 3 found, 1 miss (Salta–Tilcara 246 km; the map row gives 176 km), 2 blocked (aerolineas.com.ar renders by script) |
| 40-claim recheck | 27177 | 39 agree, 0 miss, 1 blocked (WuBook rates render by script) |

Patterns found and fixed across the edition in the full-text pass:
- Safety wording looser than Canada and the UK: phone and bag snatching (incl. motorcycle thieves), not walking alone after dark, radio or app taxis, Retiro before night coaches, crossing the tri-border before nightfall.
- Cash declaration written for arrival only (ARCA RG 5659/2025 covers departure too); minors' documents missing; onward ticket and funds "may" be asked.
- Park tickets: no-refund and name-bound rules, online-only Flexipass, child and resident rates, Iguazú date and slot rules.
- "N days" titles beside N nights (Buenos Aires, Mendoza); a distance read from the wrong map row; dated "the airline showed on …" sentences.
- 22 sources whose `supports` line backed nothing in the body removed.
