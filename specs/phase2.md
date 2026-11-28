# Phase 2 — Historical Data Feasibility

**Status:** Developmental investigation complete.

**Associated notebooks:** 09–11.

---

## 1. Objectives

Phase 2 investigates whether the preliminary financial
extraction procedure produces a historically adequate
candidate sample.

The objectives are to:

- Expand the historical reporting universe.
- Evaluate candidate industry coverage.
- Investigate longitudinal sample adequacy.
- Assess revenue expansion and contraction support.
- Investigate reporting-induced selection.
- Examine extreme financial growth observations.
- Investigate overlapping financial disclosures.
- Provisionally select the primary industry.
- Establish a candidate frame for accounting validation.

Industry selection must not depend on estimated cost-stickiness
coefficients, statistical significance, desirable curvature,
or final test-set performance.

---

## 2. Target Population

### 2.1 Historical Reporting Universe

The intended population consists of U.S.-incorporated companies
within the selected industry that historically reported annual
financial statements through Form 10-K.

Historical exchange listing status has not been independently
established for every candidate company.

Consequently, the population should be described as eligible
SEC domestic annual reporting companies rather than all
historically publicly traded companies.

A contemporary ticker list must not be treated as a historical
population.

### 2.2 Domestic Incorporation

The strict developmental procedure used the reported
incorporation-country field to identify U.S.-incorporated
companies.

Missing incorporation information was not automatically
interpreted as domestic incorporation.

The production specification must explicitly document the
treatment of U.S. territories and other jurisdiction codes.

### 2.3 Industry Classification

Industry membership is determined using historical SIC
information associated with the relevant filing.

Contemporary company classifications must not silently
replace historical classifications.

Changes in industry classification must be documented.

### 2.4 Observation Frequency

The primary analysis uses annual financial observations.

Annual observations are preferred because they:

- Simplify financial statement alignment.
- Avoid fourth-quarter reconstruction.
- Reduce seasonal accounting complications.
- Provide comparable annual financial measurements.
- Simplify the initial data engineering process.

Quarterly statistical modeling is outside the primary scope.

### 2.5 Panel Structure

The dataset will be an unbalanced firm-year panel.

Companies will not be required to appear in every fiscal year.

This allows entry and exit over time and avoids unnecessarily
restricting the analysis to surviving companies.

Reporting interruptions, mergers, acquisitions, and changes
in industry classification must be documented.

---

## 3. Candidate Industries

Initial screening included:

| Industry | SIC group |
|---|---|
| Food and related products | 20 |
| Chemicals and allied products | 28 |
| Industrial machinery | 35 |
| Electronic and other electrical equipment | 36 |
| Wholesale durable goods | 50 |
| Selected retail industries | Selected 52–59 groups |

Financial institutions and insurance companies were excluded
from initial screening because of their substantially different
accounting structures.

### 3.1 Industry Selection Criteria

Industry selection considers:

- Historical eligible company count.
- Annual financial observation count.
- Revenue coverage.
- Direct SG&A coverage.
- Joint core-variable coverage.
- Consecutive-period coverage.
- Accounting comparability.
- Distinct-firm adequacy.
- Historical coverage.
- Expansion and contraction support.
- Predictor magnitude overlap.
- Concentration among individual companies.
- Concentration among detailed SIC subgroups.
- Economic relevance.

Optional financial predictor coverage remains a subsequent
production-stage requirement.

### 3.2 Coverage Measures

For industry $g$, fiscal reporting year $t$, and financial
variable $v$, define

$$
C_{gt}^{(v)}
=
\frac{N_{gt}^{(v)}}{N_{gt}^{(\mathrm{eligible})}}.
$$

Joint core-variable coverage is

$$
C_{gt}^{(\mathrm{core})}
=
\frac{N_{gt}^{(\mathrm{core})}}
{N_{gt}^{(\mathrm{eligible})}}.
$$

Consecutive-period coverage is

$$
C_{gt}^{(\mathrm{pair})}
=
\frac{N_{gt}^{(\mathrm{valid\ pairs})}}
{N_{gt}^{(\mathrm{eligible})}}.
$$

Coverage denominators must not be conditioned on financial
variable completeness.

Developmental candidate-pair coverage must be distinguished
from formally validated pair coverage.

---

## 4. Historical Sample Period

The original candidate period was 2015–2025.

The historical feasibility investigation was restricted to
reporting periods ending during 2015–2023.

The proposed temporal division is:

| Dataset | Reporting period-end years |
|---|---|
| Training | 2015–2021 |
| Validation | 2022–2023 |
| Final testing | 2024–2025 |

These boundaries remain subject to final production validation.

The SEC fiscal-year designation may differ from the calendar
year containing the actual fiscal period end.

The production dataset must retain both quantities and
explicitly define the year variable used for temporal splits.

Filing dates must also be retained because financial
information becomes publicly available after the corresponding
fiscal reporting period.

Final test outcomes must not guide industry selection,
financial concept selection, or extraction-rule development.

---

## 5. Notebook 09 — Historical Feasibility

File:

`code/notebooks/09_historical_feasibility.ipynb`

### 5.1 Procedures

