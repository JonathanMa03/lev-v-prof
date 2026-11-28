# Phase 6 — Model Assessment, Interpretation, and Reporting

**Status:** Pending statistical model development.

**Primary language:** R.

---

## 1. Objectives

Phase 6 evaluates the statistical learning models developed
during Phase 5 and establishes the final empirical conclusions.

The objectives are to:

- Assess temporal generalization.
- Assess cross-firm generalization.
- Select model complexity.
- Evaluate regularization.
- Investigate bias-variance trade-offs.
- Conduct feature ablation.
- Assess fitted-function stability.
- Estimate cost elasticity and asymmetry.
- Quantify statistical uncertainty.
- Conduct sensitivity and robustness analysis.
- Evaluate the finalized procedure on held-out observations.
- Document economic and statistical conclusions.

Model assessment must distinguish predictive generalization
from causal identification.

---

## 2. Evaluation Objectives

Out-of-sample evaluation serves two distinct objectives:

1. Temporal generalization.
2. Cross-firm generalization.

Temporal generalization evaluates whether estimated cost
relationships remain useful in subsequent financial periods.

Cross-firm generalization evaluates whether estimated cost
relationships apply to companies not used in estimation.

Neither objective requires the analysis to be interpreted
as advance forecasting.

The primary evaluation objective is temporal generalization.

Cross-firm generalization is secondary.

---

## 3. Temporal Evaluation Design

### 3.1 Proposed Temporal Split

| Dataset | Reporting period-end years |
|---|---|
| Training | 2015–2021 |
| Validation | 2022–2023 |
| Final testing | 2024–2025 |

These boundaries must be confirmed during production
dataset validation.

The final test period must remain untouched during
industry selection, financial concept selection, and
model development.

### 3.2 Expanding-Window Cross-Validation

Use expanding-window validation within the development
period.

An illustrative sequence is:

| Fold | Training years | Validation year |
|---|---|---|
| 1 | 2015–2018 | 2019 |
| 2 | 2015–2019 | 2020 |
| 3 | 2015–2020 | 2021 |
| 4 | 2015–2021 | 2022 |
| 5 | 2015–2022 | 2023 |

Training eligibility must respect the applicable filing
availability cutoff.

The precise cutoff and model updating policy must be
documented before tuning.

### 3.3 Filing-Date Availability

Let $F_{it}$ denote the filing availability date of
observation $(i,t)$.

For a model estimation cutoff $\tau_k$, the training
sample must satisfy

$$
\mathcal{T}_k
\subseteq
\left\{
(i,t):F_{it}\leq\tau_k
\right\}.
$$

Reporting-period ordering alone does not establish
information availability.

Historical predictors must satisfy their own designated
information-availability requirements.

### 3.4 Overlapping Financial Observations

Adjacent growth observations may share underlying annual
financial quantities.

For example,

$$
Y_{it}
=
\log C_{it}-\log C_{i,t-1},
$$

and

$$
Y_{i,t+1}
=
\log C_{i,t+1}-\log C_{it}.
$$

This overlap contributes to dependence across observations.

Such overlap must be considered when constructing folds
and interpreting validation results.

A purged or gap-based temporal validation design may
be considered as a sensitivity analysis.

---

## 4. Cross-Firm Generalization

### 4.1 Firm-Grouped Cross-Validation

As a secondary evaluation, hold out entire companies.

All modeling observations from a given company must
remain in the same fold.

This evaluates generalization to unseen companies rather
than subsequent reporting periods.

Historical predictors for held-out firms may be used if
they would be available in the intended evaluation setting.

Held-out firm outcomes must not enter model fitting,
preprocessing, or target-dependent feature construction.

### 4.2 Combined Generalization

If sample size permits, evaluate generalization to
previously unseen firms in later financial periods.

This is a more demanding evaluation and may produce
substantially smaller training and testing samples.

It is an optional extension rather than a primary
requirement.

---

## 5. Hyperparameter Tuning

### 5.1 Candidate Hyperparameters

| Specification | Complexity parameters |
|---|---|
| Polynomial regression | Polynomial degree |
| Regression splines | Basis dimension and knot placement |
| Penalized splines | Smoothing parameter and basis dimension |
| Additive regression | Component-specific smoothing parameters |
| Interaction models | Interaction basis dimensions and penalties |

