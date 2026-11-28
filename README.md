# Beyond Cost Stickiness

## A Statistical Learning Approach to Corporate Cost Behavior Using SEC EDGAR

- **Author:** [Jonathan Ma](https://jonathanma03.github.io/)
- **Course:** 553.634 — Elements of Statistical Learning
- **Semester:** Fall 2026
- **License:** MIT

A final project combining econometric estimation and statistical learning.

---

## Abstract

Conventional models of corporate cost behavior impose restrictive
assumptions regarding how expenses respond to changes in business
activity. Although asymmetric cost models account for differences
between periods of revenue expansion and contraction, they generally
assume constant cost elasticities within each regime.

This project investigates whether these restrictions adequately
characterize observed corporate cost behavior using historical
financial statements obtained from SEC EDGAR.

The primary analysis examines the conditional relationship between
annual revenue growth and selling, general, and administrative
(SG&A) expense growth within a selected manufacturing industry.

Beginning with conventional symmetric and asymmetric linear
regression, the analysis progressively introduces polynomial basis
expansions, regression splines, penalized estimation, generalized
additive models, and selected financial interactions.

The project emphasizes functional-form estimation, regularization,
model complexity, bias-variance trade-offs, economic interpretation,
and out-of-sample generalization.

The analysis is observational and does not identify causal effects
or structural production cost functions. Predictive evaluation is
used to assess the generalizability of estimated cost-response
relationships rather than to establish advance forecasting ability.

---

## Project Status

**Current stage: Phase 4 — Production Data Engineering**

Developmental investigations have provisionally identified SIC 36
as the primary industry and directly reported SG&A as the primary
cost measure.

Historical feasibility screening identified 1,238 candidate
firm-year observations across 216 distinct companies during
2015–2023.

These observations constitute a developmental candidate sample,
not a formally validated modeling dataset.

Independent accounting validation and final dataset construction
remain outstanding.

---

## Data Source

The primary analysis uses publicly available financial information
from the U.S. Securities and Exchange Commission's Electronic Data
Gathering, Analysis, and Retrieval system (SEC EDGAR).

Primary resources:

- [SEC EDGAR](https://www.sec.gov/edgar)
- [Financial Statement Data Sets](https://www.sec.gov/data-research/sec-markets-data/financial-statement-data-sets)
- [SEC EDGAR API Documentation](https://www.sec.gov/edgar/sec-api-documentation)
- [Original SEC Filings](https://www.sec.gov/edgar/search/)

The SEC Financial Statement Data Sets provide the historical
reporting universe and candidate financial facts.

Original Form 10-K filings and their associated XBRL documents
are used to establish reporting contexts, reconcile financial
values, and investigate accounting comparability.

Quarterly SEC dataset releases are acquisition units and should
not be confused with the annual observation frequency used in
the statistical analysis.

No commercial financial database is required.

---

## Research Specifications

Detailed research specifications are maintained separately from
this README.

| Phase | Specification | Status |
|---|---|---|
| 0 | [Research Design](specs/phase0.md) | Established |
| 1 | [Pilot Feasibility](specs/phase1.md) | Developmental investigation complete |
| 2 | [Historical Feasibility](specs/phase2.md) | Developmental investigation complete |
| 3 | [Developmental Accounting Audit](specs/phase3.md) | Technical investigation complete; formal acceptance pending |
| 4 | [Production Data Engineering](specs/phase4.md) | Next stage |
| 5 | [Statistical Analysis](specs/phase5.md) | Pending |
| 6 | [Model Assessment and Reporting](specs/phase6.md) | Pending |

Each specification documents the objectives, procedures,
decisions, limitations, and acceptance requirements associated
with its corresponding phase.

Completed developmental specifications retain the history of
unsuccessful approaches and subsequent corrections.

---

## Computational Framework

### Python

Python is used exclusively for data engineering, including:

- SEC data acquisition.
- Historical reporting-universe construction.
- XBRL extraction.
- Financial concept mapping.
- Accounting validation.
- Fiscal-period alignment.
- Financial panel construction.
- Feature construction.
- Data provenance.
- Dataset export.

### R

R is used for statistical analysis, including:

- Exploratory data analysis.
- Statistical visualization.
- Linear regression.
- Polynomial regression.
- Regression splines.
- Penalized estimation.
- Generalized additive models.
- Cross-validation.
- Statistical inference.
- Sensitivity analysis.

Accounting corrections must be implemented in Python rather
than silently introduced during statistical modeling in R.

---

## Repository Organization

The following represents the intended repository organization.
Production modules and statistical analysis files will be added
as their corresponding phases are implemented.

    .
    |-- README.md
    |-- LICENSE
    |-- requirements.txt
    |-- .gitignore
    |
    |-- specs/
    |   |-- phase0.md
    |   |-- phase1.md
    |   |-- phase2.md
    |   |-- phase3.md
    |   |-- phase4.md
    |   |-- phase5.md
    |   |-- phase6.md
    |
    |-- code/
    |   |-- pipeline/
    |   |-- notebooks/
    |
    |-- data/
    |   |-- raw/
    |   |-- interim/
    |   |-- processed/
    |   |-- metadata/
    |
    |-- results/
    |   |-- figures/
    |   |-- tables/
    |   |-- models/
    |   |-- diagnostics/
    |
    |-- docs/

### Directory Responsibilities

- `specs/`: Research specifications and phase-specific decisions.
- `code/pipeline/`: Reusable data engineering and analysis modules.
- `code/notebooks/`: Developmental investigations and reproducible
  analysis notebooks.
- `data/raw/`: Unmodified downloaded financial resources.
- `data/interim/`: Intermediate extraction and validation outputs.
- `data/processed/`: Validated modeling datasets.
- `data/metadata/`: Provenance, manifests, audit results, and
  exclusion records.
- `results/`: Statistical results and visualizations.
- `docs/`: Supporting documentation and final reports.

---

## Environment Setup

### Python Requirements

The Python environment uses the dependencies listed in
`requirements.txt`.

Core dependencies include:

- numpy
- pandas
- requests
- pyarrow
- tqdm
- python-dotenv
- jupyter
- ipykernel

Create and activate a virtual environment:
```bash
    python -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
```

Register the Jupyter kernel:
```bash
    python -m ipykernel install --user \
        --name corporate-cost-behavior \
        --display-name "Python (Corporate Cost Behavior)"
```

### R Requirements

Candidate R packages include:

- tidyverse
- arrow
- splines
- mgcv
- broom
- tidymodels
- patchwork
- scales
- knitr
- rmarkdown
- here

The final R dependency specification will be established during
Phase 5.

Package versions and session information must be recorded for
the final analysis.

---

## SEC Access Configuration

Automated SEC requests require an identifying User-Agent.

Create a `.env` file in the repository root containing:
```bash
    SEC_USER_AGENT="Deez Nuts your_email@example.com"
```

The `.env` file must not be committed to version control.

Automated acquisition must:

- Comply with SEC automated access policies.
- Respect applicable request-rate limits.
- Implement retry and backoff behavior.
- Cache downloaded resources.
- Avoid unnecessary repeated requests.
- Preserve original downloaded files.
- Record acquisition failures.

---

## Reproducibility

The project separates developmental investigations from
production data engineering.

Notebooks 01–14 document the developmental feasibility and
accounting investigations.

These notebooks are retained as a historical research record.
They should not be treated as a finalized production pipeline.

The production pipeline will be implemented during Phase 4.

Reproducibility requirements include:

- Recorded software dependencies.
- Fixed random seeds for randomized procedures.
- Versioned financial extraction rules.
- Download manifests and file checksums.
- Preserved filing accession identifiers.
- Documented financial concept mappings.
- Explicit inclusion and exclusion criteria.
- Recorded accounting validation results.
- Traceable derived financial variables.
- Isolated development and final test periods.

Large downloaded datasets and intermediate financial files
should not be committed directly to version control.

---

## Research Limitations

The project is subject to limitations involving:

- Incomplete financial disclosures.
- Inconsistent XBRL tagging.
- Accounting reclassifications.
- Changes in reporting entities.
- Historical industry classification.
- Selection induced by reporting requirements.
- Within-firm dependence.
- Common economic shocks.
- Endogeneity between revenue and costs.
- Temporal distribution shifts.

Detailed limitations and mitigation procedures are documented
in the corresponding phase specifications.

---

## License

Project source code is distributed under the MIT License.

See [LICENSE](LICENSE) for the full license text.

The MIT License applies to the project's original source code
and does not alter the rights or applicable terms associated
with externally obtained financial data.

---

## References

Anderson, M. C., Banker, R. D., & Janakiraman, S. N. (2003).
Are selling, general, and administrative costs "sticky"?
Journal of Accounting Research, 41(1), 47–63.

Banker, R. D., & Byzalov, D. (2014).
Asymmetric cost behavior.
Journal of Management Accounting Research, 26(2), 43–79.

Hastie, T., Tibshirani, R., & Friedman, J. (2009).
The Elements of Statistical Learning: Data Mining, Inference,
and Prediction (2nd ed.). Springer.