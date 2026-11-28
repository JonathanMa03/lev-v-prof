# Phase 4 — Production Data Engineering

**Status:** Pending implementation.

**Prerequisites:** Developmental investigations in Phases 1–3.

---

## 1. Objectives

Phase 4 converts the developmental extraction procedures into
a reproducible production data engineering pipeline.

The objectives are to:

- Freeze the primary financial concept definitions.
- Modularize validated developmental extraction logic.
- Construct the historical reporting universe.
- Perform complete development-period extraction.
- Establish exact annual reporting contexts.
- Reconcile extracted financial values.
- Construct the core financial panel.
- Validate optional financial predictors.
- Quantify missingness and sample selection.
- Conduct independent accounting validation.
- Establish final temporal evaluation boundaries.
- Export validated financial datasets and documentation.

Statistical modeling must not begin until the required
production feasibility gates have been satisfied.

---

## 2. Current Production Specification

| Decision | Specification |
|---|---|
| Primary data source | SEC EDGAR |
| Bulk acquisition resource | Financial Statement Data Sets |
| Validation resource | Original Form 10-K filings and XBRL |
| Industry | SIC 36, provisional |
| Reporting population | Eligible domestic annual reporting companies |
| Observation frequency | Annual |
| Observation unit | Firm-year |
| Primary cost measure | Directly reported SG&A |
| Primary predictor | Annual log revenue change |
| Primary response | Annual log SG&A change |
| Panel structure | Unbalanced |
| Development period | Reporting periods ending 2015–2023 |
| Proposed final test period | Reporting periods ending 2024–2025 |
| Data engineering language | Python |
| Statistical modeling language | R |

The developmental SIC 36 sample contains 1,238 candidate
observations across 216 distinct firms.

These counts are reference values rather than required
production sample sizes.

Production extraction may retain fewer observations or
recover previously excluded valid observations.

---

## 3. Production Pipeline Organization

The production pipeline should separate the following
responsibilities:

1. SEC acquisition and caching.
2. Historical reporting-universe construction.
3. Financial concept screening.
4. Original filing retrieval.
5. XBRL context parsing.
6. Financial fact reconciliation.
7. Accounting validation.
8. Panel construction.
9. Feature construction.
10. Audit sampling and review.
11. Dataset export.

Candidate module names include:

- `sec_download.py`
- `industry_screening.py`
- `financial_extraction.py`
- `financial_validation.py`
- `panel_construction.py`

Additional modules may be introduced where they provide
clear separation of responsibilities.

The existing developmental notebooks must remain available.

Production logic must not depend on manually executing
every historical diagnostic notebook.

The exact module structure will be established during
implementation rather than assumed to already exist.

---

## 4. Acquisition and Reproducibility

### 4.1 Historical Acquisition

Construct the historical reporting universe using SEC
Financial Statement Data Set releases.

Acquisition must cover the required reporting periods,
including sufficient subsequent filing releases to capture
eligible late-filed annual reports.

The reporting-period window and acquisition-release window
must be distinguished.

Earlier reporting periods may be required to construct
historical financial predictors.

### 4.2 Acquisition Metadata

For each downloaded resource, retain where available:

- Source URL.
- Release identifier.
- Local filename.
- Download timestamp.
- File size.
- File checksum.
- Archive integrity status.
- HTTP response metadata.
- Acquisition status.
- Failure reason.

Cached files must be validated before reuse.

A valid archive structure does not independently establish
that a cached file matches its recorded checksum.

### 4.3 SEC Access Requirements

Automated requests must:

- Include an identifying User-Agent.
- Respect SEC access policies.
- Apply request throttling.
- Implement retry and backoff.
- Cache original filing documents.
- Avoid repeated unnecessary requests.
- Record retrieval failures.

Raw downloaded resources must remain unchanged.

### 4.4 Historical Data Versions

Historical SEC bulk datasets may be reprocessed.

The production manifest must identify the actual archive
versions used.