### 5.2 Cross-Validation Objective

For validation folds $\mathcal{V}_1,\ldots,\mathcal{V}_K$,
define

$$
\operatorname{CV}(\eta)
=
\frac{
\sum_{k=1}^{K}
\sum_{j\in\mathcal{V}_k}
[y_j-\hat f_{\eta}^{(-k)}(\mathbf{x}_j)]^2
}{
\sum_{k=1}^{K}|\mathcal{V}_k|
}.
$$

Select

$$
\hat{\eta}
=
\arg\min_{\eta\in\mathcal{H}}
\operatorname{CV}(\eta).
$$

Alternative fold weighting may be investigated if the
number of observations differs substantially across
financial periods.

The weighting procedure must be established using
development data.

### 5.3 Smoothing Parameter Selection

Candidate smoothing parameter estimation methods include:

- Explicit temporal cross-validation.
- Generalized cross-validation.
- Restricted maximum likelihood.

Internal smoothing parameter estimation may be performed
within training folds.

Its suitability must ultimately be assessed using
appropriately held-out observations.

Ordinary generalized cross-validation does not replace
temporal validation for longitudinal financial data.

### 5.4 Model Selection Uncertainty

Validation performance used to select a model is not an
independent estimate of the selected model's final
generalization performance.

The final held-out test period provides the primary
independent evaluation of the frozen modeling procedure.

Where development-only performance estimates require
additional protection against selection optimism, nested
validation may be considered.

---

## 6. Preprocessing

All data-dependent preprocessing must be estimated using
the relevant training observations only.

This includes:

- Scaling.
- Centering.
- Imputation.
- Transformation parameter estimation.
- Knot placement.
- Orthogonal polynomial basis construction.
- Feature selection.
- Data-dependent predictor thresholds.
- Data-dependent subgroup boundaries.

Validation and test observations must use the corresponding
training-derived procedures.

The production extraction pipeline may apply frozen
accounting eligibility rules to all periods.

Accounting eligibility rules must be distinguished from
statistical preprocessing learned from financial
distributions.

---

## 7. Bias-Variance Trade-off

Under the standard squared-error prediction framework
and appropriate independence and fixed-distribution
assumptions,

$$
\mathbb{E}
\left[
(Y-\hat f(\mathbf{x}))^2
\mid
\mathbf{X}=\mathbf{x}
\right]
=
\sigma^2(\mathbf{x})
+
\operatorname{Bias}^2(\hat f(\mathbf{x}))
+
\operatorname{Var}(\hat f(\mathbf{x})).
$$

The bias term is

$$
\operatorname{Bias}(\hat f(\mathbf{x}))
=
\mathbb{E}[\hat f(\mathbf{x})]
-
f^*(\mathbf{x}).
$$

The variance term is

$$
\operatorname{Var}(\hat f(\mathbf{x}))
=
\mathbb{E}
\left[
\left(
\hat f(\mathbf{x})
-
\mathbb{E}[\hat f(\mathbf{x})]
\right)^2
\right].
$$

Increasing functional flexibility may reduce approximation
bias while increasing estimation variability.

Regularization provides a mechanism for controlling
this trade-off.

The project will investigate:

- Training error versus model complexity.
- Validation error versus model complexity.
- Effective degrees of freedom.
- Smoothing parameter sensitivity.
- Learning curves.
- Fitted-function stability.
- Derivative stability.

The true bias and irreducible error are not directly
observable from the empirical financial dataset.

Empirical validation curves must not be presented as
exact estimates of the theoretical bias-variance
decomposition.

Temporal distribution shifts and panel dependence may
complicate the classical fixed-distribution framework.

---

## 8. Evaluation Metrics

### 8.1 Primary Metric

Mean squared error will be the primary model selection
metric, subject to response-tail feasibility.

$$
\operatorname{MSE}
=
\frac{1}{n}
\sum_{j=1}^{n}(y_j-\hat y_j)^2.
$$

Root mean squared error will also be reported:

$$
\operatorname{RMSE}
=
\sqrt{\operatorname{MSE}}.
$$

Squared-error evaluation is consistent with the primary
conditional-mean estimand.

