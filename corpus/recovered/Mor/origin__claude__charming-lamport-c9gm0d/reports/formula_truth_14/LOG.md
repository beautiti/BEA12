# יומן ריצה

- התחלה: 2026-12-07T07:48:29Z
- python: Python 3.13.18; openpyxl: 3.1.5
- git HEAD של Mor בזמן הריצה: 59e42d4d5f084d82dc855ec46ca89b6239cf3f0c

## sha256 של הקלטים
```
d047f1d70be282f42257cdccd1d80a09a775ae44a30d88fba1a33c20f959c6bf  inputs/truth_v2_all.zip
a826c27bce2f8683b452c40a6dab5dc01d2580119510904131dd7de550d73e04  inputs/input_from_raw_S.csv
92ef2eb42de4452b2d7c820d5cfc43b9dfbfdc67d068a8ec71a5e854cfba4c3a  inputs/jspreadsheet.xlsx
07f988548e6245f55ffb8a06bb1e4d508c68c98ebbb9d2f13dedd01efea8acf0  inputs/06_LAWS_DEFINITIONS_S.md
8b222e0ef784f46310ddb194a1bd8d765f64b9cb81386879ea129f410439dc4a  inputs/formal/SYSTEM_MAP_FORMAL.md
5c3cd21fc4ce0f90072d1c489c4c301b8537b8bd9f5a4d9824e36966cb3b88c3  inputs/formal/angel33_package.zip
f0d771d3b2eda781c357d76d1f21d091dde34adad12e333f193f020b59c84ac0  scripts/build.py
aae34a61f9d7715645710761da0e9f033c5b1a6802baaf0c9ab0d2f144ccb3c0  scripts/check.py
ec8bd6502c6178e4a2dc7eb6efd02af9705764ade6f30ae40b8e29ced048a729  scripts/gen_schema.py
5561a8795805a39096fb31dee10fa97e293599f3af435e9076e6aafbd9a9d026  scripts/make_md.py
6df78cc27bb792898bcb45ca50eb6a2775dc5cee3343000f7d42e7283c7a5912  scripts/formulas.json
37a62e55a27126891912e5465366279ec613babb0b73930ec9dbbd75c7e1feb5  scripts/run_all.sh
```

## python3 -I scripts/gen_schema.py
```
schema OK 2396 inventory ids, 14 formula ids
```

## python3 -I scripts/build.py
```
input truth_v2_all.zip {'sha256': 'd047f1d70be282f42257cdccd1d80a09a775ae44a30d88fba1a33c20f959c6bf', 'bytes': 2048401}
input input_from_raw_S.csv {'sha256': 'a826c27bce2f8683b452c40a6dab5dc01d2580119510904131dd7de550d73e04', 'bytes': 204948}
input jspreadsheet.xlsx {'sha256': '92ef2eb42de4452b2d7c820d5cfc43b9dfbfdc67d068a8ec71a5e854cfba4c3a', 'bytes': 236785}
input 06_LAWS_DEFINITIONS_S.md {'sha256': '07f988548e6245f55ffb8a06bb1e4d508c68c98ebbb9d2f13dedd01efea8acf0', 'bytes': 104893}
input formal/SYSTEM_MAP_FORMAL.md {'sha256': '8b222e0ef784f46310ddb194a1bd8d765f64b9cb81386879ea129f410439dc4a', 'bytes': 209471}
input formal/angel33_package.zip {'sha256': '5c3cd21fc4ce0f90072d1c489c4c301b8537b8bd9f5a4d9824e36966cb3b88c3', 'bytes': 649511}
29 files + commit available in local git: 0 of 30
raw rows 4558 ; rows not equal to an xlsx row: 0 ; rows whose segment/N_A/K differ from 06 §3.2 date table: 0
populations: {'POP-ALL': 4558, 'POP-S1': 170, 'POP-S2': 3, 'POP-S3': 521, 'POP-S4': 230, 'POP-S5': 230, 'POP-S6': 147, 'POP-S7': 354, 'POP-S8': 384, 'POP-S9': 549, 'POP-S10': 221, 'POP-S11': 1749, 'POP-Z1966': 1966, 'GRP-S9-S7-S2': 906}
unions of whole regimes with exactly 1,966 records: 0 ; Z1966 by regime: {'S1': 7, 'S3': 14, 'S4': 7, 'S5': 39, 'S6': 3, 'S7': 49, 'S8': 6, 'S9': 61, 'S10': 31, 'S11': 1749}
formulas in: 14 ; bit-identical groups: [['F02', 'F13'], ['F03', 'F14'], ['F04', 'F05', 'F06']]
stage-1 matches: 78 {'F01': 7, 'F04': 7, 'F05': 7, 'F06': 7, 'F07': 4, 'F08': 6, 'F09': 5, 'F10': 4, 'F11': 24, 'F12': 7}
label priority overrides (אסימון/לא מסווג → חוק/אילוץ): 0 []
label rule over all 389 MEA rows: changed 0 []
tests recomputed from raw: 196 ; equal to truth_v2: 196 ; differing: []
formal sources in truth_v2: 5 {'MEA-9f9850ad': 'לא נמצא', 'MEA-465c8e58': 'לא נמצא', 'MEA-382899b3': 'לא נמצא', 'MEA-9b5721f4': 'בנוסח מנורמל בלבד (סימני כיווניות הוסרו); לא ביט-בביט', 'MEA-6846675d': 'לא נמצא'}
truth rows (full): 287 ; partial (number verified, claim not full): 85 ; separate populations: 62 ; not equal to truth_v2: 0 ; formal rows: 5 ; real contradictions (same merge_key, different value): 0
determinism checks: 70
ledger rows: 2410 ; inventory in: 2396 ; included: 15
OK
```

## python3 -I scripts/make_md.py
```
md OK
```

## python3 -I scripts/check.py --selftest
```
CHECK PASS | errors: 0
rows: truth 287 partial 85 separate 62 formal 5 ledger 2410 recomputed tests 196
SELFTEST new label -> rejected
SELFTEST missing formula in ledger -> rejected
SELFTEST missing inventory id -> rejected
SELFTEST computed law without source -> rejected
SELFTEST locator to other numbers -> rejected
SELFTEST formal source missing tag -> rejected
SELFTEST separate population leak -> rejected
SELFTEST contradiction -> rejected
SELFTEST formal included without re-read -> rejected
```

- סיום: 2026-12-07T07:48:31Z
