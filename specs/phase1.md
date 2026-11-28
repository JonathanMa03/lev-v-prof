# Phase 1 — Pilot Data Feasibility

**Status:** Developmental investigation complete.

**Associated notebooks:** 01–08.

---

## 1. Objectives

The objectives of Phase 1 were to:

- Investigate SEC bulk financial datasets.
- Establish a reproducible acquisition procedure.
- Inspect available financial data schemas.
- Construct a preliminary historical reporting universe.
- Investigate historical industry classifications.
- Evaluate revenue and cost concept availability.
- Investigate accounting comparability.
- Establish preliminary consecutive-period extraction rules.
- Reconcile candidate financial facts with original filings.
- Identify obstacles to scalable financial data extraction.

Phase 1 was intended to establish technical feasibility rather
than produce a validated modeling dataset.

---

## 2. Data Acquisition

### 2.1 Selected Data Source

The SEC Financial Statement Data Sets were selected as the
primary bulk acquisition resource.

Compared with individual company-level API requests, the bulk
datasets provide a more practical starting point for historical
population construction and industry-wide financial screening.

Original Form 10-K filings supplement the bulk datasets when
exact reporting contexts and accounting definitions must be
established.

The initial pilot used the 2023 Q1 dataset release.

Source:

https://www.sec.gov/files/dera/data/financial-statement-data-sets/2023q1.zip

This release was selected from the development period and
contains a substantial number of annual financial filings.

Quarterly dataset releases represent filing collections rather
than quarterly financial observation periods.

### 2.2 Acquisition Requirements

The acquisition procedure must:

- Include an identifying User-Agent.
- Respect SEC automated access requirements.
- Throttle automated requests.
- Implement retry and backoff behavior.
- Cache downloaded archives.
- Validate archive integrity.
- Record acquisition metadata.
- Preserve original downloaded files.

The pilot acquisition procedure successfully downloaded and
validated the 2023 Q1 archive.

### 2.3 Pilot Archive Metadata

| Attribute | Value |
|---|---|
| Release | 2023 Q1 |
| Archive size | Approximately 108.69 MiB |
| Archive integrity | Passed |
| Required tables | Present |

The archive contains the following principal tables:

- `sub.txt`
- `num.txt`
- `tag.txt`
- `pre.txt`

Historical SEC archives may be reprocessed after their original
release dates.

Consequently, a downloaded historical archive must not
automatically be described as an immutable point-in-time
snapshot of information available during that quarter.

---

## 3. Financial Statement Data Schema

### 3.1 Submission Table

The submission table provides filing-level information.

Important fields include:

| Field | Description |
|---|---|
| adsh | Filing accession identifier |
| cik | Central Index Key |
| name | Registrant name |
| sic | Standard Industrial Classification |
| countryinc | Country of incorporation |
| form | Filing form |
| period | Reporting period-end proxy |
| fy | Fiscal-year designation |
| fp | Fiscal-period designation |
| filed | Filing date |
| accepted | Filing acceptance information |
| nciks | Number of associated registrants |
| aciks | Additional registrant identifiers |

The submission table is used to construct the preliminary
historical reporting universe.

### 3.2 Numerical Table

The numerical table contains reported financial facts.

Important fields include:

| Field | Description |
|---|---|
| adsh | Filing accession identifier |
| tag | Financial concept |
| version | Taxonomy version |
| ddate | Financial reporting date proxy |
| qtrs | Reporting duration in quarters |
| uom | Unit of measurement |
| segments | Segment-related information |
| coreg | Co-registrant information |
| value | Reported numerical value |
| footnote | Associated footnote information |

The numerical table provides candidate financial values.

It does not independently establish exact fiscal reporting
periods or complete accounting comparability.

### 3.3 Tag Table

The tag table provides financial concept metadata.

Relevant fields include:

- Financial concept.
- Taxonomy version.
- Custom-tag indicator.
- Abstract-concept indicator.
- Data type.
- Period type.
- Standard label.
- Documentation.

### 3.4 Presentation Table

The presentation table provides information concerning the
presentation of financial concepts within filings.