### 8.2 Complementary Metrics

Mean absolute error:

$$
\operatorname{MAE}
=
\frac{1}{n}
\sum_{j=1}^{n}|y_j-\hat y_j|.
$$

Out-of-sample coefficient of determination:

$$
R_{\mathrm{OOS}}^2
=
1-
\frac{
\sum_{j=1}^{n}(y_j-\hat y_j)^2
}{
\sum_{j=1}^{n}
(y_j-\hat y_j^{(\mathrm{ref})})^2
}.
$$

The reference predictor must be explicitly specified
and estimated without using held-out outcomes.

Negative out-of-sample $R^2$ values indicate worse
squared-error performance than the reference predictor.

The statistic is undefined when the reference squared
error is zero.

### 8.3 Conditional Evaluation

Evaluate performance separately across:

- Revenue expansion observations.
- Revenue contraction observations.
- Small revenue changes.
- Large revenue changes.
- Firm-size groups.
- Capital intensity groups.
- Financial leverage groups.
- Fiscal reporting periods.

Subgroup boundaries must be established using
development data.

Subgroup sample sizes and distinct-firm counts must
accompany performance estimates.

### 8.4 Evaluation Weighting

The primary analysis will initially weight eligible
firm-year observations equally.

Secondary evaluations may include:

- Equal weighting across firms.
- Equal weighting across fiscal years.
- Separate expansion and contraction evaluations.

For observation weights $w_j\geq0$,

$$
\operatorname{MSE}_w
=
\frac{
\sum_{j=1}^{n}w_j(y_j-\hat y_j)^2
}{
\sum_{j=1}^{n}w_j
}.
$$

Alternative weighting schemes represent different
evaluation populations and must be documented.

### 8.5 Generalization Gap

Compare training, validation, and final test error.

Improved training fit without improved validation
performance may indicate excessive complexity.

However, differences in performance may also arise
from changes in the financial data distribution.

Overfitting and temporal distribution shift must
not be treated as identical phenomena.

---

## 9. Controlled Model Comparisons

### 9.1 Functional Flexibility

Hold predictor information fixed while comparing:

- Symmetric linear regression.
- Asymmetric linear regression.
- Polynomial regression.
- Regression splines.
- Penalized splines.

The objective is to isolate the value of relaxing
functional-form restrictions.

### 9.2 Feature Information

Hold the regression specification fixed while introducing
validated financial predictor groups.

The objective is to isolate the incremental value of
additional financial information.

### 9.3 Interaction Complexity

Compare additive and interaction models using identical
predictor information and evaluation observations.

The objective is to determine whether heterogeneous
cost responsiveness is supported by the data.

### 9.4 Common Evaluation Samples

When models differ in financial predictor requirements,
report:

- Individual model sample sizes.
- Common evaluation sample sizes.
- Sample composition differences.
- Performance on common observations.
- Performance under the intended missing-data procedure.

Differences in evaluation populations must not be
mistaken for differences in model quality.

---

## 10. Final Model Selection

The finalized modeling procedure should balance:

- Out-of-sample performance.
- Functional interpretability.
- Statistical support.
- Effective model complexity.
- Stability of fitted relationships.
- Stability of estimated derivatives.
- Sensitivity to influential observations.

The most flexible model is not automatically the
preferred model.

A simpler conventional specification should be retained
when additional flexibility does not provide sufficient
empirical value.

The model selection criterion and any practical
tie-breaking rule must be documented before final
test evaluation.

---

## 11. Final Test Policy

The final test set must not be used for:

- Industry selection.
- Cost variable selection.
- Exploratory model development.
- Feature selection.
- Hyperparameter tuning.
- Transformation selection.
- Interaction selection.
- Selection of desirable economic conclusions.

Before final testing, freeze:

- Financial dataset specification.
- Feature definitions.
- Missing-data procedure.
- Model family.
- Hyperparameter selection procedure.
- Preprocessing procedure.
- Reference predictor.
- Evaluation metrics.
- Evaluation weighting.
- Model refitting policy.
- Temporal information-availability policy.

The finalized procedure will then be evaluated on the
held-out test period.

If a sequential updating procedure is used, it must
be established before test outcomes are examined.

