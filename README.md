# Nashville Parcels - Who Owns Nashville (Machine Readable brief, 2026-11-28)

Analysis of the Davidson County assessor ownership roll (Parcels view, 287,928 parcels, pulled 2026-11-28): owner mailing geography, owner concentration, land use, and council districts.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before analysis) and challenge list
- charts/ - four data charts (matplotlib)
- hero.png - generated illustration with composited headline
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - audit_output.txt, pull_log.json, verify_independent_output.json (the full parcels_raw.csv pull, 287,928 rows, is regenerable with code/pull_data.py and is not stored in this repo due to its size)

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests, pandas (plus standard library json, time)
- audit.py: pandas, numpy (plus standard library json, collections)
- build_stats.py: pandas, numpy (plus standard library json, re)
- charts.py: matplotlib (plus standard library json)
- verify_independent.py: standard library only (csv, json, re, collections)
- hero_composite.py: Pillow (plus standard library glob)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Who owns Nashville" (2026-11-28), https://github.com/adowlen/nashville-parcels-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
