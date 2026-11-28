# Phase 3 — Developmental Accounting Audit

**Status:** Technical investigation complete; formal accounting
acceptance outstanding.

**Associated notebooks:** 12–14.

---

## 1. Objectives

Phase 3 investigates the reliability of the developmental
financial extraction procedure using original SEC filings.

The objectives are to:

- Establish a larger accounting review sample.
- Preserve a reproducible probability sample.
- Investigate targeted high-risk observations.
- Reconcile bulk financial facts with original XBRL contexts.
- Identify systematic extraction failures.
- Correct generalizable reporting-context problems.
- Quantify technical reconciliation performance.
- Establish requirements for independent production validation.

Phase 3 does not certify the final modeling dataset.

---

## 2. Distinguishing Validation Objectives

Three separate validation objectives must be distinguished.

### 2.1 Numerical Validation

Determine whether extracted financial values agree with
financial facts reported in the original filing.

### 2.2 Reporting-Context Validation

Determine whether financial facts correspond to:

- The intended reporting entity.
- The intended financial concept.
- Compatible reporting units.
- Complete annual reporting periods.
- Consecutive fiscal periods.
- Identical revenue and cost reporting contexts.

### 2.3 Accounting Validation

Determine whether the financial quantities represent
economically comparable concepts.

For the primary analysis, this requires:

- Total consolidated revenue.
- Directly reported SG&A.
- Comparable accounting classification.
- Consistent reporting scope.
- Appropriate treatment of changes in reporting entities.

Numerical and reporting-context agreement are necessary
but not sufficient for accounting approval.

---

## 3. Notebook 12 — Formal Accounting Audit

File:

`code/notebooks/12_formal_accounting_audit.ipynb`

### 3.1 Candidate Population

The developmental audit frame contained 1,238 candidate
SIC 36 firm-year observations.

These observations were generated using the preliminary
extraction rules established during Phases 1 and 2.

### 3.2 Probability Sample

A simple random sample without replacement of 150 candidate
observations was selected.

The random seed was fixed at 2026.

The sample identifiers were preserved to prevent silent
replacement of difficult or unresolved observations.

### 3.3 Targeted Anomaly Sample

A separate targeted sample investigated observations with:

- Large adjacent-filing discrepancies.
- Extreme financial growth.
- Small prior-period financial quantities.

After deduplication, the targeted sample contained 25
additional observations.

The targeted sample was not included in probability-based
defect-rate inference.

### 3.4 Audit Sample Summary

| Quantity | Count |
|---|---:|
| Candidate population | 1,238 |
| Probability sample | 150 |
| Targeted sample | 25 |
| Total reviewed filings | 175 |
| Distinct firms represented | 113 |

All 175 original filings were successfully retrieved.

Each candidate observation required four financial fact checks:

1. Current-period revenue.
2. Prior-period revenue.
3. Current-period SG&A.
4. Prior-period SG&A.

The complete audit therefore involved 700 financial fact checks.

---

## 4. Accounting Defect-Rate Framework

### 4.1 Audit Population

Let $N$ denote the number of candidate observations in a
fixed finite population.

Let $K$ denote the unknown number of defective observations.

A simple random sample without replacement of size $n$
produces a defect count $D$ satisfying

$$
D\sim\operatorname{Hypergeometric}(N,K,n).
$$

Its probability mass function is

$$
\Pr(D=d\mid N,K,n)
=
\frac{
\binom{K}{d}
\binom{N-K}{n-d}
}{
\binom{N}{n}
}.
$$

The finite-population defect proportion is

$$
p=\frac{K}{N}.
$$

### 4.2 One-Sided Upper Confidence Bound

For an observed defect count $d$, define

$$
K_U
=
\max
\left\{
K:
\Pr_K(D\leq d)\geq\alpha
\right\}.
$$

The corresponding upper confidence bound is

$$
p_U=\frac{K_U}{N}.
$$

The developmental audit used

$$
\alpha=0.05.
$$

The proposed project-specific acceptance criterion was

$$
p_U\leq0.02.
$$

The 2% threshold is a proposed research quality criterion.

It is not an established accounting standard.

### 4.3 Zero-Defect Planning

For a zero-defect sample,

$$
\Pr(D=0)
=
\frac{\binom{N-K}{n}}{\binom{N}{n}}.
$$

For the developmental population of 1,238 observations and
a probability sample of 150 observations, the exact
zero-defect upper bound was approximately 1.777%.

