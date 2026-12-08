# How Much Would It Cost to Recreate OpenStreetMap?

This analysis estimates the cost of building a global geospatial database, buying satellite imagery, developing selected software, and providing five years of maintenance. OpenStreetMap serves as the reference point. The calculations can be reproduced from the published model inputs.

**Author:** Włodzimierz Bartczak · **Report date:** 3 December 2026 · **Price basis:** EUR at constant 2026 prices.

**[Polish source report](raport.md)** · **[English translation](report.md)** · **[Model inputs](data/parameters.json)** · **[Source register](data/sources.csv)** · **[Results CSV in USD](results/summary.csv)**

## Baseline Results

| Scenario | Initial recreation [million EUR] | Five-year maintenance [million EUR] | Total [billion EUR] |
|---|---:|---:|---:|
| Low | 904.56 | 153.01 | **1.058** |
| Reference | 2,389.25 | 754.08 | **3.143** |
| High | 4,426.01 | 1,953.87 | **6.380** |


![Total estimated costs by scenario](figures/en/01-total-costs.png)

These are **cost estimates that depend on the assumptions used**. The scenarios differ in scope and schedule. Functional comparability with OSM would require separate verification. Detailed category counts have not been confirmed by a full Planet PBF audit. Unit rates and some counts remain estimates. [The report shows how the main assumptions affect the estimate](report.md#11-sensitivity-analysis).

## Charts

![Initial recreation and five-year maintenance](figures/en/02-project-stages.png)

![Annual maintenance expenditure](figures/en/03-annual-maintenance.png)

![Satellite imagery acquisition](figures/en/04-satellite-imagery.png)

![Fieldwork cost sensitivity](figures/en/07-fieldwork-sensitivity.png)

Further figures: [dataset growth](figures/en/05-database-growth.png) and [initial data costs by category](figures/en/06-data-categories.png). Each chart is available as both PNG and SVG.

## Repository Structure

```text
.
├── README.md                      # Project overview and model results
├── raport.md                      # Polish source report
├── report.md                      # English translation
├── README.pl.md / README.en.md    # Language-specific introductions
├── data/
│   ├── parameters.json           # Numerical inputs and assumptions
│   ├── sources.csv               # Source register and limitations
│   └── taxonomy.csv              # Primary tags for small infrastructure
├── src/model.py                  # Reproducible cost calculations
├── scripts/
│   ├── build.py                  # Regenerate outputs, charts and reports
│   └── audit_planet.py           # Optional classification audit on Planet PBF
├── results/                      # Generated CSV and JSON results
├── figures/pl/, figures/en/      # Localized PNG and SVG charts
├── report/                       # Markdown source templates
└── tests/                        # Calculation consistency tests
```

## Reproduce the Results

Requires **Python 3.11+**. Pre-generated outputs are included; these commands regenerate them:

```bash
python -m pip install -r requirements.txt
python scripts/build.py --lang all
python -m unittest discover -s tests -v
```

A full build regenerates `results/results.json`, three CSV files, seven charts in each language in PNG and SVG, both reports, and all three README files. The `--lang pl` and `--lang en` options limit generation of the report, charts, and overview to the specified language. Shared results and the main `README.md` are refreshed on every run. The builder runs offline.

### Audit the Classification of OSM Elements

To check the category counts independently, obtain a date-compatible Planet PBF file and run the optional `pyosmium`-based audit:

```bash
python -m pip install osmium
python scripts/audit_planet.py --pbf /path/to/planet.osm.pbf --out results/planet_audit.json
```

The audit assigns each tagged OSM element to one category under a documented priority rule. **Audited counts are not silently substituted into the baseline model.** After reviewing definitions and overlap, update [`data/parameters.json`](data/parameters.json) explicitly. Counting OSM elements does not by itself resolve the distinction between unique physical objects, constituent geometries, and relations.

## Methodology at a Glance

- Main method: **bottom-up** costs by data category, scenario, and project phase.
- Initial recreation: **4 / 6 / 8 years** respectively, followed by **five years of maintenance**.
- Satellite imagery: purchased for global land areas at differentiated resolutions; refreshes are selective.
- Field verification: **EUR 2.57 per operation**, based on a U.S. Census Bureau project rate adjusted to 2026 prices and converted to euros.
- Completeness and unit-cost parameters: **clearly identified expert assumptions** where empirical values are unavailable.
- The report and charts present results in **EUR at constant 2026 prices**, without forecast inflation or discounting. Results were converted at the ECB rate of USD 1.0894 per euro on 30 November 2026. CSV and JSON files store the model's underlying calculations in USD. [ECB reference rates](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/11/20261130.pdf).
- External reasonableness checks: road mapping and property inventory examples, **not independent validation of the full OSM estimate**.

## AI Assistance and Responsibility

This research and repository were prepared by **Włodzimierz Bartczak with assistance from ChatGPT (OpenAI, GPT-6) and [GLM-5.3](https://www.cloudferro.com/products/managed-genai-services/) through CloudFerro Sherlock**. AI supported research and source discovery, methodology development, drafting and English editing, Python code development, and the preparation of tables and charts. The author remains responsible for source verification, the interpretation of results, and the published content. AI output is not treated as an independent source, and use of these tools does not imply endorsement by OpenAI, Z.ai, or CloudFerro. See [Section 17 of the report](report.md#17-ai-assistance-and-author-responsibility).

## License and Contact

Report, documentation, model data, and charts: **[CC BY 4.0](LICENSE.md)**. Source code: **[MIT](LICENSE-CODE.md)**. Third-party sources retain their respective attribution and publication terms.

**Author:** Włodzimierz Bartczak · **Contact:** wlodzimierz.bartczak@openstreetmap.pl
