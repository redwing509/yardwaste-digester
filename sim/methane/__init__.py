"""Feed-composition methane engines (stdlib only except adm1_feed).

Three independent methods, each with its own inputs:

- ``buswell``: Buswell-Boyle stoichiometry from elemental analysis.
- ``nutrient_class``: empirical gas yield and CH4 share per digestible
  substance group (FNR Guide to Biogas 2010, Table 2.3), with first-order
  hydrolysis kinetics for the retention time.
- ``adm1_feed``: the repository's existing QSDsan/EXPOsan ADM1 CSTR engine,
  fed from a biochemical (carbohydrate/protein/lipid) fractionation.

Outputs are model predictions: run, not validated.
"""