The initial historical investigation used selected SEC
dataset releases:

- 2017 Q1.
- 2019 Q1.
- 2021 Q1.
- 2023 Q1.

The investigation applied the strict developmental revenue
and direct SG&A extraction rules established during Phase 1.

The purpose was to determine whether the pilot findings
persisted across multiple reporting environments.

### 5.2 Results

| Quantity | Count |
|---|---:|
| Eligible candidate-industry filings | 4,065 |
| Strict candidate pairs | 1,560 |

Selected industry results:

| SIC | Candidate pairs | Distinct firms | Expansion | Contraction |
|---|---:|---:|---:|---:|
| 35 | 225 | 73 | 135 | 90 |
| 36 | 284 | 107 | 182 | 102 |

SIC 28 produced 577 candidate pairs across 255 distinct firms.

However, SIC 28 contained substantial pharmaceutical-industry
concentration and a large proportion of extreme revenue-growth
observations.

The 2023 Q1 candidate counts were reproduced across all
13 screened industry groups.

### 5.3 Conclusion

Historical sample availability appeared promising.

The selected-release investigation was insufficient to
establish complete development-period coverage.

A broader acquisition and screening procedure was required.

---

## 6. Notebook 10 — Expanded Historical Feasibility

File:

`code/notebooks/10_expanded_historical_feasibility.ipynb`

### 6.1 Acquisition Scope

The expanded investigation processed 40 quarterly SEC
Financial Statement Data Set releases spanning:

- 2015 Q1 through 2024 Q4.

The candidate observation window was restricted to annual
reporting periods ending during 2015–2023.

All 40 releases were successfully processed.

The release window does not guarantee that every eligible
late-filed historical annual report has been captured.

Production acquisition completeness must be assessed separately.

### 6.2 Historical Candidate Results

| Quantity | Count |
|---|---:|
| Strict candidate pairs before duplicate-period exclusion | 5,104 |
| Candidate pairs after duplicate-period exclusion | 5,102 |

The investigation reproduced the pilot candidate counts
across all 13 screened industry groups.

### 6.3 Longitudinal Coverage

| SIC | Firms | Candidate pairs | Repeat firms | Adjacent pairs |
|---|---:|---:|---:|---:|
| 20 | 68 | 323 | 59 | 252 |
| 28 | 348 | 1,564 | 285 | 1,189 |
| 35 | 120 | 711 | 102 | 577 |
| 36 | 216 | 1,238 | 195 | 1,000 |
| 50 | 59 | 347 | 54 | 281 |
| 52 | 10 | 69 | 10 | 59 |
| 53 | 19 | 97 | 19 | 77 |
| 54 | 7 | 31 | 7 | 24 |
| 55 | 25 | 143 | 21 | 117 |
| 56 | 34 | 180 | 28 | 146 |
| 57 | 16 | 85 | 15 | 68 |
| 58 | 16 | 79 | 13 | 62 |
| 59 | 64 | 235 | 50 | 165 |

All 13 industry groups contained candidate observations
across all nine development-period years.

These counts remain developmental and depend on preliminary
financial extraction and reporting-period rules.

### 6.4 Adjacent Filing Reconciliation

For consecutive observed filings, the prior-period comparative
value in the later filing was compared with the corresponding
current-period value in the earlier filing.

For revenue, define

$$
\Delta_{it}^{(R)}
=
\frac{
R_{i,t-1}^{(t)}
-
R_{i,t-1}^{(t-1)}
}{
R_{i,t-1}^{(t-1)}
}.
$$

Here:

- $R_{i,t-1}^{(t)}$ is the comparative prior-period revenue
  reported in the current filing.
- $R_{i,t-1}^{(t-1)}$ is the current-period revenue reported
  in the preceding filing.

An analogous discrepancy is defined for SG&A.

The median discrepancy was zero across screened industry
groups.

However, substantial individual discrepancies were observed.

Selected ranges:

| SIC | Revenue discrepancy minimum | Revenue discrepancy maximum | SG&A discrepancy minimum | SG&A discrepancy maximum |
|---|---:|---:|---:|---:|
| 35 | -0.753 | 0.348 | -0.613 | 3.069 |
| 36 | -0.995 | 67.780 | -0.851 | 1.040 |

Potential explanations include:

- Restatements.
- Changes in accounting presentation.
- Changes in reporting entities.
- Acquisitions and divestitures.
- Incorrect financial concept selection.
- Incorrect reporting-period matching.

A discrepancy does not independently establish which
reported value is correct.

### 6.5 Extreme Growth Observations

The historical investigation identified observations with
very small prior-period financial quantities.

For example, one SIC 36 candidate reported revenue increasing
from approximately $38,162 to $27.52 million.

Its candidate log revenue growth exceeded 6.5.

Such observations may represent genuine business changes,
small-base effects, reporting-entity changes, or extraction
problems.

They must not be automatically removed solely because they
are statistically influential.

### 6.6 Persisted Developmental Outputs

Intermediate outputs include:

- `expanded_historical_filing_audit.parquet`
- `expanded_historical_candidate_pairs.parquet`
- `expanded_historical_audit_frame.parquet`