Test outcomes must not be used to redesign the procedure
and subsequently presented as independent validation
of the revised procedure.

---

## 12. Estimated Cost-Response Functions

Visualize

$$
\hat f(x)
$$

over empirically supported revenue-growth values.

For multivariate models, conditional relationships
must be evaluated at clearly specified financial
characteristics or through documented averaging
procedures.

A conditional curve at a fixed financial characteristic
vector $\mathbf{z}_0$ is

$$
\hat f(x,\mathbf{z}_0).
$$

An averaged curve may be represented as

$$
\hat f_{\mathrm{avg}}(x)
=
\frac{1}{n}
\sum_{j=1}^{n}
\hat f(x,\mathbf{z}_j).
$$

Averaging must respect empirical joint predictor support.

Predictions involving unsupported combinations of
financial characteristics must not receive substantive
economic interpretation.

---

## 13. Estimated Cost Elasticities

Estimate

$$
\hat\eta(x,\mathbf{z})
=
\frac{\partial\hat f(x,\mathbf{z})}{\partial x}.
$$

Investigate:

- Variation in cost responsiveness.
- Differences between expansion and contraction.
- Behavior near zero revenue growth.
- Changes in elasticity across predictor regions.
- Sensitivity to smoothing and basis dimension.

Derivatives may be substantially less stable than
the fitted regression function itself.

Consequently, derivative interpretation requires
separate uncertainty and stability assessment.

For hinge-based models, report left- and right-hand
derivatives at zero rather than assuming differentiability.

---

## 14. Estimated Asymmetry

Estimate

$$
\hat A(a,\mathbf{z})
=
\hat\eta(a,\mathbf{z})
-
\hat\eta(-a,\mathbf{z}).
$$

Also consider finite-change asymmetry:

$$
\hat A_F(a,\mathbf{z})
=
\hat f(a,\mathbf{z})
+
\hat f(-a,\mathbf{z})
-
2\hat f(0,\mathbf{z}).
$$

These quantities must only be interpreted within regions
of adequate common predictor support.

A positive asymmetry measure is not independently
sufficient to establish conventional cost stickiness
when the underlying expansion or contraction elasticities
have economically unusual signs.

The estimated elasticity levels must therefore accompany
the asymmetry measures.

---

## 15. Interaction Interpretation

For selected interaction models, visualize:

- Conditional cost-response curves.
- Conditional elasticity curves.
- Two-dimensional interaction surfaces.
- Asymmetry across financial characteristics.

For a capital intensity interaction, the relevant
quantities may include

$$
\hat\eta(x,k)
=
\frac{\partial\hat f(x,k)}{\partial x},
$$

and

$$
\hat A(a,k)
=
\hat\eta(a,k)-\hat\eta(-a,k).
$$

Avoid interpreting combinations of financial predictors
that have little empirical support.

Interaction surfaces should include information concerning
the observed predictor distribution.

---

## 16. Statistical Uncertainty

### 16.1 Candidate Procedures

Potential uncertainty assessment methods include:

- Cluster-aware regression standard errors.
- Firm-level bootstrap procedures.
- Time-block resampling.
- Model-based smooth confidence intervals.
- Repeated estimation across development samples.

### 16.2 Within-Firm Dependence

Repeated firm-year observations may exhibit serial
dependence.

Conventional independent-observation standard errors
may therefore understate uncertainty.

Firm-level clustering or resampling should be considered
where appropriate.

### 16.3 Common Economic Shocks

Firm-level resampling alone does not account for all
common industry-wide shocks.

Many firms observed in the same reporting year do not
constitute an equivalent number of independent economic
periods.

Time-based resampling and multiway clustering may be
unreliable when the number of reporting periods is small.

The final uncertainty procedure must reflect these
limitations rather than claim that dependence has been
fully resolved.

### 16.4 Derivative Uncertainty

For a spline representation

$$
\hat f(x)=\mathbf{b}(x)^\top\hat{\boldsymbol{\theta}},
$$

the estimated derivative is

$$
\hat f'(x)
=
\mathbf{b}'(x)^\top\hat{\boldsymbol{\theta}}.
$$

Given an appropriate coefficient covariance estimate
$\widehat{\Sigma}_{\theta}$, the corresponding derivative
variance may be estimated as