Historical archive contents must not be represented as
point-in-time snapshots without supporting evidence.

Original filing accessions and filing dates remain essential
for temporal information-availability assessment.

---

## 5. Historical Reporting Universe

### 5.1 Eligibility

The strict primary universe requires:

- Valid CIK.
- Valid filing accession.
- Original Form 10-K.
- Eligible incorporation jurisdiction.
- Annual fiscal reporting.
- Valid filing date.
- Valid reporting-period information.
- Eligible historical SIC classification.

Amended filings must not automatically replace original
annual filings.

The treatment of missing incorporation information,
territorial jurisdictions, multiple registrants, and
industry changes must be explicitly documented.

### 5.2 Universe Preservation

The reporting universe must be retained independently of
financial variable availability.

This permits calculation of:

- Revenue coverage.
- SG&A coverage.
- Joint core-variable coverage.
- Consecutive-period coverage.
- Original filing retrieval coverage.
- Technical reconciliation coverage.
- Accounting acceptance coverage.

Missing core variables must not cause a filing to disappear
from the historical coverage denominator.

### 5.3 Duplicate Firm-Period Observations

Potential duplicate observations must be identified using
company identifiers and reporting-period information.

Duplicate resolution must follow a documented filing-version
policy.

Unresolved duplicates must be excluded from the strict
modeling sample with recorded reasons.

---

## 6. Primary Financial Variables

### 6.1 Revenue

Revenue is the observable proxy for business activity.

Candidate standard US GAAP total-revenue tags include:

- `RevenueFromContractWithCustomerExcludingAssessedTax`
- `RevenueFromContractWithCustomerIncludingAssessedTax`
- `Revenues`
- `SalesRevenueNet`

These tags must not be assumed to be interchangeable in
every filing.

Financial concept selection must establish:

- Total revenue scope.
- Consolidated reporting scope.
- Compatible accounting presentation.
- Consistent current and prior-period definitions.
- Compatible reporting units.
- Valid annual reporting periods.

Conflicting candidate total-revenue values must not be
resolved through an arbitrary tag-priority rule.

Component revenue concepts must not automatically substitute
for total revenue.

### 6.2 SG&A

The primary cost measure is directly reported selling,
general, and administrative expenses:

$$
C_{it}=\mathrm{SG\&A}_{it}.
$$

The primary standard financial concept is:

`SellingGeneralAndAdministrativeExpense`

The strict primary procedure does not automatically
reconstruct SG&A from separate selling, marketing, general,
or administrative expense components.

The developmental investigations did not establish sufficient
evidence for a generalizable component reconstruction rule.

### 6.3 Alternative Cost Measures

Potential alternative cost concepts include:

- Cost of goods and services sold.
- Cost of revenue.
- Consistently defined total operating costs.
- Research and development expenses.

These represent different economic quantities.

They must not be substituted for SG&A without explicitly
redefining the response and validating the alternative
accounting concept.

### 6.4 Core Financial Quantities

Each candidate observation requires:

$$
R_{it}>0,
\qquad
R_{i,t-1}>0,
$$

and

$$
C_{it}>0,
\qquad
C_{i,t-1}>0.
$$

The four financial quantities must be retained individually
alongside the derived growth variables.

---

## 7. Financial Fact Extraction

### 7.1 Preliminary Bulk Screening

The developmental procedure used candidate filters involving:

- Standard US GAAP taxonomy.
- USD reporting units.
- Four-quarter reporting duration.
- Absence of identified segment information.
- Absence of identified co-registrant information.
- Finite numerical values.
- Appropriate income-statement presentation.

These filters provide candidate evidence.

They do not independently establish exact reporting-period
identity or accounting comparability.

The production procedure must evaluate whether preliminary
filters incorrectly exclude otherwise valid observations.

### 7.2 Original Filing Contexts

Original XBRL contexts must establish where applicable:

- Reporting entity identifier.
- Financial concept.
- Taxonomy namespace.
- Context identifier.
- Exact reporting-period start.
- Exact reporting-period end.
- Reporting duration.
- Dimensional information.
- Unit of measurement.
- Raw reported numerical value.
- Reported numerical precision.

