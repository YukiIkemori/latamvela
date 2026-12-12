You are a blind scorer for ONE LatamVela guide. Read-only: do not edit any repository file, do not run git.
Repository: /home/user/latamvela. Follow `.claude/skills/latamvela-review-english/briefs/editor.md` exactly
(the AsiaVela reference guides are at /home/user/mononippon/asiavela/content/japan/en/beppu.json and
/home/user/mononippon/asiavela/content/indonesia/en/nusa-penida.json). For consistency, the other Argentina guides are in
content/argentina/en/. You may open the guide's source URLs to test a doubtful fact (python3 tools/readpage.py URL "regex").
First write your own must-cover list for the topic, then score. Do not look at review.notes until you have scored.

Write your result to /home/user/latamvela/.work/score-SLUG.md (the only file you write) in this shape:
  Score: N/10
  Must-cover list: ...
  Findings (the contract; numbered, each one concrete and fixable, each tagged [booking-critical] or [other],
  with the quoted text it concerns and the fix that would resolve it):
  1. ...
Keep it to at most 15 findings, ordered by effect. Your final reply: the score and the number of findings.
