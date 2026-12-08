# Acceptance (fact + photo check) brief — Brazil new guides, LatamVela, 2026-12-08

You are the independent acceptor for ONE guide (you did not write it). Repo /home/user/latamvela, shared checkout:
other agents work on sibling guides at the same time. Only edit your own content/brazil/en/<SLUG>.json (and photos.json via
flock: `flock /tmp/brazil-photos.lock ...`). Builds only via
`flock /tmp/latam-build.lock sh -c 'cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com'`.
No git commands.

Read: CLAUDE.md Non-negotiables; docs/english-edition-rules.md sections 1-9, 14; the guide's review.notes;
.claude/skills/latamvela-review-english/briefs/fact-check.md (follow it; write fixes to .work/review/brazil/fact-<SLUG>.json and
apply with tools/patch_strings.py list ... --allow-numbers) and briefs/photo-check.md (then fix flagged photos yourself
following briefs/photo-fix.md; keep >=4, none reused across Brazil, run tools/edition_lint.py brazil after).

Full-text check of every claim: open the cited sources (tools/readpage.py), confirm each price, time, rule, operator, departure
point; check consistency with existing Brazil guides that share the fact (rio-de-janeiro, sao-paulo, salvador, paraty,
transport-brazil, money-brazil, health-and-safety-brazil, entry-brazil, where-to-stay-brazil, foz-do-iguacu); hotelBases hotels must
be exactly where-to-stay-brazil's (name, address, band, rate). Advisories: nothing routed into an area the UK/Canada/US advise
against (Foz: see docs/editions/brazil.md). Claims resting only on news/blog/search snippets: confirm officially, or soften
(drop the exact number, keep the advice) or remove. Never invent. Never get around a 403.
Do not touch review fields, slugs, related, hotelBases addresses. Do not change status.

Final reply (<250 words): "fact <SLUG> OK, N fixes", fixes one line each, unresolved items, photos flagged/fixed, and the
remaining open items. Also save the same report to .work/review/brazil/fact-<SLUG>-report.md.
