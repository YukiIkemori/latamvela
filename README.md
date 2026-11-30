# LatamVela

Source-checked travel guides to Latin America (Peru, Chile, Argentina, Brazil, Colombia, Mexico, Costa Rica, Ecuador, Bolivia, Guatemala, Panama)
in 15 languages. Planned at https://latamvela.com.

Built the same way as AsiaVela (YukiIkemori/mononippon, `asiavela/`) and MenaVela (YukiIkemori/menavela): one Python generator (`site/generate.py`),
JSON articles (`content/`), Firebase Hosting, deployed only by GitHub Actions from `main`.

- Working rules: `CLAUDE.md` and `AGENTS.md`. Progress and launch checklist: `STATUS.md`.
- Build and check:
  `cd site && python3 generate.py --origin https://latamvela.com && python3 ../tools/validate.py --origin https://latamvela.com`
- Unit tests: `python3 -m unittest discover -s tools -p 'test_*.py'`
