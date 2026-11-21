# Independent reproduction in a clean container

- image: simplex-identity sha256:bc76d9fa3193a6df105e72acb10c428367f54c64de88609ff2cc7c81784ea1f8 (simplex_identity/Dockerfile, base ubuntu:24.04 pinned by digest)
- source: clean git clone of branch claude/simplex-merge-identity-iilny6 at commit 8e408aa
- container Python 3.12.3 (host run: Python 3.13.18); numpy 2.5.3, scipy 1.18.1, openpyxl 3.1.5, pycddlib 3.0.2, cddlib 094m, GMP 6.3.0, lrslib 0.71b, Normaliz 3.10.2

## Container run
```
container start: 14:42:50
container exit status: 0
container end: 15:05:31
```

## Comparison: committed host outputs (A) vs container outputs (B), run times masked
```
DIFFER   verify_36D7_output.txt                   1 differing lines, first at line 1:
   A: environment: Python 3.13.18 ; numpy 2.5.3 ; data R1/data/jspreadsheet.xlsx sha256 92ef2eb42de4452b2d7c820d5cfc43b9dfbfdc67d068a8ec71a5e854cfba4c3a
   B: environment: Python 3.12.3 ; numpy 2.5.3 ; data R1/data/jspreadsheet.xlsx sha256 92ef2eb42de4452b2d7c820d5cfc43b9dfbfdc67d068a8ec71a5e854cfba4c3a
DIFFER   hull_convS_output.txt                    1 differing lines, first at line 1:
   A: environment: Python 3.13.18 ; numpy 2.5.3 ; scipy 1.18.1 ; pycddlib (cddlib with GMP rationals)
   B: environment: Python 3.12.3 ; numpy 2.5.3 ; scipy 1.18.1 ; pycddlib (cddlib with GMP rationals)
IDENTICAL verify_certificate_output.txt            sha256(normalised) e94b4571f50ab1d9
IDENTICAL independent_check_output.txt             sha256(normalised) 34a2d3878e8f572d
IDENTICAL time_layer_v2/report.txt                 sha256(normalised) 567b1e2548efc081
IDENTICAL time_layer_v2/states.csv                 sha256(normalised) 4fe5576a375f23da
IDENTICAL time_layer_v2/transitions.csv            sha256(normalised) 62b490fd9ec74e66
IDENTICAL certificates/convS_certificate.json      sha256(normalised) 6138ff19a4cb8029
RESULT: 2 file(s) differ or are missing
```

The two files marked DIFFER differ only in line 1, the environment line, which records the Python version (3.13.18 vs 3.12.3). All other lines are identical:
```
verify_36D7_output.txt: 30 lines ; differing lines after line 1: 0
hull_convS_output.txt: 236 lines ; differing lines after line 1: 0
```

## Check lines in the container outputs
```
verify_36D7_output.txt: PASS 23 ; FAIL 0
hull_convS_output.txt: PASS 19 ; FAIL 0
verify_certificate_output.txt: PASS 23 ; FAIL 0
independent_check_output.txt: PASS 11 ; FAIL 0
```
