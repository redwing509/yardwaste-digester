# Composition of orchard prunings, fallen leaves and olive leaves/branches (checked)

Dec 7, 2026 research output, reviewed by the vps3 OpenBot final check on 12 Dec 2026: **PASS WITH FLAGS**.

## Summary

Composition data for woody and leaf feedstocks: orchard-pruning residue with Klason lignin 19.0 ± 0.4% (dry basis), fallen leaves with TS 91.6%, VS 85.1% and C/N 51.9 ± 1.8, and indicative composition of olive-tree leaves and branches. These are substrate characterisation values for ADM1-type inputs.

## Verified findings

- **1. Structural Characterization of the Milled-Wood Lignin Isolated from Sweet Orange Tree (Citrus sinensis) Pruning Residue — Table 1: OTP residue constituents, dry basis.**
  - Quote: "Table 1 'Abundance (in percentage) of the main constituents of OTP residue (dry basis)': Acetone extractives 3.0 ± 0.3; Methanol extractives 0.6 ± 0.0; Water-soluble material 0.3 ± 0.0; Klason lignin 19.0 ± 0.4; Acid-soluble lignin 2.2 ± 0.3; Hemicelluloses 29.3 ± 1.8; Cellulose 40.5 ± 0.3; Proteins 2.7 ± 0.1; Ash 2.4 ± 0.0."
  - Conditions: Substrate: orange tree pruning residue, mainly small thin branches ~3–5 cm diameter, Seville, Spain; air-dried; milled IKA MF 10 knife mill through 2 mm and 1 mm sieves. Dry basis. Extractives: Soxhlet acetone 8 h, methanol 8 h, water 4 h. Klason lignin Tappi T222 om-88; acid-soluble lignin Tappi UM 250 at 205 nm. Cellulose: acid chlorite delignification then alkali. Protein: N via LECO CHNS-932. Ash: calcination 575 °C, 6 h. Three replicates per component.
  - Opened: full text
  - Limits: Orchard pruning (Seville), not municipal yard waste. No lipid fraction reported; protein 2.7 ± 0.1 only.
  - Source: [Mario J Rosado; Jorge Rencoret; Ana Gutiérrez; José C del Río](https://pmc.ncbi.nlm.nih.gov/articles/PMC10143716/)
- **2. Enhancing the solid-state anaerobic digestion of fallen leaves through simultaneous alkaline treatment — Table 1: fallen-leaf characteristics as SS-AD substrate.**
  - Quote: "Table 1 'Characteristics of leaves and inoculum' — Leaves: Total solids (%) 91.6 ± 0.0; Volatile solids (%) 85.1 ± 0.0; Total carbon (%) 45.4 ± 0.2; Total nitrogen (%) 0.9 ± 0.0; Carbon to nitrogen (C/N) ratio 51.9 ± 1.8; pH 6.8 ± 0.1; Alkalinity (g CaCO3/kg) 3.5 ± 0.0; Total volatile fatty acid (g/kg) 1.5 ± 0.1; Water soluble extractives (%) 25.7 ± 0.4; Ethanol soluble extractives (%) 7.3 ± 0.3; Cellulose (%) 11.1 ± 0.4; Hemicellulose (%) 11.5 ± 0.1; Lignin (%) 22.7 ± 0.6. Inoculum column for these parameters: N/D ('ND, not determined')."
  - Conditions: Fallen leaves, OARDC campus, Wooster, OH, USA, October 2009; dried 40 °C 72 h; ground through 9 mm sieve. Basis: carbohydrate and lignin on dry matter; rest on total weight. Extractives/hydrolysis per NREL LAP (Sluiter et al., 2008, 2010); HPLC Shimadzu LC-20AB, Biorad Aminex HPX-87P, RID. Inoculum: mesophilic digester effluent fed food-processing waste. 1-L glass reactors, 37 °C, 30 days, no agitation.
  - Opened: full text
  - Limits: Protein and lipid NOT reported (null). Campus leaves, Oct 2009; not documented municipal yard/garden waste.
  - Source: [Lo Niee Liew, Jian Shi, Yebo Li](https://pubmed.ncbi.nlm.nih.gov/21803572/)
- **3. Olive by-products for animal feed (FAO page carrying Table 18) — Table 18: indicative composition of olive leaves and branches.**
  - Quote: "Table 18 'Indicative chemical composition of olive tree leaves and branches', columns By-product | Dry matter | Organic matter | CP | Crude fibre | EE | NDF | ADF | ADL: Green branch 68 | 90 | 7.7 | 24.5 | 11.2 | - | - | -; Dry branch 87–92 | 91.5 | 7–9 | 23–29 | 6 | - | - | -; Green leaves 50–58 | 95 | 11–13 | 15–18 | 7 | 47 | 28 | 18; Air-dried leaves 95 | 95 | 7–11 | 13–23 | 5 | 40–45 | 28–35 | 18."
  - Conditions: By-products: green branch, dry branch, green leaves, air-dried leaves. Literature: branches usually <3–4 cm diameter; oil-mill leaves carry small wood proportion. Cells print bare numbers; narrative uses percent. Animal-feed context.
  - Opened: full text
  - Limits: Indicative only; secondary compilation, not primary measurement here; not ADM1 input; NDF/ADF/ADL blank '-' for branches.
  - Source: [None printed (FAO corporate page); adapted from Alibes and Berge, 1983.](https://www.fao.org/4/X6545E/X6545E03.htm)

## Review flags (vps3 OpenBot final check, 12 Dec 2026)

**Contradictions**
- Entry 2, C/N 51.9 against 45.4 / 0.9 = 50.4. Source-internal (computed from unrounded values), printed correctly, not an output error.
- Entry 2's "inoculum column N/D for these parameters" is the one soft spot: the thesis version prints measured inoculum values for TS through VFA and N/D only for the four composition rows. I could not check the published Table 1, so this is flagged, not scored as a mismatch.
- Entry 1 sums to exactly 100.0 (3.0 + 0.6 + 0.3 + 19.0 + 2.2 + 29.3 + 40.5 + 2.7 + 2.4), so no lost fraction.
- No cross-entry contradiction: 40.5% cellulose in orange branch wood vs 11.1% in fallen leaves is substrate difference, not conflict. FAO lignin 18–19% sits close to OTP Klason 19.0%, consistent.
**Citation problems**
- Entry 1: DOI 10.3390/polym15081840, Polymers 2023, 15(8):1840, authors Rosado, Rencoret, Gutiérrez, del Río. All match; PMC page itself needed a workaround to open.
- Entry 2: DOI 10.1016/j.biortech.2011.07.005 points to the right paper; PubMed indexes it as 2012, 102(19):8828–34 (online July 2011). The packet prints no journal or year, so nothing is wrong, but any future version should say 2012 issue.
- Entry 3: no author/year/DOI, correctly so; the page carries none. FAO document and chapter title match.
- The extract omits Table 18's four "leaves with x% wood" rows and the ensiled row. Omission, not error.
**Scope**
- OTP is orchard pruning from Seville, not municipal yard waste; campus leaves from Wooster, not documented garden waste; FAO table is animal-feed literature. The output labels all three limits itself, so the "yardwaste-digester" framing rests on proxies that are declared.
- The protein/lipid gap note for entry 2 and the "not ADM1 input" note for entry 3 are correct as printed.
- Conclusion is supported for entries 1 and 3 from re-opened pages, and for entry 2 from the author's own thesis (same dataset), though not from the cited publisher page.
