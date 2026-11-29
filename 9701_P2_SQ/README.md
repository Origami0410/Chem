# CAIE 9701 Paper 2 structured questions by unit (2020–2026)

Built with the `compile-topic-pastpapers-marked` skill (copy in `tools/skill`), extended for unit sections.

- `deliverables/9701_P2_SQ_by_Unit_2020-2026_Questions.pdf` — question booklet (540 pages)
- `deliverables/9701_P2_SQ_by_Unit_2020-2026_Mark_Schemes.pdf` — matching official MS extracts (426 pages)
- `deliverables/INDEX.html` — Chinese index; its `Original_Papers/` links work in the full ZIP pack (rebuild locally, not committed)
- `config/classify/*.txt` — hand classification of every minimal part (syllabus code, `+N` = Unit 1–8 part needing Unit N knowledge)
- `notes/classification_rules.md` — the rules used

Rebuild:

```bash
python tools/skill/scripts/fetch_sources.py --sources config/sources.json --root source-files
python tools/parse_qp.py work/parsed_qp source-files/Original_Papers/*/QP/*.pdf
python tools/parse_ms.py work/parsed_ms source-files/Original_Papers/*/MS/*.pdf
python tools/make_selection.py
python tools/build_by_unit.py --project config/project.json --units config/units.json --selection config/selection.json \
  --manifest source-files/download_manifest.json --source-root source-files --output output
python tools/diff_check.py output/CAIE_9701_P2_SQ_by_Unit_2020-2026
```
