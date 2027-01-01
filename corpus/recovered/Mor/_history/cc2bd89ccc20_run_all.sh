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