Namespace and unit handling should use their semantic
identities rather than relying exclusively on particular
XML prefix spellings.

### 7.3 Current Fiscal-Period Anchor

Use the original filing's declared document period end
where it can be reliably established.

The original reporting context is preferred over a bulk
reporting-date proxy when determining exact fiscal-period
identity.

A missing or ambiguous document anchor must be recorded.

No observation should be accepted through an undocumented
date-tolerance fallback.

### 7.4 Joint Annual Context Selection

Revenue and SG&A must refer to identical reporting periods.

Let

$$
(s_{it}^{R},e_{it}^{R})
$$

represent the revenue reporting interval, and let

$$
(s_{it}^{C},e_{it}^{C})
$$

represent the SG&A reporting interval.

The primary procedure requires

$$
s_{it}^{R}=s_{it}^{C},
\qquad
e_{it}^{R}=e_{it}^{C}.
$$

Equivalent requirements apply to the comparative prior period.

For inclusive reporting dates, consecutive annual periods
should satisfy

$$
s_{it}=e_{i,t-1}+1\text{ day}.
$$

Alternative fiscal reporting structures require explicit
validation rather than automatic acceptance.

### 7.5 Annual Duration

The developmental investigations used a preliminary annual
duration screen of approximately 350–380 days.

This interval was intended to accommodate ordinary annual
and 52/53-week reporting periods.

It is a screening rule rather than a complete definition
of annual accounting comparability.

The production procedure must:

- Retain exact reporting durations.
- Identify irregular fiscal years.
- Investigate fiscal-year transitions.
- Distinguish annual reporting from partial-year reporting.
- Document exclusions caused by duration requirements.

### 7.6 Context Selection Independence

Reporting-context selection must occur before numerical
reconciliation.

A context must not be selected solely because its reported
amount matches the expected bulk financial value.

This requirement reduces the risk of accepting a financial
fact belonging to an incorrect reporting period.

---

## 8. Numerical Reconciliation

### 8.1 Precision-Aware Matching

For reported value $v$ and XBRL decimals attribute $d$,
define the rounding interval

$$
I(v,d)
=
\left[
v-\frac{1}{2}10^{-d},
v+\frac{1}{2}10^{-d}
\right].
$$

Exact reported precision is handled separately.

Duplicate facts may be considered compatible when they
represent the same relevant reporting context and their
reported numerical precision supports reconciliation.

### 8.2 Duplicate Facts

The pipeline must distinguish:

- Exact duplicate financial facts.
- Precision-compatible duplicate facts.
- Conflicting numerical facts.
- Conflicting reporting contexts.
- Different financial concepts.
- Different reporting entities.

Conflicting facts must not be averaged.

The production procedure must retain the numerical
reconciliation evidence and selected source fact.

### 8.3 Unresolved Cases

Financial observations must remain unresolved when:

- Required contexts cannot be established.
- Reporting entities are ambiguous.
- Financial units are incompatible.
- Financial concepts conflict.
- Numerical precision cannot reconcile reported values.
- Original filing evidence is unavailable.

Unresolved observations must not be forced into the
modeling dataset.

---

## 9. Filing-Version and Restatement Policy

### 9.1 Primary Growth Construction

The primary growth observation uses current and comparative
prior-period financial quantities reported within the same
original annual filing.

Define

$$
X_{it}
=
\log R_{it}^{(t)}
-
\log R_{i,t-1}^{(t)},
$$

and

$$
Y_{it}
=
\log C_{it}^{(t)}
-
\log C_{i,t-1}^{(t)}.
$$

The superscript $(t)$ denotes values obtained from the
original annual filing associated with period $t$.

This approach prioritizes consistency of accounting
presentation within the current filing.

### 9.2 Comparative Values

Comparative prior-period values may incorporate:

- Restatements.
- Reclassifications.
- Changes in reporting presentation.
- Changes in reporting scope.

