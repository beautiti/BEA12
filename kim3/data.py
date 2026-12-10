"""L5: the observed path γ_r : [0, n_r − 1]_ℤ → D_r, per regime.  Data, not axiom.

Source: kim3/data/stage2_colex_formal.csv  (sha256 fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e;
same git blob 0f178b7a… as every other copy in archive/; the two other blobs found there are symlinks to it).
"""
from __future__ import annotations

import csv
import hashlib
import os
from collections import OrderedDict
from typing import Dict, List, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "data", "stage2_colex_formal.csv")
SHA256 = "fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e"
COLS = ["Q", "W", "E", "R", "T", "y"]

Record = Tuple[str, int, Tuple[int, ...], int]   # (date, id, x, C)

# The observation map obs : raw record -> D_r is  (6-set of values, C) ↦ (sorted chain, C).
# Its domain is 6-SETS, not ordered 6-tuples.  Rows whose stored column order is not increasing are
# listed here (spec finding F-DATA-1: exactly one row, GMR4 id 8316, columns T,y swapped; the file's own
# flag order_ok=1 is computed AFTER sorting and therefore does not detect it).
ANOMALIES: list = []


def sha256() -> str:
    with open(CSV_PATH, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load() -> "OrderedDict[str, dict]":
    """regime -> {'N':…, 'K':…, 'path': [Record,…]} in file order (dates verified increasing)."""
    ANOMALIES.clear()
    out: "OrderedDict[str, dict]" = OrderedDict()
    with open(CSV_PATH, newline="") as f:
        for row in csv.DictReader(f):
            r = row["segment"]
            N, K = int(row["N_A"]), int(row["K"])
            d = out.setdefault(r, {"N": N, "K": K, "path": []})
            if (d["N"], d["K"]) != (N, K):
                raise ValueError(f"regime {r} declares two (N_A,K) pairs")
            raw = tuple(int(row[c]) for c in COLS)
            x = tuple(sorted(raw))
            if len(set(raw)) != len(raw):
                raise ValueError(f"row {row['id']}: repeated value, not a 6-set")
            if x != raw:
                ANOMALIES.append((r, int(row["id"]), raw, x))
            d["path"].append((row["date"], int(row["id"]), x, int(row["Abc"])))
    for r, d in out.items():
        dates = [p[0] for p in d["path"]]
        if dates != sorted(dates):
            raise ValueError(f"regime {r}: dates not increasing")
    return out
