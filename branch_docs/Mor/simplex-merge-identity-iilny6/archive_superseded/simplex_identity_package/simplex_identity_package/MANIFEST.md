# MANIFEST - simplex_identity_package.zip

built 2026-11-21 17:02 UTC from commit 96074c4 by simplex_identity/package.py

## Code that ran (with evidence)

| code | status | outputs |
|---|---|---|
| `simplex_identity/verify_36D7.py` | ran: host (make all, 2422149) and clean container (8e408aa), exit 0, 23 PASS | verify_36D7_output.txt |
| `simplex_identity/hull_convS.py` | ran: host and container, exit 0, 19 PASS | hull_convS_output.txt, certificates/ |
| `simplex_identity/verify_certificate.py` | ran: host and container, exit 0, 23 PASS | verify_certificate_output.txt |
| `simplex_identity/independent_check.py` | ran: host and container, exit 0, 11 PASS | independent_check_output.txt |
| `simplex_identity/tests/test_analogues.py` | ran: host and container (make all), passed | (stdout in reproduction_container_outputs/container.log) |
| `simplex_identity/time_layer_v2/time_layer_v2.py` | ran: host (202ea09; live foreground run 14:35:46-14:38:42) and container, exit 0 | time_layer_v2/report.txt, states.csv, transitions.csv |
| `simplex_identity/time_layer_v3/time_layer_v3.py` | ran: exit 0 (82.6 s); exact algebraic/geometric section 4 (no statistics) | time_layer_v3/report.txt, states.csv, transitions.csv |
| `simplex_identity/time_layer_v4/time_layer_v4.py` | ran: exit 0 (342.9 s); owner's text read word by word: lattice metric, carrier faces, placing triangulation, face-transition relation, hull containment/intersection, integer separations, cones, decision without added conditions | time_layer_v4/report.txt, states.csv, transitions.csv, face_transitions.csv |
| `simplex_identity/time_layer_v5/time_layer_v5.py` | ran: exit 0 (514 s, commit 9409a24); owner's final decisions: Radon size condition (n >= 8, aff dim 7; n >= k+2 for faces; >= 8 points per exclusive item), 4-block consistency for non-hereditary findings | time_layer_v5/report.txt, states.csv, transitions.csv, face_transitions.csv |
| `simplex_identity/compare_reproduction.py` | ran: host vs container comparison | REPRODUCTION_REPORT.md |
| `simplex_identity/claims_check/verify_claims.py` | ran: exit 0, 37 claims, 36 MATCH, 1 MISMATCH (claim 9.5 was false) | claims_check/verify_claims_output.txt |
| `simplex_identity/session_scripts/verify_data.py` | ran from the repo copy, exit 0 | session_scripts/outputs/verify_data.output.txt |
| `simplex_identity/session_scripts/metric_checks.py` | ran from the repo copy, exit 0 | session_scripts/outputs/metric_checks.output.txt |
| `simplex_identity/session_scripts/sym.py` | ran from the repo copy, exit 0 | session_scripts/outputs/sym.output.txt |
| `simplex_identity/session_scripts/run_*.sh` | ran as launchers in the session (scratchpad paths) | time_layer_v2/report.txt, reproduction_container_outputs/container.log |
| `simplex_identity/Makefile` | ran: make all, exit 0 (host and container) | SHA256SUMS |
| `simplex_identity/Dockerfile` | built and ran the full pipeline, exit 0 | reproduction_container_outputs/ |
| `simplex_identity/package.py` | ran: produced this archive | simplex_identity_package.zip |
| `simplex_identity/rejected/time_layer_S11.py` | RAN BUT REJECTED by the data owner (version 76b9a9b, exit 0, 6c25567) | rejected/time_layer_S11_output.txt, *.csv |
| `simplex_identity/rejected/test_stats_core.py` | RAN BUT REJECTED (7 passed) | - |

## Excluded from the package