These comparative values must not silently replace
historically available prior-year information used in
lagged predictors.

### 9.3 Historical Predictors

Historical predictors must use financial information
available at their designated reference dates.

A prior-period comparative amount appearing in a later
filing must not be treated as information available before
that later filing was published.

### 9.4 Adjacent Filing Discrepancies

For overlapping annual financial quantities, retain
discrepancies between:

- Comparative values in the current filing.
- Originally reported values in the preceding filing.

Material discrepancies require investigation.

A discrepancy is a diagnostic signal rather than an
automatic determination of accounting error.

---

## 10. Derived Core Variables

The primary predictor is

$$
X_{it}
=
\log\left(\frac{R_{it}}{R_{i,t-1}}\right).
$$

The primary response is

$$
Y_{it}
=
\log\left(\frac{C_{it}}{C_{i,t-1}}\right).
$$

For relatively small changes,

$$
\log\left(\frac{C_{it}}{C_{i,t-1}}\right)
\approx
\frac{C_{it}-C_{i,t-1}}{C_{i,t-1}}.
$$

Log changes provide a scale-comparable representation
of financial growth across companies.

Define the contraction indicator

$$
D_{it}=\mathbf{1}(X_{it}<0).
$$

Additional descriptive variables may include:

- Revenue expansion indicator.
- Revenue contraction indicator.
- Absolute revenue growth.
- Absolute cost growth.
- Current SG&A-to-revenue ratio.
- Prior SG&A-to-revenue ratio.
- Current fiscal reporting duration.
- Prior fiscal reporting duration.

Derived variables must remain traceable to the underlying
financial quantities.

---

## 11. Candidate Financial Predictors

Optional predictors must be introduced progressively.

Their availability must not determine whether an otherwise
valid core observation is retained.

### 11.1 Core Financial Characteristics

| Predictor | Proposed definition |
|---|---|
| Firm size | Log prior-period total assets |
| Capital intensity | Prior-period net PP&E / total assets |
| Financial leverage | Prior-period financial debt / total assets |
| Cash holdings | Prior-period cash / total assets |
| Liquidity | Prior-period current assets / current liabilities |
| Inventory intensity | Prior-period inventory / total assets |
| Historical profitability | Prior-period net income / revenue |

Every financial ratio requires explicit accounting concept
definitions and denominator validation.

Financial debt must be distinguished from total liabilities.

Debt components must not be double counted.

Optional financial predictors have not yet undergone
complete accounting feasibility assessment.

Their final inclusion depends on production validation.

### 11.2 Historical Cost Behavior

Historical cost growth is defined as

$$
Y_{i,t-1}
=
\log\left(
\frac{C_{i,t-1}}{C_{i,t-2}}
\right).
$$

Candidate historical features include:

- Previous cost growth.
- Historical average cost growth.
- Historical cost-growth variability.
- Historical SG&A intensity.

### 11.3 Historical Business Conditions

Historical revenue growth is defined as

$$
X_{i,t-1}
=
\log\left(
\frac{R_{i,t-1}}{R_{i,t-2}}
\right).
$$

Candidate features include:

- Previous revenue growth.
- Revenue growth acceleration.
- Consecutive revenue decline indicators.
- Historical average revenue growth.
- Historical revenue-growth variability.

Historical growth observations must be constructed using
consecutive valid reporting periods.

Missing years must not be silently bridged through row shifts.

### 11.4 Rolling Historical Features

For a historical financial variable $V$, define

$$
\overline{V}_{i,t-1}^{(w)}
=
\frac{1}{w}
\sum_{j=1}^{w}V_{i,t-j}.
$$

Historical variability may be represented by

$$
s_{i,t-1}^{(w)}
=
\sqrt{
\frac{1}{w-1}
\sum_{j=1}^{w}
\left(
V_{i,t-j}
-
\overline{V}_{i,t-1}^{(w)}
\right)^2
}.
$$

Candidate windows include two and three annual observations.

