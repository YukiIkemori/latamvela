# pt: 47 overlays held back (checker false positives)

The new Portuguese translations of these 47 guides are complete and fidelity-reviewed, but `translation_check.py` rejects them
for reasons that are not translation errors (English with fewer than 3 keywords, "Route 40, 1,392 km", "Tuesday 2 March",
MXN lists, and so on). The checker and the English were not changed, so `--mark` refuses them.
Their new text is on branch `claude/pt-held-overlays` (status `translated`); this PR keeps the `main` version
(already published) so no live page disappears. List: `.work/held.txt` content, i.e. every pt overlay on that branch whose status is `translated`.
Next step (Yuki's call): fix the checker or add keywords to the English, then merge those overlays from the held branch.
