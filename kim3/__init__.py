"""kim3 — executable translation of spec/FORMAL_SPEC.md.

Layering (see spec §0):
  L0 axioms/objects  : combinadics, spaces (D_r)
  L1 rules           : skew (base/fiber generator interface), cmvf (Π_V of source [A])
  L2 constraints     : spaces (M4 -> Ω_r), polytope (H-representation)
  L3 derived         : spaces (empirical envelopes D_eff^θ — labelled SAMPLE)
  L4 counting        : spaces (DP counts, no enumeration), paperB (source [B])
Tooling              : argmin (total order), sat (Mealy PB-SAT), algebra (CRT, F_p rank, exact charpoly)
"""