Short-window variability estimates may be noisy.

The production dataset must retain the number of valid
historical observations contributing to each feature.

### 11.5 Industry-Relative Features

Potential industry-relative features include:

- Historical industry median revenue growth.
- Relative capital intensity.
- Relative financial leverage.
- Historical industry revenue-growth dispersion.

Peer statistics must use information available at the
relevant reference date.

A company's own observation should be excluded from peer
aggregates where appropriate.

Peer statistics must not incorporate unavailable financial
information or held-out outcomes.

### 11.6 Feature Construction Principles

The project will:

- Begin with a small, interpretable predictor set.
- Use historical financial characteristics where appropriate.
- Avoid algebraically redundant predictors.
- Investigate financial ratio denominators.
- Preserve feature-level missingness.
- Document changes in sample eligibility.
- Evaluate additional features through controlled ablations.

Data-dependent preprocessing belongs within the statistical
training procedure rather than the production extraction
pipeline.

---

## 12. Missing Data and Exclusions

The pipeline must distinguish:

- Explicitly reported zero values.
- Missing financial disclosures.
- Inapplicable accounting concepts.
- Failed acquisition.
- Failed extraction.
- Ambiguous accounting definitions.
- Invalid reporting contexts.
- Invalid financial observations.

Missing financial values must not automatically be
replaced with zero.

Missing core variables and missing optional predictors
must be reported separately.

Every exclusion must retain an explicit reason.

Where multiple exclusion reasons apply, the pipeline should
preserve the individual flags in addition to any primary
attrition category.

---

## 13. Extreme Observations

Extreme financial changes may arise from:

- Genuine business expansion or contraction.
- Small prior-period financial quantities.
- Acquisitions and divestitures.
- Corporate restructuring.
- Accounting reclassification.
- Unusual financial events.
- Extraction errors.

Verified extraction errors must be corrected or excluded
with documented reasons.

Economically valid extreme observations must not be removed
solely because they reduce model performance.

The developmental diagnostic thresholds must not be
converted into automatic production exclusions without
additional justification.

Any trimming, winsorization, transformation, or alternative
loss function must be explicitly documented.

Changing the response through clipping or transformation
may change the statistical estimand.

---

## 14. Data Provenance

Required provenance fields include where applicable:

- CIK.
- Company name.
- Historical SIC code.
- SEC fiscal-year designation.
- Reporting period-end calendar year.
- Exact fiscal-period start.
- Exact fiscal-period end.
- Fiscal reporting duration.
- Filing date.
- Filing acceptance information.
- Filing accession.
- Filing form.
- XBRL financial concept.
- Taxonomy namespace or version.
- Reporting context identifier.
- Reporting entity.
- Reported unit.
- Raw reported numerical value.
- Numerical precision.
- Extraction method.
- Reconciliation status.
- Accounting validation status.
- Exclusion reason.
- Original filing evidence reference.

Derived financial variables must remain traceable to
their underlying financial facts.

---

## 15. Production Regression Tests

Production extraction must include tests addressing the
systematic problems identified during development.

Required test categories include:

- Conflicting revenue concepts.
- Missing direct SG&A.
- Overlapping expense components.
- Duplicate numerical facts.
- Precision-compatible numerical differences.
- Fiscal dates crossing calendar-month boundaries.
- Missing document period-end anchors.
- Incompatible reporting entities.
- Incompatible reporting units.
- Nonconsecutive annual periods.
- Irregular fiscal-year duration.
- Missing or malformed reporting dates.
- Multiple registrants.
- Duplicate firm-period observations.
- Missing versus explicitly zero financial values.
- Failed acquisition and incomplete cached resources.

Tests should include synthetic edge cases and reproducible
examples from developmental filings where appropriate.

Previously unresolved filings must not receive hard-coded
exceptions solely to increase reconciliation rates.

---

## 16. Independent Production Accounting Audit

### 16.1 Audit Population

The audit population must be defined after the production
extraction rules have been frozen and the development-period
candidate dataset has been constructed.

