#!/usr/bin/env bash
# Full pipeline. Requirements: git, cloc, python3 with pandas numpy scikit-learn hdbscan plotly networkx
# tree-sitter tree-sitter-python sentence-transformers (BAAI/bge-m3 is downloaded on first run;
# data/embeddings_bge_m3.npz caches the vectors, so stage 04 only embeds texts that changed).
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
git fetch --all -q
S=research_mapping/scripts
python3 $S/01_inventory_extract.py      # inventory + tree-sitter extraction (all branches, from git objects)
bash    $S/02_cloc.sh                   # cloc per branch
python3 $S/03_depgraph.py               # import / reference dependency graph
python3 $S/04_embed_classify_cluster.py # BGE-M3 embeddings, zero-shot domains, HDBSCAN clusters
python3 $S/06_validate_classifier.py    # accuracy against the hand-labelled gold sample
python3 $S/05_maturity_reports.py       # maturity levels, heatmaps, treemaps, orphan + per-branch reports
python3 research_mapping/s11_identity/rerun_s11_and_charts.py          # recommendations 1-3
python3 research_mapping/topology/topology_per_population.py           # recommendation 5 (about 3 minutes)
python3 research_mapping/topology/render_report.py
python3 research_mapping/verification/reproduce_adhoc_checks.py
python3 research_mapping/verification/verify_merge_claims_S11.py       # exhaustive over 16,273,488 states (about 2 minutes)
python3 research_mapping/recommendation6/arxiv_verify.py               # needs network access to export.arxiv.org