Relevant fields include:

- Filing accession.
- Report identifier.
- Statement type.
- Financial concept.
- Presentation label.
- Presentation ordering.
- Negation indicator.

Income-statement presentation is useful screening evidence.

However, it does not independently establish that a financial
concept represents consolidated total revenue or directly
comparable SG&A expenses.

---

## 4. Notebook 01 — Data Feasibility

File:

`code/notebooks/01_data_feasibility.ipynb`

### 4.1 Procedures

The notebook established:

- Repository-root discovery.
- Local directory configuration.
- SEC request configuration.
- Archive acquisition.
- Archive integrity validation.
- Financial table inspection.
- Submission identifier validation.
- Preliminary historical eligibility.
- SIC coverage assessment.
- Duplicate firm-period diagnostics.

### 4.2 Preliminary Eligibility

The initial reporting universe prioritized:

- Original Form 10-K filings.
- U.S. incorporation.
- Annual fiscal reporting.
- Valid filing identifiers.
- Valid company identifiers.
- Valid reporting and filing dates.

Amended filings were not automatically substituted for
original annual filings.

### 4.3 Pilot Results

| Screening stage | Count |
|---|---:|
| Total submissions | 6,754 |
| Original Form 10-K filings | 4,653 |
| U.S.-incorporated original Form 10-K filings | 3,964 |
| Eligible filings with valid SIC formatting | 3,917 |
| Eligible filings missing SIC | 47 |

Among original Form 10-K filings, 395 lacked incorporation
information.

Missing incorporation metadata was not interpreted as evidence
of either domestic or foreign incorporation.

No duplicate firm-period observations were identified within
the preliminary eligible pilot sample.

### 4.4 Candidate Industries

| SIC group | Eligible pilot filings |
|---|---:|
| 20 | 55 |
| 28 | 687 |
| 35 | 98 |
| 36 | 141 |
| 50 | 42 |
| 52 | 8 |
| 53 | 13 |
| 54 | 6 |
| 55 | 19 |
| 56 | 18 |
| 57 | 10 |
| 58 | 32 |
| 59 | 41 |

These counts describe eligible filings before core financial
variable completeness requirements.

They must not be interpreted as validated modeling observations.

---

## 5. Notebook 02 — Revenue Feasibility

File:

`code/notebooks/02_revenue_feasibility.ipynb`

### 5.1 Revenue Definition

Revenue represents the observable proxy for business activity.

Candidate total-revenue tags included:

- `RevenueFromContractWithCustomerExcludingAssessedTax`
- `RevenueFromContractWithCustomerIncludingAssessedTax`
- `Revenues`
- `SalesRevenueNet`

Component-level revenue concepts included:

- `SalesRevenueGoodsNet`
- `SalesRevenueServicesNet`

Component concepts were investigated separately rather than
automatically substituted for total revenue.

### 5.2 Preliminary Screening Rules

Candidate annual financial facts were screened according to:

- Standard US GAAP taxonomy.
- USD reporting units.
- Four-quarter reporting duration.
- Absence of identified segment information.
- Absence of identified co-registrant information.
- Matching reporting date proxy.
- Finite numerical value.
- Income-statement presentation.

These conditions were treated as preliminary screening rules.

They do not independently prove accounting comparability.

### 5.3 Revenue Conflicts

Different revenue tags within the same filing may represent:

- Total consolidated revenue.
- Revenue components.
- Gross revenue.
- Net revenue.
- Revenue excluding particular taxes.
- Revenue including particular taxes.
- Different accounting presentations.

When candidate total-revenue tags produced conflicting values,
the observation was flagged rather than resolved through an
arbitrary tag-priority rule.

### 5.4 Results

| Revenue status | Count |
|---|---:|
| Positive candidate | 2,680 |
| Missing candidate | 1,037 |
| Conflicting candidates | 179 |
| Explicit zero | 67 |
| Negative candidate | 1 |
| Total | 3,964 |

The results demonstrated substantial revenue availability
but also established that revenue extraction cannot be
reduced to selecting the first available financial tag.