| file | reason |
|---|---|
| `simplex_identity/session_scripts/verify_identity.py` | does not run (exit 1, IndentationError); its results are recomputed by verify_36D7.py A1-A6 |
| `simplex_identity/RUN_RECORD.txt` | stale: 7 of 9 recorded hashes no longer match the files |
| `simplex_identity/rejected/time_layer_S11.SHA256SUMS` | stale: refers to version 3338a79 and to paths that moved |
| `simplex_identity/docker_ca/.gitkeep` | empty placeholder |
| `.github/workflows/simplex_identity_reproduce.yml` | never run (requires a manual trigger on GitHub) |

## Files in the package (sha256)

```
92ef2eb42de4452b2d7c820d5cfc43b9dfbfdc67d068a8ec71a5e854cfba4c3a  R1/data/jspreadsheet.xlsx
9cf903067af3c891e992ccbcd044e29cce6490e78954468f3dd58f0b4bc649cb  simplex_identity/.gitignore
47328a07f2c2c7e4a61d764be661d4f1ed443753244b493569d09743dae5e758  simplex_identity/Dockerfile
31c9e1f7b10392eade410ffd7a6c850d80e0c4886098ddb022ef774189534d90  simplex_identity/ENVIRONMENT.lock
bb53ba720a1fa943b2c8040236c16b857a1073b1a6eedb0d03a95f397f3eacb4  simplex_identity/IDENTITY_36D7_FORMAL.md
a1116b04138a21dbe296a8e39019d6d0d1a89cd3329f4aaaddd7a11b20763d1b  simplex_identity/Makefile
02a754076e02f0aea4851cbc4563078600bf96a1116796741a7a9d8298c8a389  simplex_identity/REPRODUCE.md
c81c020d5154870117dfc359397c5884ec7f5df24860e5051d2742390e938c00  simplex_identity/REPRODUCTION_REPORT.md
4b4b67d41ce1ee85bf4cf72fae161ed0cb6a1f35b6f2ee63e166538e3ff442fc  simplex_identity/SHA256SUMS
fda5451bff895994e88204e4fcd716b8fbfe47aa7b16f7204cc185265d04d785  simplex_identity/SUMMARY_REPORT.md
6138ff19a4cb80291fac9398f105ed1ca8a610616e2118522b652cca7c1e2f7d  simplex_identity/certificates/convS_certificate.json
4de2342cbb5f18d743c3810983c9695c1fd15e8933a925af0c6ffe45b75cb377  simplex_identity/certificates/convS_certificate.json.sha256
eab281e3012b4ba9bf7eaaa87ee622caf4721ce82c61ed5b2b12cc760619f08f  simplex_identity/claims_check/verify_claims.py
280d22aae79c1a58772c3cfc6838988ea528dc40d4988334c673c19658c7f31f  simplex_identity/claims_check/verify_claims_output.txt
6fba28f2f91d57d8168216341b839a71a7450c1dafcb7a3f3753f4f256ac7b7e  simplex_identity/compare_reproduction.py
6c84154f2b52f295beeb01f3ace57071b2fc011f752d4bbd2b91ccb7ea22c7ff  simplex_identity/hull_convS.py
f05e4a3b9a2e5badc0620dd5ed8112f4bab48a3ad054c329fbd9de0547b5c97b  simplex_identity/hull_convS_output.txt
7f11f5f752f38fed626d126030f61ee1b9885340da6b378f9672b7e672263973  simplex_identity/independent_check.py
262328f41c38c7c3d58f06d59245550a96194adaea038db1a2bddf1e609cfdcf  simplex_identity/independent_check_output.txt
a0cd2a8ad74059bcd617bc3ce8460123e202df177238b089ca388db4c3b67ac8  simplex_identity/package.py
6914341053106ec074eade6e336811392e573d5e64872e0743a44386ea43da25  simplex_identity/rejected/REJECTED.md
ebe4605802b1f00479f429905955def83af4245d36f4cf3c8935cc24d49e6baa  simplex_identity/rejected/stats_core.py
745b8c940c0283304e395a7a72b29f3f360740653231fb5f7b3d3ea646db8ff8  simplex_identity/rejected/test_stats_core.py
e26beba53210ca88f60c77b64b21086db0a9e3eb695738fd7d8ad7a6cddc89a5  simplex_identity/rejected/time_layer_S11.py
6669ebccec9f6e7a3c69a5b22dcce726e2e4785558bad1e73c3a35ea12790b82  simplex_identity/rejected/time_layer_S11_output.txt
28352e6923d464cad3e173f99eef00d31c22a5da5bd1480a78442bcc2c2d21ad  simplex_identity/rejected/time_layer_S11_states.csv
670bf02a88237ece998ac7538a3dc9c498e5324b2fa849429c8836972331e416  simplex_identity/rejected/time_layer_S11_transitions.csv
4e2b156c2503f3fc7bfe33fb2e85045a560bd87a066f23d5c5f9184bfe6c10c4  simplex_identity/rejected/time_layer_config.json
21fd882182ef62e5821695b77f63b01b420819ca785578dcfc23d7fa37662067  simplex_identity/reproduction_container_outputs/container.log
df59abf0c9a40c3a64248de0a7991c30d5bd31caedd228a4fe3a2c2e8ce0caa7  simplex_identity/reproduction_container_outputs/time_layer_v2_report.txt
5cac3d8f7045ecd0ade0172e7d8474b6f00e94a43f2aabfcdd20032c2acc3746  simplex_identity/session_scripts/README.md
a47be12d39b9111bdcf67454e3e8fcd91161976b7e24533bcecfc902efdd02c7  simplex_identity/session_scripts/evidence/convS.in
d4dba73e957608fded0380669b93578d2f9dbaa73c2c65367aad71ea99c07bc8  simplex_identity/session_scripts/evidence/convS.out
69c5f1fedb97c94282fcd753603c5521a4ce1b6432bead0cc88d7253390400f7  simplex_identity/session_scripts/evidence/time_layer_v2_live_run_report.txt
798b936a48ec2fc6d79e2c415a1dfa02cf79221985093bfc7c84534c046618cf  simplex_identity/session_scripts/metric_checks.py
13219abe7e0074c56e57f806342754d980a46ee4a506ac7b2555222f77e01162  simplex_identity/session_scripts/outputs/metric_checks.output.txt
28950297e253013780d8b2ff398e7960f4c70bd6706f3f3941f3452c7b6a8063  simplex_identity/session_scripts/outputs/sym.output.txt
395c1331c48abad9b4005ef7db5e88101630f7f2b2118b1c70f9a7f96c844a5d  simplex_identity/session_scripts/outputs/verify_data.output.txt
1b5ae0e45d50ef1592f6a064a70463cb9f229e9806e37c4c9f6ee6fc59a1bab8  simplex_identity/session_scripts/outputs/verify_identity.output.txt
936e1ca98205be6d07dcd4953ba9bcccd6a653e584cd709e7a84d8cefa44b803  simplex_identity/session_scripts/run_final.sh
2540618b8462fb5f30d0e8ca81d234f261a48e715ffc479df0177328a6ed4f68  simplex_identity/session_scripts/run_repro.sh
b9f3945c4119b07ec1b4c99cd8ba95c982cef1ce1ce0f94b6bae25cbe9359c4b  simplex_identity/session_scripts/run_v2.sh
a47bc88be13a75e801c5743bd936e4636b1dc4b771b1e7740d578b59fd28910f  simplex_identity/session_scripts/sym.py
92fe7cda3193bf4f367a9dcfff54eba8bc8a419815ae444a634471e472e50d61  simplex_identity/session_scripts/verify_data.py
bad86974fa6e11efcaff200fa2bb0c68f4f711a7798dff8a19636d80920dae6b  simplex_identity/tests/test_analogues.py
01d4fc712e59d656c85d81af793fc42ce444202eb80c8d43eb9947417995e4b7  simplex_identity/time_layer_v2/SHA256SUMS
adbaaa96c49b4826f74e734110d246b7112100ae51b8fc68cabcf0fd362779a3  simplex_identity/time_layer_v2/config.json
c084e8437c04a5600b5b18d1c3f2ebb4ecf87cd0797ed640a3f0f39886676ba2  simplex_identity/time_layer_v2/report.txt
c75e2c295890afc7eeaff0de1a8b33278e17d28d66ff78fd6e8f5b1ed2f98ce9  simplex_identity/time_layer_v2/states.csv
47030dc530049566424e9a3e951e5564ce2574bb4d226575b520d2b82a073a1a  simplex_identity/time_layer_v2/time_layer_v2.py
4cd17681fe109c5ce0ca3ff30c964ebdc35c3ee505cbf5a73887fc633cf610ca  simplex_identity/time_layer_v2/transitions.csv
718985b40fc1d56aefd4da31abbdf666db853ab384146219126dceaf20aab8c1  simplex_identity/time_layer_v3/SHA256SUMS
034eba0fd88c3e03178e3edc85952fcbe90028df2f9fc457fd66934c7510486e  simplex_identity/time_layer_v3/config.json
5b438b97ece09b22a33eb618d46993ddafd27bd8863d62c53c46e895bfbdcb23  simplex_identity/time_layer_v3/report.txt
c75e2c295890afc7eeaff0de1a8b33278e17d28d66ff78fd6e8f5b1ed2f98ce9  simplex_identity/time_layer_v3/states.csv
0e9d6f52aedd8fc860f3a06e1fc0c2fa20c2e2be92ca8b080e8e51162e4f70d6  simplex_identity/time_layer_v3/time_layer_v3.py
4cd17681fe109c5ce0ca3ff30c964ebdc35c3ee505cbf5a73887fc633cf610ca  simplex_identity/time_layer_v3/transitions.csv
697658f0816140bcfb372b5b30d798a17659f98939c7a64b330f40fead5005fb  simplex_identity/time_layer_v4/SHA256SUMS
5ee3e69a6f5223a7e2332ed8539cb00d246a3213ce81f3fa53c007fb4d9667bf  simplex_identity/time_layer_v4/config.json
caf302ae2263556b8d6841f7045f1c4aa1a8022f27b5b86bb649039c591c5402  simplex_identity/time_layer_v4/face_transitions.csv
45603111691fa59f7719832c66fc43cf0d33cc96f54d398db5852a471faad684  simplex_identity/time_layer_v4/report.txt
5685418c13d8b4cc7bef2a351959f9eedad7914bc03799d41bc84b9da8728793  simplex_identity/time_layer_v4/states.csv
599afe657296eba9ddc3207a02072b77db781a5dd291e33ff5743f5e1bd75ef3  simplex_identity/time_layer_v4/time_layer_v4.py
abb8b2297475d69b53e7e3b4c6c880688be3e88f404e10c7f2a768806a3d8206  simplex_identity/time_layer_v4/transitions.csv
7d126a59fb2127dfb86c2b41d983b48f4b3beb3e561120b5fd3e4a2150ff55a8  simplex_identity/time_layer_v5/SHA256SUMS
c3a7c0b854136ca9c016b5542a4bb2f57329102188e5c8ea63b8c1ffc5d987ca  simplex_identity/time_layer_v5/config.json
caf302ae2263556b8d6841f7045f1c4aa1a8022f27b5b86bb649039c591c5402  simplex_identity/time_layer_v5/face_transitions.csv
990058778e2a85b15e9da0354f2731c476d11a41aed5331b4c8648f07d3ec9f5  simplex_identity/time_layer_v5/report.txt
5685418c13d8b4cc7bef2a351959f9eedad7914bc03799d41bc84b9da8728793  simplex_identity/time_layer_v5/states.csv
c8ee82e37cfdd202e0e4704122b9fe9119ccbe5ccb1c814b88f849d983348b8f  simplex_identity/time_layer_v5/time_layer_v5.py
abb8b2297475d69b53e7e3b4c6c880688be3e88f404e10c7f2a768806a3d8206  simplex_identity/time_layer_v5/transitions.csv
cd897205c27577d5ec8ffb9c596c17cfd2a61dc374d9cb83a43f646a67d3beaa  simplex_identity/verify_36D7.py
a2ec292eff27be42ca7461c7c50a2c213be550bce3a964e8f27fa03159f9aebd  simplex_identity/verify_36D7_output.txt
2ff943575f2de5c69c9c3a1b21bc8ab5d43048e785505943c60d98366d156d8a  simplex_identity/verify_certificate.py
e4eabb86018d08f3cdab6edde6ee19e4d9b704a229613d69fcbaee087591dbd1  simplex_identity/verify_certificate_output.txt
```
