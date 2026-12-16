# ADM1 feedstock fractionation and the inert lignin fraction (checked)

Dec 7, 2026 research output, reviewed by the vps3 OpenBot final check on 12 Dec 2026: **PASS WITH FLAGS**.

## Summary

Literature on ADM1 input characterisation: fibre analysis (NDF/ADF/ADL) splits carbohydrates into starch, cellulose, hemicellulose and lignin; lignin is treated as entirely inert in the model; and simplified fractionation sets the inert fraction equal to total COD minus BMP. Values are modelling inputs and assumptions, not measured methane yields for yard waste.

## Verified findings

- **1. Advancing the predictive techno-economic and lifecycle assessment of prairie grass and manure co-digestion for renewable natural gas applications — ADM1 feedstock fractionation for prairie grass (grass/herbaceous feedstock): volatile solids split into proteins, lipids, carbohydrates; NDF/ADF/ADL further split carbohydrate into starch, cellulose (ADF - ADL), hemicellulose (NDF - ADF), and lignin (ADL).**
  - Quote: "Verbatim: 'Neutral detergent fiber (NDF), acid detergent fiber (ADF), and acid detergent lignin (ADL) are used to further categorize the carbohydrate fraction as starch (RF + NfE - NDF), cellulose (ADF - ADL), hemicellulose (NDF - ADF), and lignin (ADL).' Table 1 ADL (%TS): cattle manure 14.96, switchgrass 5.35, indiangrass 3.8, big bluestem 3.80, prairie biomass 4.32."
  - Conditions: Methodology follows Koch et al. (2010); composition from literature review averaging cattle manure and prairie biomass; prairie biomass = average of switchgrass (Panicum virgatum L.), indiangrass (Sorghastrum Nutans L.), big bluestem (Andropogon Gerardii); all prairie biomass dried per Khanchi and Birrell (2017); Table 1 units %TS; 'ADM1 kinetic parameters were not adjusted for this study.'
  - Opened: full text
  - Limits: Composition values are literature-review averages, not measured for the study's own grass samples; no leaves or woody/branch material in this source.
  - Source: [Wild Katherine; Dominguez Juan Carlos; Moore Lisa Schulte; Mba Wright Mark](https://pmc.ncbi.nlm.nih.gov/articles/PMC12518338)
- **2. Advancing the predictive techno-economic and lifecycle assessment of prairie grass and manure co-digestion for renewable natural gas applications — Lignin assigned to the inert fraction X_I: 'Lignin is entirely inert within this model, while lipids, proteins, and starches are entirely biodegradable. Cellulose and hemicellulose are partially degradable.'**
  - Quote: "Verbatim: 'Lignin is entirely inert within this model, while lipids, proteins, and starches are entirely biodegradable. Cellulose and hemicellulose are partially degradable.' Table 2 row 'Lignin (ThOD I) | C 10.92 H114.24 O5.76 | 1.56' under 'ThOD (g O2/g TS)' (formula printed C~10.92~H1~14.24~O~5.76~)."
  - Conditions: Theoretical oxygen demand (ThOD) used to quantify degradability of proteins, lipids, starch, cellulose, hemicellulose and lignin; 'As lignin has no defined structure, Nadji et al. (2009) determined the formula from Stipa Tenacissima (L.)'; composite material X_c Eq. (2) in kgCOD/m^3 with substrate density rho assumed 1,000 kg/m^3.
  - Opened: full text
  - Limits: Lignin formula taken from Stipa tenacissima (L.), not from prairie grass, because 'lignin has no defined structure'; inert assignment is a model assumption, not a measured methane yield for grass lignin; ThOD 1.56 g O2/g TS is a stoichiometric parameter, not a measured biodegradability.
  - Source: [Wild Katherine; Dominguez Juan Carlos; Moore Lisa Schulte; Mba Wright Mark](https://pmc.ncbi.nlm.nih.gov/articles/PMC12518338)
- **3. Advancing the predictive techno-economic and lifecycle assessment of prairie grass and manure co-digestion for renewable natural gas applications — Degradability coefficient d and f-factors allocate composite X_C into carbohydrates X_Ch, lipids X_L, proteins X_P, and inert X_I (kgCOD/kgCOD).**
  - Quote: "Verbatim: 'The degradation coefficient, shown in Equation 3, determines the degradable parts of cellulose and hemicellulose. Equations 4-7 show the f-factor calculations, all represented in terms of kgCOD/kgCOD.' Equations as printed inline: 'd=NDF−VS1−DVSNDF−ADL (3)' and 'fI_xc=ADL+NDF−ADL1−dVS (7)'; f-factors f Ch_xc, f L_xc, f P_xc, f I_xc."
  - Conditions: Degradation percentages D_VS assumed 49.5% (cattle manure) and 36.1% (prairie biomass) (Jabłoński et al., 2015; Niu et al., 2015); 'ADM1 kinetic parameters were not adjusted for this study'; f-factor equations 4-7 all in kgCOD/kgCOD.
  - Opened: full text
  - Limits: D_VS values assumed from literature, not measured for these feedstocks; 'little literature available for co-digestion calibration parameters at different ratios'; 'new feedstock parameters could widely impact the predicted results of the model.'
  - Source: [Wild Katherine; Dominguez Juan Carlos; Moore Lisa Schulte; Mba Wright Mark](https://pmc.ncbi.nlm.nih.gov/articles/PMC12518338)
- **4. Comprehensive determination of input state variables dataset required for anaerobic digestion modelling (ADM1) based on characterisation of organic substrates — Silage (corn silage) organic matter fractionation by anaerobic respirometry into inert X_i, easily biodegradable S_s, slowly biodegradable X_s, hydrolysis rate k_h, and mu·X_B.**
  - Quote: "Verbatim Table 3 Silage row: X_i 75.0 | S_s 19.7 | X_s 334 | k_h 0.37 | mu·XB 0.16."
  - Conditions: Substrate: silage = corn silage (Table 1); substrates stored at −20 °C, frozen solid wastes ground; inoculum from well-established CSTR (hydraulic retention time 24 days, fed with horse feed and centrifuged slurry); respirometry cells 1.2 L with 1 L inoculum + 5 gCOD substrate; headspace N2/CO2 (70/30); continuously mixed at 1200 rpm; 38 °C for 17 days; gas production monitored by pressure sensors; fractions by mathematical optimization (least-squares vs methane production rates, Monte Carlo). Table 3 caption 'Organic matter fractionation determined by anaerobic respirometry test.' Units as printed per column: X_i, S_s, X_s in gO2·kgWW^−1; k_h, mu·XB in j^−1.
  - Opened: full text
  - Limits: Sum S_s + X_s constrained equal to BMP on COD basis; X_i = total COD − BMP; X_B treated as constant during trial (high inoculum-to-substrate ratio), bacterial growth/decay neglected.
  - Source: [Fisgativa Henry; Zennaro Bastien; Charnier Cyrille; Richard Charlotte; Accarion Guillaume; Béline Fabrice](https://pmc.ncbi.nlm.nih.gov/articles/PMC7013330)
- **5. Comprehensive determination of input state variables dataset required for anaerobic digestion modelling (ADM1) based on characterisation of organic substrates — Silage particulate ADM1 input state variables X_c, X_ch, X_pr, X_li and X_i^a.**
  - Quote: "Verbatim Table 6 Silage row: X_c 0.00 | X_ch 296 | X_pr 13.9 | X_li 24.6 | X_su 0.00 | X_aa 0.00 | X_aglc 0.00 | X_c4 0.00 | X_pro 0.00 | X_ac 0.00 | X_h2 0.00 | X_i^a 0.17."
  - Conditions: Table 6 'Set of ADM1 model particulate input state variables for all substrates'; units kgO2·m^−3; 'X_i in this table correspond to the calculate particulate inert content using Ni value from Table 4' (Table 4 silage N_i 0.002 kmoleN·kgO2^−1; default N_i 0.004 footnoted as default value for greases).
  - Opened: full text
  - Limits: All composite and biomass particulate variables (X_c, X_su, X_aa, X_ac, X_pro, X_c4, X_h2) print 0.00 for silage; X_i is derived via N_i from Table 4, not measured directly.
  - Source: [Fisgativa Henry; Zennaro Bastien; Charnier Cyrille; Richard Charlotte; Accarion Guillaume; Béline Fabrice](https://pmc.ncbi.nlm.nih.gov/articles/PMC7013330)
- **6. Comprehensive determination of input state variables dataset required for anaerobic digestion modelling (ADM1) based on characterisation of organic substrates — COD share of proteins, lipids and carbohydrates from composition: proteins(%COD)=100 × proteins × 1.42 / COD; lipids(%COD)=100 × lipids × 2.86 / COD (per Girault et al. [2]); carbohydrates(%COD)=100 − proteins(%COD) − lipids(%COD).**
  - Quote: "Verbatim: 'proteins(%COD)=100∗proteins(gproteinskgVS)∗1.42(gO2gproteins)COD(gO2kgVS)' ; 'lipids(%COD)=100∗lipids(glipidskgVS)∗2.86(gO2glipids)COD(gO2kgVS)' ; 'Finally, the COD proportion of carbohydrates was determined as the remaining COD fraction after removal of the lipids and proteins from total COD. carbohydrates(%COD)=100−proteins(%COD)−lipids(%COD)'. Table 2 silage: lipids 7.1% COD, proteins 7.8% COD, carbohydrates 85.2% COD."
  - Conditions: Protein from organic nitrogen N_org (TKN − NH4+) × 6.25; lipids by NMR on dry substrates; COD proportions per kgVS; eleven substrates from agro-industrial, agricultural and urban sectors (slurry, greases, primary/secondary sludge, vinasses, biowaste, feed residues, silage, horse feed, manure, grape marc); collected by Irstea-OPAALE and INRA-LBE, mainly Rennes and Narbonne, France.
  - Opened: full text
  - Limits: Conversion factors 1.42 and 2.86 g O2/g taken from Girault et al. [2], not re-measured; carbohydrates derived as the remaining COD fraction by difference.
  - Source: [Fisgativa Henry; Zennaro Bastien; Charnier Cyrille; Richard Charlotte; Accarion Guillaume; Béline Fabrice](https://pmc.ncbi.nlm.nih.gov/articles/PMC7013330)
- **7. Comprehensive determination of input state variables dataset required for anaerobic digestion modelling (ADM1) based on characterisation of organic substrates — Simplified fractionation model: inert fraction X_i equals total COD minus BMP, i.e. S_s + X_s.**
  - Quote: "Verbatim: 'As previously mentioned for the simplified model, the inert fraction X_i is equal to the total COD minus the BMP, i.e. Ss + Xs.'"
  - Conditions: Three-compartment model: S_s easily biodegradable and directly assimilable; X_s slowly biodegradable (hydrolyzed first); X_i inert, not transformed; inoculum-to-substrate ratio high so X_B constant, bacterial growth/decay neglected; BMP on COD basis.
  - Opened: full text
  - Limits: Measured N_org includes inert nitrogen in substrate-dependent proportions not covered by default N_i parameter (0.004); N_i modified per substrate (Table 4 silage N_i 0.002 kmoleN·kgO2^−1).
  - Source: [Fisgativa Henry; Zennaro Bastien; Charnier Cyrille; Richard Charlotte; Accarion Guillaume; Béline Fabrice](https://pmc.ncbi.nlm.nih.gov/articles/PMC7013330)
- **8. Comprehensive determination of input state variables dataset required for anaerobic digestion modelling (ADM1) based on characterisation of organic substrates — Nil/negative results in ADM1 input variable determination.**
  - Quote: "Verbatim: 'The variables S_h2, S_ch4 and S_I were considered nil.' and 'composites (X_c) and all biomasses (X_su, X_aa, X_ac, X_pro, X_c4, X_lcfa and X_h2) were considered nil.' Table 3 grape marc k_h 0.003 j^−1 (as printed, near-nil hydrolysis rate)."
  - Conditions: Steps 5-6 of input-variable determination for all substrates including silage; Table 3 anaerobic respirometry outputs.
  - Opened: full text
  - Limits: Nil results are modelling conventions ('considered nil'), not measured zeros; applies to soluble and particulate variables across substrates, not lignin-specific.
  - Source: [Fisgativa Henry; Zennaro Bastien; Charnier Cyrille; Richard Charlotte; Accarion Guillaume; Béline Fabrice](https://pmc.ncbi.nlm.nih.gov/articles/PMC7013330)

## Review flags (vps3 OpenBot final check, 12 Dec 2026)

**Contradictions**
- None between output and pages. Recomputations: ADL prairie biomass mean (5.35+3.8+3.80)/3 = 4.317 → 4.32 as printed; Table 2 silage row 7.1 + 7.8 + 85.2 = 100.1, while the stated method gives 100 − 7.8 − 7.1 = 85.1, so the source's own row is off by 0.1 through rounding. The output quotes both faithfully, so no output error, but do not present 85.2 as a derived figure.
- Source typo in entry 2's formula: the page markup is `C10.92H1<sub>14.24</sub>O5.76`, i.e. a stray "1" before the subscript, which is why the output reads "H114.24". The printed ThOD 1.56 only works with H14.24: I get 1.562 g O2/g from C10.92H14.24O5.76, and 3.46 g O2/g if hydrogen really were 114.24. Faithful transcription of an impossible formula. Do not put "H114.24" into a model.
- X_i appears twice on different bases: Table 3 silage X_i 75.0 gO2·kgWW−1 (about 75 kgO2 per m3 of wet substrate) against Table 6 X_i 0.17 kgO2·m−3. The Table 6 footnote says that X_i is recalculated through N_i, so these are not the same quantity; the output quotes each correctly but they cannot be swapped.
- Table 6 X_ch 296 kgO2·m−3 sits about 19 % below Table 2's carbohydrate COD (0.852 × 428.9 = 365 gO2·kgWW−1) unless a density factor applies; the source prints no density for Table 6. Source gap, not an output claim.
- Unit note: "j−1" is French jour, i.e. per day, so k_h 0.37 is d−1. The output keeps the printed unit unchanged, which is correct handling, but anyone reusing it should read j as day.
**Citation problems**
- None found. Wild, Dominguez, Moore (Lisa Schulte), Mba Wright: Frontiers in Bioengineering and Biotechnology 13:1651510, DOI 10.3389/fbioe.2025.1651510, ISSN 2296-4185, published 30 Sep 2025, PMCID PMC12518338 (PMID 41098617). Fisgativa, Zennaro, Charnier, Richard, Accarion, Béline: Data in Brief 29:105212, DOI 10.1016/j.dib.2020.105212, e-published 31 Jan 2020, PMCID PMC7013330 (PMID 32071987). Both DOIs resolve to the described papers; author order as printed matches the packet.
- Both are open access (Frontiers CC BY; Data in Brief CC BY-NC-ND), so "how_opened: full text" is accurate for every entry, including tables 1, 2, 3, 4, 5 and 6.
- The two sources the notes mark as skipped (Biernacki 2013, Lübken et al. 2015) carry no entries in the extract, so nothing in the table is standing in for them.
**Scope**
- The unit is yard waste, but neither source studied yard waste. Wild et al. is a techno-economic and lifecycle model of prairie biomass (switchgrass, indiangrass, big bluestem) plus cattle manure, with literature-averaged composition and deliberately unadjusted kinetics, so its NDF/ADF/ADL split is a modelling input, not a measurement. Fisgativa et al. is corn silage among eleven substrates, and its "lignin" entry does not exist as a separate measured fraction; inertness enters only through X_i from the COD balance.
- The lignin-to-inert assignment the unit leans on is therefore a model assumption in Wild et al., supported by a ThOD stoichiometry borrowed from Stipa tenacissima, not a measured methane yield for grass lignin. The output says this in its limits.
- The null, "no MATCH source contains ADM1 fractions for leaves or woody/branch material", holds for these two opened sources, which is all the extract covers. It is a search result from the earlier run, not something these pages can re-establish, and the two unopened sources leave it a shallow null rather than a strong one.