---

## 6. Notebook 03 — Cost Feasibility

File:

`code/notebooks/03_cost_feasibility.ipynb`

### 6.1 Candidate Cost Measures

| Financial concept | Interpretation |
|---|---|
| SellingGeneralAndAdministrativeExpense | Selling and administrative resource costs |
| CostOfGoodsAndServicesSold | Direct production-related costs |
| CostOfRevenue | Costs associated with revenue generation |
| OperatingExpenses | Broader operating expense behavior |
| ResearchAndDevelopmentExpense | Research and development expenditure |

These financial concepts represent different economic responses.

They must not be combined or substituted without explicitly
redefining the statistical response.

### 6.2 Primary Cost Measure

The leading candidate was directly reported selling, general,
and administrative expenses:

$$
C_{it}=\mathrm{SG\&A}_{it}.
$$

SG&A is directly relevant to the established cost-stickiness
literature and may reflect resource commitments that are
costly to adjust.

### 6.3 Pilot Coverage

| Cost concept | Positive candidates |
|---|---:|
| SG&A | 1,194 |
| Cost of goods and services sold | 1,018 |
| Cost of revenue | 627 |
| Operating expenses | 1,731 |
| Research and development | 1,290 |

Direct SG&A coverage was approximately 30.12% of the eligible
pilot reporting universe.

Incomplete SG&A disclosure was identified as a major source
of potential sample selection.

### 6.4 Joint Revenue and SG&A Coverage

| SIC group | Eligible | Positive revenue | Positive SG&A | Joint |
|---|---:|---:|---:|---:|
| 20 | 55 | 49 | 35 | 34 |
| 28 | 687 | 388 | 188 | 170 |
| 35 | 98 | 87 | 61 | 57 |
| 36 | 141 | 133 | 75 | 74 |
| 50 | 42 | 39 | 29 | 28 |
| 52 | 8 | 8 | 7 | 7 |
| 53 | 13 | 10 | 11 | 9 |
| 54 | 6 | 5 | 2 | 2 |
| 55 | 19 | 18 | 17 | 16 |
| 56 | 18 | 17 | 16 | 15 |
| 57 | 10 | 9 | 9 | 8 |
| 58 | 32 | 30 | 6 | 6 |
| 59 | 41 | 36 | 19 | 19 |

Joint current-period coverage does not establish valid
consecutive-period coverage.

---

## 7. Notebook 04 — Financial Comparability

File:

`code/notebooks/04_financial_comparability.ipynb`

### 7.1 Consecutive-Period Construction

Candidate growth observations were constructed using current
and comparative prior-year financial values reported within
the same original annual filing.

The preliminary procedure required:

- The same revenue concept across both periods.
- Direct SG&A across both periods.
- Positive financial quantities.
- Compatible reporting units.
- Candidate annual duration.
- Matching prior-year reporting date proxies.
- Single-registrant status for the stricter candidate sample.

Using comparative values from the same filing may improve
consistency of accounting presentation.

However, comparative values may differ from amounts reported
in the original prior-year filing.

### 7.2 Expense Component Reconstruction

Potential SG&A reconstruction using separate expense
components was investigated.

Candidate combinations included:

- General and administrative expenses plus selling and
  marketing expenses.
- General and administrative expenses plus selling expenses.

The first combination produced 529 positive candidate sums,
including 524 without directly reported SG&A.

Only five observations overlapped with direct SG&A.

The second combination produced 50 positive candidate sums,
including 48 without directly reported SG&A.

Only two observations overlapped with direct SG&A.

The limited overlap and observed discrepancies did not
justify automatic reconstruction.

### 7.3 Decision

The primary analysis will use directly reported SG&A.

Component-based reconstruction remains outside the primary
extraction procedure unless separately validated and explicitly
introduced through a revised specification.

### 7.4 Pilot Consecutive-Pair Results

| Screening stage | Count |
|---|---:|
| Revenue pairs | 2,611 |
| SG&A pairs | 1,187 |
| Joint revenue and SG&A pairs | 1,083 |
| Joint single-registrant pairs | 1,072 |