$$
\widehat{\operatorname{Var}}[\hat f'(x)]
=
\mathbf{b}'(x)^\top
\widehat{\Sigma}_{\theta}
\mathbf{b}'(x).
$$

For derivative-based asymmetry, define

$$
\mathbf{c}(a)
=
\mathbf{b}'(a)-\mathbf{b}'(-a).
$$

Then

$$
\widehat{\operatorname{Var}}[\hat A(a)]
=
\mathbf{c}(a)^\top
\widehat{\Sigma}_{\theta}
\mathbf{c}(a).
$$

These expressions depend on the validity of the underlying
coefficient covariance estimate.

They do not automatically account for smoothing parameter
selection, model selection, or panel dependence.

### 16.5 Confidence Bands

Pointwise confidence intervals must be distinguished
from simultaneous confidence bands.

Model-selection uncertainty and smoothing parameter
selection must be acknowledged.

Where feasible, resampling procedures should repeat
the relevant model estimation and tuning steps rather
than condition on every selected modeling decision.

---

## 17. Sensitivity and Robustness Analysis

### 17.1 Alternative Cost Measures

If separately validated, compare results using:

- Direct SG&A expenses.
- Cost of goods sold.
- Consistently defined total operating costs.

Alternative cost measures define different economic
responses and must be interpreted accordingly.

### 17.2 Alternative Functional Specifications

Investigate sensitivity to:

- Polynomial degree.
- Spline basis dimension.
- Knot placement.
- Smoothing parameter.
- Smooth versus hinge-based specifications.
- Interaction structure.

### 17.3 Influential Observations

Investigate the influence of:

- Extreme revenue changes.
- Extreme cost changes.
- Small prior-period financial quantities.
- Individual companies.
- Unusual financial periods.

Any exclusions must follow documented accounting or
statistical rules.

### 17.4 Alternative Loss Functions

If squared-error estimation is dominated by extreme
observations, consider robust regression or absolute
loss as sensitivity analyses.

Absolute-error minimization targets a conditional median:

$$
f_{\mathrm{MAE}}^*(x)
=
\arg\min_a
\mathbb{E}[|Y-a|\mid X=x].
$$

This generally differs from the conditional-mean
estimand associated with squared-error loss.

Robust regression results must therefore be interpreted
according to their corresponding statistical targets.

### 17.5 Temporal Stability

Investigate whether estimated cost-response functions
remain stable across:

- Earlier and later development periods.
- Different revenue-growth environments.
- Periods containing unusual economic disruptions.

### 17.6 Cross-Firm Stability

Investigate sensitivity to:

- Holding out entire companies.
- Firm-weighted estimation.
- Large-company concentration.
- Differences in reporting histories.

### 17.7 Accounting Definition Stability

Investigate whether conclusions depend on:

- Alternative valid financial concept mappings.
- Filing-version policies.
- Restatements.
- Accounting reclassifications.
- Exclusion of ambiguous financial observations.

Alternative accounting definitions must be implemented
through documented production data variants.

### 17.8 Fiscal-Year Duration

Investigate whether results are sensitive to comparisons
between fiscal years of unequal reporting duration.

For a financial quantity $V_{it}$ and reporting duration
$L_{it}$, a duration-adjusted growth sensitivity measure is

$$
G_{it}^{(\mathrm{duration})}
=
\log\left(
\frac{V_{it}/L_{it}}
{V_{i,t-1}/L_{i,t-1}}
\right).
$$

Equivalently,

$$
G_{it}^{(\mathrm{duration})}
=
\log\left(
\frac{V_{it}}{V_{i,t-1}}
\right)
-
\log\left(
\frac{L_{it}}{L_{i,t-1}}
\right).
$$

This adjustment implicitly treats the reported financial
quantity as comparable on a per-day basis.

It does not establish uniform economic activity throughout
the reporting year.

The duration-adjusted analysis is a sensitivity exercise,
not an automatic replacement for annual financial growth.

### 17.9 Reporting-Induced Selection

Investigate whether the validated sample differs from the
historical eligible reporting universe in observable
characteristics.

Potential diagnostics include:

- Industry subgroup composition.
- Reporting-year composition.
- Firm-size distributions where available.
- Reporting-history length.
- Revenue availability.
- SG&A disclosure availability.

Observed selection differences must be documented.

The project does not assume that missing financial
disclosures are missing completely at random.

Selection diagnostics cannot independently establish
representativeness with respect to unobserved financial
characteristics.

---

## 18. Interpretation Limits

Estimated cost-response relationships are observational.

The project does not identify:

- Causal effects of revenue changes on costs.
- Structural production costs.
- Optimal resource adjustment decisions.
- Managerial intentions.
- Physical marginal costs.
- Causal effects of financial leverage.
- Macroeconomic business-cycle mechanisms.

Empirical results may be consistent or inconsistent
with proposed economic mechanisms without establishing
their causal validity.

Revenue changes may reflect changes in prices, quantities,
product composition, acquisitions, or other business factors.

The primary response and predictor do not share an
identical denominator.

However, this does not eliminate:

- Common firm-size effects.
- Accounting relationships between costs and revenue.
- Measurement error.
- Simultaneous determination of costs and revenue.
- Changes in reporting entities.
- Selection induced by financial reporting requirements.

Out-of-sample generalization provides evidence of predictive
usefulness but does not establish causal validity or prove
an economic theory.

---

## 19. Final Reporting Structure

The final report should include:

### 19.1 Introduction

- Economic motivation.
- Research objectives.
- Research questions.
- Contribution of the statistical learning analysis.

### 19.2 Literature and Conventional Models

- Conventional cost behavior.
- Asymmetric cost behavior.
- Cost-stickiness literature.
- Functional restrictions motivating flexible regression.

### 19.3 Data and Accounting Validation

- SEC EDGAR data source.
- Historical reporting population.
- Industry selection.
- Financial concept definitions.
- Accounting extraction procedure.
- Independent audit results.
- Coverage and attrition.
- Final modeling sample.
- Data limitations.

### 19.4 Exploratory Analysis

- Financial growth distributions.
- Expansion and contraction support.
- Extreme observations.
- Longitudinal structure.
- Financial predictor characteristics.

### 19.5 Statistical Methodology

- Reference predictors.
- Conventional regression.
- Basis expansions.
- Penalized estimation.
- Additive models.
- Selected interactions.
- Model assessment procedure.

### 19.6 Empirical Results

- Conventional model estimates.
- Flexible cost-response estimates.
- Model complexity analysis.
- Regularization analysis.
- Validation results.
- Final held-out test results.
- Feature ablation results.

### 19.7 Economic Interpretation

- Estimated cost responsiveness.
- Expansion and contraction differences.
- Nonlinear cost behavior.
- Financial heterogeneity.
- Supported and unsupported economic conclusions.

### 19.8 Sensitivity and Limitations

- Accounting sensitivity.
- Influential observations.
- Temporal stability.
- Cross-firm stability.
- Statistical uncertainty.
- Reporting-induced selection.
- Interpretation boundaries.

### 19.9 Conclusion

Summarize whether additional statistical flexibility
provided meaningful empirical value.

A conclusion favoring conventional cost models remains
a valid research outcome.

---

## 20. Expected Deliverables

Phase 6 should produce:

1. Reproducible temporal validation results.
2. Cross-firm validation results.
3. Hyperparameter selection results.
4. Model complexity comparisons.
5. Bias-variance-related diagnostics.
6. Effective degrees-of-freedom analysis.
7. Feature ablation results.
8. Final held-out test evaluation.
9. Estimated cost-response functions.
10. Estimated cost elasticity functions.
11. Estimated asymmetry measures.
12. Statistical uncertainty assessment.
13. Sensitivity and robustness analysis.
14. Final statistical learning report.
15. Reproducible statistical code and session information.

---

## 21. Final Research Acceptance

The completed project must demonstrate:

- A defensible financial measurement procedure.
- Transparent historical population construction.
- Documented accounting validation.
- Appropriate statistical estimands.
- Controlled model comparisons.
- Reproducible evaluation.
- Honest treatment of statistical uncertainty.
- Explicit economic interpretation boundaries.

The project is successful if it produces a defensible
answer to the research questions.

Success does not require finding cost stickiness,
nonlinearity, statistically significant interactions,
or superior performance from flexible regression.