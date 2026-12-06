# Czech (cs) retranslation: handover (2026-12-06)

Branch: `claude/project-thread-27cv1a` (fast-forwarded from `claude/project-thread-winf83`). No PR yet.

Done
- All 219 guides plus country.json have a cs overlay from the current English (status `translated`, translator stamp "Claude"). Peru, Panama and the last Mexico guides were translated on 2026-12-06 by 18 parallel workers.
- `translation_check.py <country> cs` reports 0 ERRORs for all 11 countries.
- Independent fidelity review: only group 0 is done (Argentina: argentina-10-days, best-time, entry, health-and-safety, salta-and-jujuy, where-to-stay, country.json; 8 fixes, uncommitted at the time of writing, see git log).

Open
- Fidelity review of the other groups: list in `.work/cs-groups.json` (44 groups, ~5 guides each; `.work` is git-ignored and lost with the container; regenerate by splitting `content/<country>/en` into ~5-guide groups). Brief: `.claude/skills/latamvela-precheck-translation/briefs/fidelity.md`. Max 20 subagents at once.
- Known leftover: `puerto-iguazu` still has "zbytné cesty" (should be "zbytečné cesty").
- chile/puerto-varas-and-frutillar: "Route 5, 1,050 km" is written in English grouping because the checker reads the English "5, 1,050" as numbers 1 and 50. In Czech it reads as 1,05 km; reword when the checker allows it.
- Then: cross-language/residual sample (skill precheck-translation steps 4-5), review-translation, mark overlays reviewed then published, build + validate (`cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`), open a draft PR, mark ready, ask Yuki before merge. Do not delete `content/_frozen`.