Metadata outputs include:

- `expanded_historical_release_log.csv`
- `expanded_historical_manifest.json`
- `expanded_historical_coverage.csv`
- `expanded_historical_repeat_firms.csv`
- `expanded_historical_longitudinal.csv`
- `expanded_historical_quantiles.csv`

These files are developmental artifacts rather than
validated production datasets.

---

## 7. Notebook 11 — Statistical Feasibility

File:

`code/notebooks/11_statistical_feasibility.ipynb`

### 7.1 Objectives

The notebook evaluated whether candidate financial observations
provided a reasonable basis for the intended statistical
learning analysis.

Diagnostics included:

- Historical coverage.
- Annual observation counts.
- Distinct-firm coverage.
- Detailed industry composition.
- Revenue expansion and contraction support.
- Revenue-change magnitude overlap.
- Cost and revenue tail behavior.
- Adjacent filing discrepancies.
- Small-base effects.
- Reporting-induced selection.
- Temporal evaluation feasibility.
- Accounting audit planning.

### 7.2 Diagnostic Risk Flags

The investigation introduced preliminary diagnostic flags:

- Absolute adjacent-filing discrepancy exceeding 10%.
- Absolute log revenue or cost growth exceeding 1.
- Prior-period revenue below $1 million.

These flags were used to identify potentially informative
accounting review cases.

They were not established as automatic exclusion criteria.

The thresholds are diagnostic choices rather than universal
accounting or statistical standards.

### 7.3 Statistical Support

Cost asymmetry requires adequate observations on both sides
of zero revenue growth.

For a magnitude $a>0$, estimation of

$$
A(a)=f'(a)-f'(-a)
$$

requires sufficient local support near both $a$ and $-a$.

A large total sample size does not guarantee that such
support exists.

Support must be evaluated across:

- Revenue-change magnitudes.
- Reporting years.
- Financial characteristics.
- Distinct companies.
- Expansion and contraction regimes.

The final support regions must be established using the
validated development sample.

### 7.4 Selection Concerns

The candidate sample is selected through requirements
involving:

- Domestic incorporation.
- Historical industry classification.
- Direct SG&A disclosure.
- Revenue availability.
- Positive financial quantities.
- Compatible reporting periods.
- Accounting comparability.

These requirements may disproportionately retain particular
types of firms.

The final analysis must distinguish between:

1. The historical eligible reporting universe.
2. The preliminary candidate financial sample.
3. The validated modeling population.

Observed relationships in the third population must not
automatically be generalized to the first.

### 7.5 Audit Frame

The notebook produced:

`data/interim/statistical_feasibility_audit_frame.parquet`

This frame supported the subsequent developmental accounting
audit.

---

## 8. Provisional Industry Selection

### 8.1 Selected Industry

The provisional primary industry is SIC 36:

Electronic and other electrical equipment and components,
except computer equipment.

The selection is based on developmental feasibility rather
than estimated regression results.

### 8.2 Comparison with SIC 35

| Quantity | SIC 35 | SIC 36 |
|---|---:|---:|
| Candidate pairs | 711 | 1,238 |
| Distinct firms | 120 | 216 |
| Repeat firms | 102 | 195 |
| Adjacent candidate pairs | 577 | 1,000 |

SIC 36 provides a larger candidate sample and stronger
longitudinal coverage.

Its economic characteristics remain relevant to resource
adjustment and asymmetric cost behavior.

### 8.3 Selection Limitations

SIC 36 remains heterogeneous at the detailed SIC level.

The two-digit classification does not guarantee identical
financial reporting practices or cost structures.

Production validation must assess:

- Detailed SIC composition.
- Dominant subgroup concentration.
- Changes in industry membership.
- Accounting comparability across subgroups.
- Whether the broad industry definition remains defensible.

The original industry screening did not establish every
quantitative minimum sample requirement in advance.

Consequently, industry selection is developmental and
exploratory rather than a fully prespecified confirmatory
selection procedure.

The final test period was not used to select the industry.

---

## 9. Historical Feasibility Decisions

| Decision | Specification |
|---|---|
| Primary industry | SIC 36, provisional |
| Primary cost measure | Directly reported SG&A |
| Observation frequency | Annual |
| Observation unit | Firm-year |
| Panel structure | Unbalanced |
| Development period | Reporting periods ending 2015–2023 |
| Proposed final test period | Reporting periods ending 2024–2025 |
| SIC 36 candidate observations | 1,238 |
| SIC 36 candidate firms | 216 |

The candidate sample is not the final modeling dataset.

---

## 10. Phase 2 Conclusions

Historical feasibility investigations demonstrated:

- Substantial candidate financial coverage.
- Repeated observations across companies.
- Multiple reporting periods.
- Expansion and contraction observations.
- A defensible provisional industry choice.

Remaining concerns include:

- Accounting scope comparability.
- Reporting-induced selection.
- Historical filing completeness.
- Extreme financial growth.
- Adjacent filing discrepancies.
- Exact fiscal-period identity.
- Optional predictor availability.
- Final temporal evaluation adequacy.

A developmental accounting audit is required before
production extraction.

See [Phase 3](phase3.md).