The strict single-registrant candidate sample represented
approximately 27.04% of the eligible pilot filing universe.

### 7.5 Expansion and Contraction Support

| SIC group | Candidate pairs | Expansion | Contraction |
|---|---:|---:|---:|
| 20 | 34 | 32 | 2 |
| 28 | 162 | 113 | 49 |
| 35 | 56 | 48 | 8 |
| 36 | 74 | 57 | 17 |
| 50 | 25 | 22 | 3 |
| 52 | 7 | 6 | 1 |
| 53 | 9 | 6 | 3 |
| 54 | 2 | 2 | 0 |
| 55 | 15 | 14 | 1 |
| 56 | 15 | 6 | 9 |
| 57 | 8 | 5 | 3 |
| 58 | 6 | 6 | 0 |
| 59 | 18 | 14 | 4 |

A single release cannot establish long-run contraction support.

Historical expansion and contraction coverage must therefore
be assessed using multiple financial periods.

---

## 8. Notebook 05 — Original Filing Validation

File:

`code/notebooks/05_original_filing_validation.ipynb`

### 8.1 Objectives

Original filing validation investigated whether candidate
financial facts extracted from the bulk datasets could be
reconciled with their original XBRL reporting contexts.

The pilot concentrated on SIC 35 and SIC 36.

### 8.2 Review Design

The review included:

- Ten randomly selected direct candidate pairs from SIC 35.
- Ten randomly selected direct candidate pairs from SIC 36.
- Additional purposively selected diagnostic filings.

A total of 35 filings were retrieved.

The review was developmental and was not designed to establish
a formal population-wide accounting defect rate.

### 8.3 Original Context Information

Original XBRL documents were used to investigate:

- Reporting entity.
- Exact reporting-period start.
- Exact reporting-period end.
- Reporting duration.
- Dimensional information.
- Reporting unit.
- Financial concept.
- Numerical value.
- Reported numerical precision.

### 8.4 Results

Among 26 direct candidate pairs, 104 individual financial
facts required reconciliation.

| Reconciliation result | Count |
|---|---:|
| Exact matches | 102 |
| Initially ambiguous | 2 |
| Total | 104 |

All 20 randomly selected direct candidate pairs had exact
numerical matches.

The two ambiguous facts belonged to the same filing and
were investigated in Notebook 06.

---

## 9. Notebook 06 — Accounting Validation

File:

`code/notebooks/06_accounting_validation.ipynb`

### 9.1 Numerical Precision

Financial facts may appear multiple times within an XBRL
document at different reported levels of precision.

A numerical difference does not necessarily establish
an accounting inconsistency.

For a reported numerical value $v$ with XBRL decimals
attribute $d$, the corresponding rounding interval was
represented as

$$
I(v,d)
=
\left[
v-\frac{1}{2}10^{-d},
v+\frac{1}{2}10^{-d}
\right].
$$

Exact precision is treated separately.

This interval provides a precision-aware reconciliation
criterion rather than an arbitrary relative-error tolerance.

### 9.2 Duplicate Financial Facts

The reconciliation procedure required:

- Compatible financial concepts.
- Compatible reporting units.
- Identical relevant reporting contexts.
- An exact numerical anchor.
- Compatibility with the reported precision of duplicate facts.

Duplicate values were not averaged.

### 9.3 Results

| Reconciliation result | Count |
|---|---:|
| Exact matches | 102 |
| Precision-compatible matches | 2 |
| Total compatible facts | 104 |

All 26 direct candidate pairs had aligned annual revenue
and SG&A contexts under the pilot procedure.

### 9.4 Irregular Fiscal Years

The investigation identified financial years containing
different numbers of reporting days.

For example, a 53-week fiscal year may be compared with
a 52-week fiscal year.

Such observations may reflect genuine annual reporting
periods but can introduce mechanical differences in
reported annual financial growth.

Exact fiscal-year duration must therefore be retained.

Duration-based sensitivity analysis is required during
the statistical analysis.

---

## 10. Notebook 07 — Statement Reconciliation