This calculation established that the proposed sample size
could support the desired bound if every sampled observation
were formally approved.

It did not establish that such approval had occurred.

### 4.4 Dependence Considerations

Simple random sampling without replacement from a fixed
finite population supports design-based inference about
that population.

It does not require the financial outcomes of different
firm-year observations to be independently generated.

However, the bound applies to the specified finite
observation population.

It does not automatically establish:

- Firm-level accounting accuracy.
- Accuracy in future reporting periods.
- Accuracy in other industries.
- Accuracy after extraction-rule changes.

### 4.5 Unresolved Observations

For conservative acceptance assessment, observations that
have not been formally approved are treated as nonapproved.

Nonapproval includes both confirmed failures and unresolved
reviews.

The resulting upper bound is a conservative bound on
potential defects rather than an estimate of confirmed
accounting errors.

Unresolved observations must not be replaced with easier
cases.

---

## 5. Initial Audit Results

### 5.1 Numerical Reconciliation

| Financial fact status | Count |
|---|---:|
| Compatible | 644 |
| Missing eligible context | 56 |
| Total | 700 |

The initial financial fact reconciliation rate was

$$
\frac{644}{700}=0.92.
$$

### 5.2 Filing-Level Reconciliation

| Sample | Technical passes | Total |
|---|---:|---:|
| Probability sample | 132 | 150 |
| Targeted sample | 24 | 25 |
| Combined | 156 | 175 |

All 56 unresolved financial facts were classified as
missing eligible reporting contexts.

This classification did not establish that the expected
financial values were absent from the original filings.

### 5.3 Manual Accounting Status

At the conclusion of Notebook 12:

- No observations had received formal accounting approval.
- All 150 probability-sample observations remained nonapproved.
- All 25 targeted observations remained unresolved.

The conservative upper bound was therefore 100%.

This was a consequence of incomplete accounting reviews,
not evidence that every financial observation was defective.

The proposed quantitative acceptance gate was not passed.

---

## 6. Notebook 13 — Context Failure Diagnostics

File:

`code/notebooks/13_context_failure_diagnostics.ipynb`

### 6.1 Objectives

Notebook 13 investigated the 56 missing-context failures
identified in Notebook 12.

The investigation reused cached original filings and
preserved the existing audit sample.

No sample replacement or automatic accounting approval
was permitted.

### 6.2 Diagnostic Procedure

The notebook investigated:

- Original screening conditions.
- Alternative parsing of original XBRL documents.
- Exact numerical values.
- Reporting entities.
- Reporting units.
- Reporting durations.
- Dimensional information.
- Fiscal-period end dates.
- Alternative financial concepts.

A diagnostic date-search window was used to investigate
nearby reporting contexts.

The diagnostic window was not an acceptance rule.

### 6.3 Results

| Diagnostic result | Count |
|---|---:|
| Previously unresolved financial facts | 56 |
| Exact expected numerical values located | 56 |
| Failures attributable to month matching | 52 |
| Remaining unexplained checks | 4 |

### 6.4 Fiscal-Date Matching Problem

The initial reconciliation procedure required the original
XBRL reporting-period end and the SEC bulk reporting-date
proxy to fall within the same calendar month.

This condition was too restrictive.

For 52 unresolved facts, the relevant original reporting
dates differed from the bulk date proxies by approximately
one to three days.

A reporting period ending near a calendar-month boundary
could therefore be incorrectly rejected.

This was identified as a systematic technical problem
rather than 52 independent accounting errors.

### 6.5 Remaining Unresolved Filing

The remaining four checks belonged to:

`0001062993-19-001440`

Exact expected numerical values were located.

However, valid annual reporting-context identity could not
be established using the existing procedure.

Matching numerical amounts alone was insufficient to approve
the observation.

---

## 7. Notebook 14 — Corrected Context Validation

File:

`code/notebooks/14_corrected_context_validation.ipynb`

### 7.1 Corrected Reporting-Context Principle

The corrected procedure uses the original filing's
`DocumentPeriodEndDate` as an anchor for the current
annual reporting period.

The procedure seeks jointly compatible annual revenue and
SG&A reporting contexts.

Reporting-period selection occurs before numerical
reconciliation.

This prevents reporting contexts from being selected
merely because their values match the expected bulk facts.

### 7.2 Required Context Conditions

The corrected procedure investigates:

