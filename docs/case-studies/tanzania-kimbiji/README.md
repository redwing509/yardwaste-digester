# Case study: Kimbiji, Tanzania pilot floating-drum digester (75:25 food/vegetable waste : grasses/leaves)

Status: **submitted / unvalidated**. Found by the digester country survey
(unit 115, Tanzania). The engine check is in [VERIFICATION.md](VERIFICATION.md).

## Primary source

Nsekela, E., Macours, L., Dries, K., Deferme, W., Chacha, N. (2026).
*From waste to fuel: Characterization, upgrading, and storage of biogas from
a pilot-scale MSW digester.* Energy for Sustainable Development 93, 102013.
DOI [10.1016/j.esd.2026.102013](https://doi.org/10.1016/j.esd.2026.102013).
Institutional record: <http://hdl.handle.net/1942/49052> (Hasselt University).

**What was opened.** Only the abstract (UHasselt record as captured by the
survey worker on Dec 7, 2026 and by a search index the same day; title,
volume and article number confirmed in Crossref). The full text was
**NOT OPENED**: the article is closed access (OpenAlex `oa_status: closed`),
the UHasselt document server is restricted to UHasselt staff, and
ScienceDirect returned a bot check (HTTP 403). The author version is
embargoed until 2027-02-01. No unofficial copies were used.

> "A 75:25 mix of food/vegetable waste and grasses/leaves was digested for
> nine weeks in a floating drum system, producing biogas with 65 ± 1 vol% CH4,
> 33.3 ± 1 vol% CO2, and 277 ± 1 ppm H2S. Upgrading with rusted steel wool and
> Ca(OH)2 increased methane to 82 ± 1 vol% and reduced H2S to below 3 ppm,
> achieving 62% CO2 and 99.3% H2S removal. Calorimetric testing showed
> upgraded gas reached 303 W, surpassing both untreated biogas (79 W) and
> LPG (230 W)."

(The record's text has OCR artefacts: "±" shows as "f" and subscripts as
"A"; they are corrected here.)

## Every reported number we could see

| Quantity | Reported | Source |
|---|---|---|
| Feed mix | 75:25 food/vegetable waste : grasses/leaves (basis, wet or VS, not stated) | abstract |
| Run length | nine weeks | abstract |
| Digester type | floating drum, pilot scale, Kimbiji | abstract |
| Raw biogas CH4 | 65 ± 1 vol% | abstract |
| Raw biogas CO2 | 33.3 ± 1 vol% | abstract |
| Raw biogas H2S | 277 ± 1 ppm | abstract |
| Upgraded CH4 | 82 ± 1 vol% | abstract |
| Upgraded H2S | below 3 ppm | abstract |
| CO2 / H2S removal | 62 % / 99.3 % | abstract |
| Calorimetric output | 303 W upgraded, 79 W raw, 230 W LPG | abstract |
| Digester volume | UNKNOWN | full text not opened |
| Feed amount (kg/d), dilution | UNKNOWN | full text not opened |
| TS, VS of feed | UNKNOWN | full text not opened |
| Elemental / biochemical composition of feed | UNKNOWN | full text not opened |
| HRT | UNKNOWN | full text not opened |
| Temperature | UNKNOWN | full text not opened |
| OLR | UNKNOWN | full text not opened |
| Gas volume, specific methane yield | UNKNOWN | full text not opened |
| pH, VFA, alkalinity | UNKNOWN | full text not opened |

Related, same first author (abstract seen in a search index only; the record
<http://hdl.handle.net/1942/49641> is behind the same UHasselt restriction, so
treat as NOT OPENED): a 2025 conference paper on lab mixes of food waste,
vegetables, fruits and grass/leaves reports the highest cumulative biogas,
12,000 cm3, for 75:25 food waste : grass/leaves at fine particle size (≤2 mm),
pH 6.3 to 7.6 over 30 days. The VS added is not in the abstract, so no yield
can be derived.

## What this case is and is not

- It is a real operating pilot measurement in Tanzania with 25 % grasses and
  leaves in the feed.
- It is **not** a dedicated yard-waste digester: 75 % of the feed is
  food/vegetable waste, so it cannot be used as evidence of yard-waste-only
  performance.

## Literature inputs used by the engines (all opened Dec 7, 2026)

Kimbiji's own feed was not characterised in anything we could open, so the
engines use proxy feeds:

| Ref | Used for | Values used |
|---|---|---|
| Poggio, D., Walker, M., Nimmo, W., Ma, L., Pourkashanian, M. (2016). Waste Management 53:40-54, [doi:10.1016/j.wasman.2016.04.024](https://doi.org/10.1016/j.wasman.2016.04.024), open copy <https://eprints.whiterose.ac.uk/id/eprint/102448/> (CC BY-NC-ND) | UK household food waste (FW) and green waste (GW): elemental analysis (Table 4), biochemical fractionation (Table 5), charge balance (Table 6), fd and khyd (Table 7, model X), semi-continuous yields (sec. 3.3) | FW: C 48.8, H 7.2, N 3.3, S 0.10, O 33.1 % TS; ash 7.5 % TS; VS 274.4 g/kg. GW: C 34.7, H 4.5, N 2.0, S 0.03, O 27.2 % TS; ash 31.6 % TS; VS 274.6 g/kg. % VS carbohydrate/protein/lipid/VFA: FW 47.8/25.7/23.6/2.9, GW 64.6/20.7/12.8/1.9. fd: FW 0.747, GW 0.300; khyd: FW 1.09, GW 0.682 1/d. Measured semi-continuous yield: FW 0.449, GW 0.175 L CH4/g VS added |
| Orangun, A., Kaur, H., Kommalapati, R.R. (2021). Energies 14:1952, [doi:10.3390/en14071952](https://doi.org/10.3390/en14071952) (CC BY) | second food-waste elemental set (Table 1) | C 47.0, H 7.3, N 2.7, O 42.9, S 0.2 % |
| Brown, A.E. et al. (2020). Biomass and Bioenergy 138:105570, open copy <https://eprints.whiterose.ac.uk/id/eprint/160532/> (CC BY) | second grass set: fresh road-verge grass mean (Table 3) | C 41.1, H 5.4, N 2.1, S 0.2, O 33.4 % db |
| FNR (2010). *Guide to Biogas: From production to use*, 5th ed., Table 2.3, open copy <https://www.urbanbiogas.eu/images/pdf/Other%20Publications/guide_biogas_engl_2012.pdf> | engine B gas yields and CH4 shares | protein 700 L/kg, 71 %; fat 1,250 L/kg, 68 %; carbohydrate 790 L/kg, 50 % |
| Vögeli, Y., Lohri, C., Kassenga, G., Baier, U., Zurbrügg, C. (2009). Sardinia 2009 symposium, ARTI compact plant at Ardhi University, Dar es Salaam, open copy <https://www.eawag.ch/fileadmin/Domain1/Abteilungen/sandec/publikationen/SWM/Anaerobic_Digestion/Voegeli_2009.pdf> | temperature range for a nearby Tanzanian plant (proxy for Kimbiji, which is on the coast south of Dar es Salaam) and a second Tanzanian CH4 measurement | reactor 28.8 °C (30.9 °C in phase 3); design HRT 42.5 d; CH4 56.8 % (food waste), 66.4 % (market waste). The paper prints specific gas production as "264.4 Nm3/kg" and "42.7 Nm3/kg", which cannot be right as written, so those are not used |

No leaf-specific composition was used: the "grasses/leaves" share is
represented by mixed UK garden waste (Poggio GW) and road-verge grass
(Brown 2020). This is a known gap.
