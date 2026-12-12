# Brazil: family, SIM and day-trip guides — paused 2026-12-08 (Yuki asked all threads to stop)

Branch: `claude/project-thread-fu5vl9` (no PR yet). Not merged.

## Done
- Shared code (11-country common form): FIRST_NIGHTS_RE += connectivity; edition_lint 5a allows hotelBases on family-/day-trips-;
  answer_booking_allowed includes family-/day-trips-. Other country threads carry the identical lines (merge will be trivial).
- Registry entries (status drafted) for 5 guides: family-brazil, connectivity-brazil, day-trips-from-rio-de-janeiro,
  day-trips-from-sao-paulo, day-trips-from-salvador.
- English drafts written (writer agents, brief WRITER-BRIEF.md), 4-6 Commons photos each.
- Independent fact + photo check done for all 5 (ACCEPT-BRIEF.md); fixes applied in the guide files (reports: fact-*-report.md).
- One blind score each (SCORE-BRIEF.md; score-*.md): family 8, connectivity 7.5, Rio 8, São Paulo 7.5, Salvador 7.
  Scored partly in parallel with the fact check, so some findings may already be fixed.

## Next steps
1. Editing pass to each score list (the contract), max 2 rounds; then close by checklist (fixed/open per finding, no re-score).
   Note: scorer's "named hotels in a planning guide" finding is overridden by Yuki's Stay22 rule (keep hotelBases).
2. Mark reviewed: review.factCheckedOn/photosApprovedOn/offersCheckedOn, status published (English) — Brazil is public, so
   only merge once the 14 languages are also published.
3. 14-language translation (Sonnet, one worker per language), fidelity review, cross-language check, 150-row sample per
   language (10-translation-check-prompt.md, known patterns), publish overlays.
4. Build + validate, merge main, PR (draft → ready), CI, merge, check live pages.

## Open items found
- Vivo and TIM sites 403: no Vivo/TIM prices in connectivity-brazil.
- pantanal.json: Pantanal Discovery 2027 shared dorm now R$3,500 (was R$3,400) — not edited.
- transport-brazil: Salvador's new intercity bus station (AGERBA Resolution 09/2026, from 20 Jan 2026) not mentioned.
- Several gaps stated in each guide's review.notes (Expresso Turístico fares, bus 424, Embu hours, castle ticket, etc.).
- docs/freshness/2026-12-08.* is a generated report (tools/freshness.py, run by the build); drop it from the branch before the PR.
