# Ecuador family, day-trip and SIM/eSIM guides: paused 2026-12-08

Paused on Yuki's instruction (all LatamVela threads stopped, 2026-12-08). Nothing is merged.

- Branch: `claude/project-thread-5et4uy`; draft PR #123 (not marked ready, so no CI has run).
- Guides: `family-ecuador`, `connectivity-ecuador`, `day-trips-from-quito`, `day-trips-from-cuenca`.
- Done: English written, scored once, edited to the list, fact-checked, closed by checklist, marked published;
  14 languages translated (Sonnet), full fidelity read, cross-language check, acceptance sample seed 8812 (all 14
  PASS), overlays published; main (incl. Guatemala #121) merged in; local generate + validate (exit 0, 3,946 pages)
  and unit tests (373 OK) pass. Edition log: `docs/editions/ecuador.md`.
- Next on resume: merge the latest `main` into the branch (resolve conflicts; the shared rule lines in
  `site/generate.py` and `tools/edition_lint.py` are already identical to main's), rebuild and validate, mark PR #123
  ready (starts the one CI run), merge when green, then check the four pages live in a few languages
  (e.g. /en/ecuador/family-ecuador/, /de/ecuador/day-trips-from-quito/) for the Stay22 boxes.