File:

`code/notebooks/07_statement_reconciliation.ipynb`

### 10.1 Objectives

Numerical agreement with original XBRL facts does not
establish that a financial concept represents the intended
economic quantity.

This notebook investigated the presentation of candidate
financial facts within original financial statements.

### 10.2 Procedures

The investigation used:

- Filing summary documents.
- Rendered financial statement reports.
- Financial concept labels.
- Statement headers.
- Reporting units and scale.
- Ordered reporting periods.
- Precision-aware numerical comparisons.

### 10.3 Results

Among 26 direct candidate pairs:

- 22 had compatible single-statement candidate evidence.
- Four required further investigation.

The four unresolved filings were:

- `0000088205-23-000007`
- `0000950170-23-008129`
- `0001493152-23-010336`
- `0001903596-23-000244`

These were unresolved statement-reconciliation cases,
not established financial extraction errors.

Automated statement evidence did not constitute formal
manual accounting approval.

---

## 11. Notebook 08 — Pilot Validation Finalization

File:

`code/notebooks/08_pilot_validation_finalization.ipynb`

### 11.1 Review Criteria

The pilot review framework required assessment of:

- Total revenue scope.
- Direct SG&A scope.
- Consolidated reporting entity.
- Exact annual reporting periods.
- Reporting units and numerical values.
- Classification comparability.
- Supporting original filing evidence.

### 11.2 Approval Policy

An observation could not be approved solely because its
numerical values matched an original XBRL document.

Formal approval required all relevant accounting criteria
to be satisfied and supporting evidence to be documented.

### 11.3 Final Pilot Status

At the conclusion of the developmental pilot:

- 26 direct candidate pairs remained in the review framework.
- No completed manual accounting approvals were established.
- Technical extraction feasibility was demonstrated.
- Population-wide accounting accuracy was not established.

### 11.4 Sample Size Limitation

The pilot was too small to establish a sufficiently precise
accounting defect-rate bound.

For illustration, under independent Bernoulli sampling,
the one-sided 95% upper confidence bound after observing
zero defects in $n$ observations is

$$
p_U=1-0.05^{1/n}.
$$

With only 20 randomly selected observations, even a hypothetical
zero-defect result would imply an upper bound of approximately
13.9%.

This calculation illustrates the limitations of a small audit.

It is not a defect-rate estimate for the actual pilot because
formal accounting reviews were not completed.

A larger historical feasibility investigation and a separately
designed accounting audit were therefore required.

---

## 12. Issues Identified During Phase 1

| Issue | Developmental decision |
|---|---|
| Historical survivorship bias | Construct the universe from historical filings |
| Missing incorporation information | Exclude from strict domestic eligibility and report attrition |
| Missing SIC information | Retain in universe diagnostics but not industry-specific samples |
| Conflicting revenue tags | Flag unresolved conflicts |
| Incomplete SG&A disclosures | Quantify selection and coverage |
| Expense component overlap | Do not automatically reconstruct SG&A |
| Duplicate numerical facts | Use precision-aware reconciliation |
| Multiple registrants | Apply conservative candidate screening |
| Irregular fiscal periods | Retain exact reporting duration |
| Numerical versus accounting agreement | Treat as separate validation requirements |
| Small prior-period financial values | Investigate extreme growth observations |
| Small audit sample | Expand historical feasibility before formal acceptance |

---

## 13. Phase 1 Conclusions

Phase 1 established that:

- SEC bulk financial datasets are technically accessible.
- Historical reporting populations can be constructed.
- Revenue and direct SG&A can be extracted for a substantial
  subset of eligible filings.
- Original filing reconciliation is technically feasible.
- Financial concept selection requires accounting safeguards.
- A single quarterly release is insufficient to establish
  historical sample adequacy.

Phase 1 did not establish:

- A final industry.
- A final modeling population.
- A population-wide accounting accuracy rate.
- A finalized production extraction procedure.
- The validity of optional financial predictors.

The next phase investigates historical feasibility across
multiple annual reporting periods.

See [Phase 2](phase2.md).