The population manifest must identify:

- Extraction-rule version.
- Included observations.
- Population size.
- Observation identifiers.
- Relevant financial fact provenance.

### 16.2 Fresh Probability Sample

A fresh probability sample must be selected using a
prespecified sampling procedure.

The sample must not be selected according to desirable
financial growth patterns or ease of reconciliation.

Previously inspected developmental cases must be identified.

If those cases are excluded from the fresh sampling frame,
the resulting defect-rate bound applies only to the remaining
frame unless an appropriate combined-population procedure
is established.

The sampling design and intended inference population
must therefore be documented together.

### 16.3 Sample Size

The developmental audit used 150 probability-sample
observations.

The final production audit sample size must be recalculated
using the actual production population size and the
prespecified acceptance criterion.

The finite-population hypergeometric procedure documented
in Phase 3 may be used.

The proposed acceptance requirement is a one-sided 95%
upper defect-rate bound not exceeding 2%.

This threshold must be confirmed before the independent
production audit is evaluated.

### 16.4 Targeted Anomaly Review

A separate targeted review should investigate:

- Extreme growth observations.
- Small prior-period financial quantities.
- Large adjacent-filing discrepancies.
- Unusual fiscal durations.
- Rare financial concept mappings.
- Potential reporting-entity changes.
- Ambiguous accounting presentation.

Targeted observations must not be combined with the
probability sample when estimating a design-based
population defect-rate bound.

### 16.5 False-Exclusion Review

The retained-sample audit cannot establish extraction
recall or historical coverage accuracy.

A separate review of rejected observations should
investigate potentially valid exclusions involving:

- Revenue concept conflicts.
- Missing eligible reporting contexts.
- Fiscal-date proxy mismatches.
- Alternative financial concept mappings.
- Missing presentation information.
- Multiple registrants.
- Missing direct SG&A.

The objective is to identify systematic false exclusions,
not to recover every difficult filing through manual rules.

### 16.6 Accounting Approval Criteria

Each reviewed observation requires evidence concerning:

1. Total consolidated revenue scope.
2. Direct SG&A scope.
3. Consistent reporting entity.
4. Compatible financial units.
5. Correct annual reporting periods.
6. Numerical reconciliation.
7. Accounting classification comparability.

Manual decisions must be recorded as:

- Pass.
- Fail.
- Pending or unresolved.

Approval requires supporting evidence and completion of
all applicable criteria.

### 16.7 Acceptance Policy

Unresolved probability-sample observations count as
nonapproved for conservative acceptance assessment.

The independent audit must not replace unresolved cases
with easier observations.

If the audit identifies a systematic extraction defect,
the production rules must be reconsidered.

A materially revised extraction procedure requires a
new appropriately designed validation assessment.

---

## 17. Statistical Sample Adequacy

After accounting validation, reassess:

- Total valid observations.
- Distinct valid companies.
- Repeat-company coverage.
- Annual observation counts.
- Expansion and contraction counts.
- Revenue-change magnitude overlap.
- Detailed industry composition.
- Firm-level concentration.
- Response-tail behavior.
- Optional predictor completeness.
- Temporal validation adequacy.

Developmental sample counts must not substitute for
production sample adequacy.

The original developmental investigations did not establish
every quantitative minimum sample requirement in advance.

Before production acceptance, explicit minimum requirements
must be established and documented without reference to
final test outcomes.

The requirements should reflect the intended model
complexity, effective sample size, predictor support,
and temporal evaluation design.

If the available data cannot support complex interactions,
the statistical methodology must be simplified.

---

## 18. Temporal Information Availability

Every observation must retain its filing date and
accession identifier.

For temporal evaluation, training observations must have
been publicly available before the applicable model
estimation cutoff.

The production dataset must distinguish:

- Fiscal reporting period.
- Filing date.
- Financial predictor reference date.
- Model estimation cutoff.
- Evaluation period.

Later filings must not silently replace historical
information.