- Original document period-end anchor.
- Intended reporting entity.
- Compatible reporting units.
- Annual reporting duration.
- Identical current-period revenue and SG&A dates.
- Identical prior-period revenue and SG&A dates.
- Consecutive fiscal reporting periods.
- Precision-compatible financial values.

A general date-tolerance rule is not used as a substitute
for reporting-period identity.

### 7.3 Full Audit Revalidation

All 700 financial fact checks were revalidated.

The investigation was not restricted to the previously
failed observations.

This was necessary to identify newly introduced failures
as well as recovered financial facts.

### 7.4 Corrected Results

| Quantity | Original procedure | Corrected procedure |
|---|---:|---:|
| Compatible financial facts | 644 | 692 |
| Unresolved financial facts | 56 | 8 |
| Financial fact reconciliation rate | 92.00% | 98.86% |
| Technically compatible filings | 156 | 173 |

The correction recovered 52 previously unmatched facts.

Four previously compatible facts became unresolved.

The net improvement was therefore 48 compatible facts.

### 7.5 Sample-Level Results

| Sample | Technical passes | Total |
|---|---:|---:|
| Probability sample | 148 | 150 |
| Targeted sample | 25 | 25 |
| Combined | 173 | 175 |

### 7.6 Remaining Technical Failures

Two filings remained unresolved.

| Accession | Outstanding issue |
|---|---|
| 0000103730-18-000008 | Missing document period-end anchor |
| 0001062993-19-001440 | Joint annual reporting contexts could not be established; parsed dates contained missing values |

Neither observation should be automatically treated as a
confirmed accounting error.

Neither should be accepted without adequate reporting-context
evidence.

---

## 8. Limitations of the Developmental Audit

### 8.1 Audit Sample Reuse

The same audit sample was used to:

- Identify extraction failures.
- Investigate their causes.
- Develop corrected extraction logic.
- Evaluate the corrected procedure.

Consequently, the corrected reconciliation rate is a
developmental technical performance measure.

It is not an independent estimate of production accuracy.

### 8.2 Accounting Scope

Numerical and reporting-context compatibility do not establish:

- Total consolidated revenue scope.
- Comparable SG&A classification.
- Absence of material accounting reclassifications.
- Comparable reporting entities across periods.

Formal accounting review remains outstanding.

### 8.3 Candidate Frame Selection

The audit population consisted of observations already
accepted by the preliminary bulk screening procedure.

The audit therefore cannot establish how many valid
observations were incorrectly excluded from the historical
reporting universe.

Production validation must investigate both:

- Incorrectly retained observations.
- Potentially recoverable excluded observations.

### 8.4 Technical versus Formal Acceptance

The corrected technical reconciliation rate of 98.86%
must not be reported as a 98.86% accounting accuracy rate.

The proposed 2% formal accounting defect-rate gate has
not been passed.

---

## 9. Developmental Audit Outputs

The audit preserves separate records for:

- Probability and targeted sample selection.
- Original filing retrieval.
- Extracted reporting contexts.
- Numerical reconciliation.
- Reporting-period validation.
- Manual accounting review.
- Corrected technical reconciliation.
- Unresolved cases.

Original audit results must remain unchanged.

Corrected results must be stored separately so that the
developmental history remains reproducible.

---

## 10. Phase 3 Decisions

The following principles carry forward into production:

1. Use original XBRL reporting contexts to establish exact
   fiscal-period identity.
2. Use the original document period-end anchor where valid.
3. Require jointly aligned revenue and SG&A contexts.
4. Reconcile duplicate financial facts using reported precision.
5. Reject unresolved accounting or reporting-context ambiguity.
6. Preserve detailed exclusion reasons.
7. Do not introduce firm-specific exceptions solely to
   maximize candidate coverage.
8. Validate the corrected procedure using a fresh production
   audit sample.
9. Investigate potential false exclusions separately.
10. Do not begin statistical modeling before formal
    production acceptance.

---

## 11. Phase 3 Conclusion

The developmental audit identified and substantially resolved
a systematic fiscal-context matching problem.

The results justify proceeding toward production data
engineering.

Further isolated diagnostic notebooks are not required solely
to resolve the final two exceptional filings.

However, production extraction must preserve conservative
rejection rules and independently assess accounting accuracy.

Phase 3 is complete as a developmental technical investigation.

Formal accounting acceptance is transferred to Phase 4 because
it must evaluate the actual corrected production dataset.

See [Phase 4](phase4.md).