The final temporal split and model updating policy must
be documented before statistical tuning.

The proposed 2024–2025 test period must remain isolated
from development decisions.

Applying frozen extraction and validation rules to test
data is permitted.

Using test outcomes to revise financial definitions,
industry selection, transformations, or model complexity
is not permitted.

---

## 19. Feasibility Gates

| Gate | Requirement | Current developmental status |
|---|---|---|
| G1 | Historical reporting universe is defensible | Provisional |
| G2 | Historical industry classification is reliable | Provisional |
| G3 | Revenue can be consistently extracted | Technically demonstrated |
| G4 | Meaningful direct SG&A measure is available | Provisional |
| G5 | Consecutive annual coverage is adequate | Demonstrated for candidates |
| G6 | Accounting definitions are comparable | Not passed |
| G7 | Log-change variables exhibit usable behavior | Provisional |
| G8 | Sufficient distinct firms are available | Demonstrated for candidates |
| G9 | Expansion and contraction support is adequate | Demonstrated for candidates |
| G10 | Temporal validation periods are adequate | Provisional |
| G11 | Financial observations are traceable | Technically demonstrated |
| G12 | Primary estimand remains defensible | Conditionally defensible |

These statuses must be updated using production evidence.

No gate should be marked as passed solely because its
developmental candidate results were promising.

---

## 20. Go/No-Go Decision

The project should continue with SEC EDGAR only if:

- Financial concept extraction is sufficiently scalable.
- Original filing reconciliation is sufficiently reliable.
- Accounting comparability can be established.
- The independent audit satisfies the accepted quality
  criterion.
- Sample attrition remains defensible.
- Expansion and contraction support remains adequate.
- The intended conditional estimand remains meaningful.
- Manual intervention requirements remain practical.

If these requirements cannot be satisfied, possible
responses include:

- Simplifying the predictor set.
- Simplifying the intended statistical methodology.
- Revising the industry definition using development data.
- Revising the cost measure through a new specification.
- Revising the historical observation window.
- Abandoning the SEC EDGAR application.

Penn World Table production-function analysis remains
a possible alternative.

The project must not proceed with invalid financial
measurements merely to preserve the original proposal.

---

## 21. Expected Production Deliverables

Phase 4 should produce:

1. Reproducible SEC acquisition pipeline.
2. Versioned financial concept definitions.
3. Historical reporting-universe dataset.
4. Financial extraction and reconciliation modules.
5. Core financial candidate panel.
6. Validated modeling panel.
7. Optional financial predictor dataset.
8. Historical coverage and attrition tables.
9. Financial data dictionary.
10. Original filing provenance records.
11. Accounting validation report.
12. Independent audit results.
13. False-exclusion review results.
14. Documented feasibility-gate decisions.
15. Final temporal evaluation specification.
16. Reproducible dataset export procedure.

Exact output filenames and schemas must be documented
during implementation.

---

## 22. Acceptance Checklist

- [ ] Freeze production financial definitions.
- [ ] Establish the production extraction-rule version.
- [ ] Modularize tested Python extraction logic.
- [ ] Implement regression tests.
- [ ] Construct the historical reporting universe.
- [ ] Extract complete development-period financial candidates.
- [ ] Reconcile original reporting contexts.
- [ ] Validate derived log changes.
- [ ] Investigate accounting discrepancies.
- [ ] Validate optional financial predictors.
- [ ] Reassess sample coverage and statistical support.
- [ ] Confirm the independent audit design.
- [ ] Complete the independent accounting audit.
- [ ] Complete targeted anomaly review.
- [ ] Investigate systematic false exclusions.
- [ ] Update all feasibility gates.
- [ ] Make the final EDGAR go/no-go decision.
- [ ] Freeze the final modeling dataset specification.
- [ ] Apply frozen procedures to the held-out period.
- [ ] Export validated datasets and documentation.

Statistical analysis begins only after the relevant
production acceptance requirements have been satisfied.

See [Phase 5](phase5.md).