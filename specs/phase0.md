# Phase 0 — Research Design

**Status:** Established; literature review remains subject to expansion.

---

## 1. Project Overview

This project investigates corporate cost behavior using publicly
available financial statements obtained from SEC EDGAR.

The project is motivated by the accounting literature on asymmetric
cost behavior, commonly referred to as cost stickiness.

Conventional cost models impose restrictive assumptions regarding
how corporate expenses respond to changes in business activity.

Even asymmetric cost models typically assume constant cost
elasticities within periods of revenue expansion and contraction.

The project investigates whether these assumptions adequately
characterize observed corporate cost behavior and whether flexible
statistical learning methods reveal additional empirical structure.

Rather than comparing unrelated machine learning algorithms,
the analysis develops a coherent family of increasingly flexible
regression models.

The primary analysis focuses on one industry selected according
to accounting comparability, historical coverage, financial data
quality, and statistical sample adequacy.

---

## 2. Economic Motivation

### 2.1 Conventional Cost Behavior

Classical economic theory decomposes total cost into fixed and
variable components:

$$
C(Q)=FC+VC(Q),
$$

where:

- $C(Q)$ represents total cost.
- $FC$ represents fixed costs.
- $VC(Q)$ represents variable costs.
- $Q$ represents physical output.

A simple linear cost function is

$$
C(Q)=\alpha+\beta Q.
$$

This specification imposes constant marginal cost:

$$
MC(Q)=\frac{\partial C(Q)}{\partial Q}=\beta.
$$

More generally, marginal costs may vary with production levels
because of economies of scale, capacity constraints, resource
adjustment costs, and operational inefficiencies.

SEC financial statements generally report monetary quantities
rather than standardized physical production quantities.

Consequently, this project uses revenue as an observable proxy
for business activity and investigates empirical accounting
cost behavior.

The estimated relationships must not be interpreted as
structural production cost functions or physical marginal costs.

### 2.2 Asymmetric Cost Behavior

Conventional cost models frequently assume that costs respond
symmetrically to increases and decreases in business activity.

However, companies may not immediately reduce committed
resources when business activity declines.

Potential mechanisms include:

- Employment commitments.
- Contractual obligations.
- Resource adjustment costs.
- Manufacturing capacity constraints.
- Capital intensity.
- Inventory management.
- Managerial expectations of future demand.
- Costs associated with rehiring and rebuilding capacity.

As a result, costs may increase more strongly during periods
of business expansion than they decrease during comparable
periods of contraction.

This phenomenon is commonly referred to as cost stickiness.

### 2.3 Limitations of Conventional Asymmetric Models

Traditional empirical cost-stickiness models permit different
cost elasticities during revenue expansion and contraction.

However, these models generally impose constant elasticities
within each regime.

This may be restrictive if:

- Cost responsiveness varies with revenue-change magnitude.
- Small revenue declines produce different responses from
  large declines.
- Resource adjustment depends on historical business conditions.
- Capital-intensive firms exhibit different cost behavior.
- Financially constrained firms adjust resources differently.
- Cost responsiveness changes across firm sizes.

These possibilities motivate flexible statistical learning
methods.

The project investigates whether additional flexibility is
empirically justified rather than assuming that conventional
models are inadequate.

### 2.4 Industry Motivation

Industries characterized by substantial resource commitments,
physical capital, inventory requirements, and cyclical demand
provide economically relevant settings for studying asymmetric
cost behavior.

Industrial machinery was the initial leading candidate.

Historical feasibility investigations subsequently identified
SIC 36, covering electronic and other electrical equipment and
components, as the stronger provisional candidate.

Potential mechanisms include:

- Specialized manufacturing capacity.
- Skilled labor commitments.
- Research and development commitments.
- Product development cycles.
- Inventory management.
- Supply-chain commitments.
- Fluctuating demand for electronic products.

These mechanisms motivate the analysis but are not directly
identified by the proposed observational regression models.

The industry selection procedure is documented in Phase 2.

---

## 3. Research Objectives

### 3.1 Primary Objective

Estimate and characterize the conditional relationship between
changes in corporate costs and changes in business activity.

### 3.2 Secondary Objective

Determine whether flexible regression provides meaningful
improvements in out-of-sample generalization relative to
conventional symmetric and asymmetric cost models.

### 3.3 Methodological Objective

Investigate how basis expansions, smoothing, regularization,
feature construction, and interaction complexity influence
the estimation and generalization of corporate cost-response
functions.

### 3.4 Economic Objective

Investigate whether observed cost responsiveness varies with
firm characteristics and historical business conditions in
ways consistent with economic mechanisms underlying asymmetric
cost behavior.

---

## 4. Research Questions

### RQ1 — Conventional Cost Behavior

To what extent do conventional symmetric and asymmetric linear
regression models adequately characterize corporate cost
behavior within the selected industry?

### RQ2 — Functional Flexibility

Can flexible regression reveal nonlinear cost-response
relationships that conventional cost-stickiness specifications
fail to capture?

### RQ3 — Financial Heterogeneity

Does estimated corporate cost responsiveness vary with capital
intensity, firm size, financial leverage, and historical
business conditions?

### RQ4 — Model Complexity and Generalization

How do functional flexibility, regularization, and interaction
complexity influence out-of-sample performance and the stability
of estimated cost-response functions?

---

## 5. Research Principles

The project will not:

- Presuppose the existence of cost stickiness.
- Presuppose that cost responsiveness is nonlinear.
- Assume that flexible models outperform conventional models.
- Interpret observational relationships as causal effects.
- Treat revenue as equivalent to physical output.
- Select an industry based on desirable regression results.
- Select models solely according to in-sample goodness of fit.
- Introduce complexity without empirical justification.
- Describe contemporaneous conditional prediction as advance
  forecasting.

A finding that conventional linear or asymmetric regression
models perform as well as flexible alternatives constitutes
a valid research outcome.

---

## 6. Statistical Framework

### 6.1 Observation Structure

Let $i$ index companies and $t$ index annual fiscal reporting
periods.

Define:

- $C_{it}$: corporate costs.
- $R_{it}$: corporate revenue.
- $Y_{it}$: annual log change in corporate costs.
- $X_{it}$: annual log change in corporate revenue.
- $\mathbf{Z}_{i,t-1}$: historical financial characteristics.

The primary response is

$$
Y_{it}
=
\log\left(\frac{C_{it}}{C_{i,t-1}}\right).
$$

The primary predictor is

$$
X_{it}
=
\log\left(\frac{R_{it}}{R_{i,t-1}}\right).
$$

Both variables require positive, consistently defined financial
quantities and consecutive annual reporting periods.

The regression framework is

$$
Y_{it}
=
f(X_{it},\mathbf{Z}_{i,t-1})
+
\epsilon_{it}.
$$

### 6.2 Population Regression Function

Let $S_{it}=1$ indicate that an observation satisfies the
finalized reporting, accounting, and sample eligibility rules.

The primary statistical estimand is

$$
f^*(x,\mathbf{z})
=
\mathbb{E}
\left[
Y_{it}
\mid
X_{it}=x,
\mathbf{Z}_{i,t-1}=\mathbf{z},
S_{it}=1
\right].
$$

Under squared-error loss and appropriate finite-moment conditions,

$$
f^*
=
\arg\min_f
\mathbb{E}
\left[
(Y-f(X,\mathbf{Z}))^2
\mid S=1
\right].
$$

The target population is restricted to observations for which
the required financial quantities are valid and consistently
defined.

The eligibility indicator makes this restriction explicit.

The project does not assume that the retained observations
are representative of all companies within the industry.

### 6.3 Local Cost Responsiveness

For a differentiable conditional regression function, define

$$
\eta(x,\mathbf{z})
=
\frac{\partial f^*(x,\mathbf{z})}{\partial x}.
$$

Because both the response and primary predictor are log changes,
this derivative describes the local responsiveness of expected
log cost growth to log revenue growth.

It may be interpreted as a local empirical cost elasticity,
subject to the statistical specification and conditioning
variables.

It must not be interpreted as a causal elasticity or structural
marginal cost.

### 6.4 Measuring Asymmetry

For a revenue-change magnitude $a>0$, define the derivative-based
asymmetry measure

$$
A(a,\mathbf{z})
=
\eta(a,\mathbf{z})
-
\eta(-a,\mathbf{z}).
$$

Positive values indicate stronger local cost responsiveness
during revenue expansion than during a contraction of comparable
log-change magnitude.

An alternative finite-change measure is

$$
A_F(a,\mathbf{z})
=
[f(a,\mathbf{z})-f(0,\mathbf{z})]
-
[f(0,\mathbf{z})-f(-a,\mathbf{z})].
$$

Equivalently,

$$
A_F(a,\mathbf{z})
=
f(a,\mathbf{z})
+
f(-a,\mathbf{z})
-
2f(0,\mathbf{z}).
$$

These measures allow asymmetry to vary with the magnitude of
revenue changes and firm characteristics.

They will only be evaluated where the data provide adequate
support on both sides of zero revenue growth.

### 6.5 Conditional Prediction versus Forecasting

The primary analysis uses realized revenue growth to estimate
realized cost growth.

Therefore, the task is conditional cost estimation rather
than advance forecasting.

Out-of-sample evaluation investigates whether an estimated
cost relationship generalizes to unseen firms or financial
periods.

It does not imply that future cost growth can be predicted
before the corresponding revenue information becomes available.

A genuine forecasting extension would require independently
available revenue forecasts or exclusively lagged predictors.

Such an extension is outside the primary project scope.

---

## 7. Longitudinal Structure

The dataset contains repeated observations from companies
across fiscal reporting periods.

Consequently, observations cannot generally be treated as
independent and identically distributed.

Potential dependence includes:

- Within-firm serial dependence.
- Persistent company characteristics.
- Industry-wide economic shocks.
- Shared accounting standard changes.
- Common macroeconomic conditions.
- Overlapping annual financial quantities used in consecutive
  growth observations.

These characteristics must be considered during model
evaluation and uncertainty assessment.

### 7.1 Business Conditions

Cyclical business conditions motivate the study of asymmetric
cost behavior.

Revenue growth and historical financial trends are observable
proxies for business conditions rather than verified measures
of macroeconomic cycle phases.

The project does not explicitly estimate or forecast the
business cycle.

### 7.2 Industry-Level Information

Industry-wide revenue growth may be considered as a proxy
for common business conditions.

However, many firms observed within the same year do not
provide an equivalent number of independent observations
of industry-wide economic conditions.

Industry-level smooths and interactions must therefore
remain parsimonious.

### 7.3 Scope

The primary methodology does not require:

- ARIMA modeling.
- Vector autoregressions.
- State-space models.
- Explicit business-cycle decomposition.
- Macroeconomic forecasting.

Temporal dependence remains relevant even without these methods.

---

## 8. Relationship to Elements of Statistical Learning

| ESL topic | Project application |
|---|---|
| Supervised learning | Conditional corporate cost estimation |
| Linear regression | Conventional cost-response models |
| Basis expansions | Polynomial and spline regression |
| Piecewise regression | Conventional asymmetric cost models |
| Regularization | Penalized spline estimation |
| Effective degrees of freedom | Measuring functional complexity |
| Bias-variance trade-off | Evaluating model flexibility |
| Model assessment | Out-of-sample evaluation |
| Cross-validation | Complexity and smoothing selection |
| Additive models | Nonlinear financial characteristics |
| Interaction modeling | Heterogeneous cost responsiveness |

Relevant textbook chapters include:

- Chapter 2: Overview of Supervised Learning.
- Chapter 3: Linear Methods for Regression.
- Chapter 5: Basis Expansions and Regularization.
- Chapter 7: Model Assessment and Selection.
- Chapter 9: Additive Models, Trees, and Related Methods.

The project is not intended to apply every statistical learning
method covered in the textbook.

Methods are introduced according to the needs of the financial
application.

---

## 9. Interpretation Boundaries

The project does not identify:

- Causal effects of revenue changes on costs.
- Structural production costs.
- Optimal resource adjustment decisions.
- Managerial intentions.
- Physical marginal costs.
- Causal effects of financial leverage.
- Macroeconomic business-cycle mechanisms.

Empirical results may be consistent or inconsistent with
proposed economic mechanisms without establishing their
causal validity.

---

## 10. Alternative Research Design

If SEC EDGAR cannot provide a sufficiently valid and scalable
financial dataset, the project may be redesigned around
production-function estimation using Penn World Table data.

A potential alternative would investigate departures from
conventional Cobb-Douglas production functions using flexible
statistical learning methods.

This alternative has not undergone formal data feasibility
assessment.

It is a contingency plan rather than an additional dataset
for the current corporate cost-behavior analysis.

A pivot would require a separate research specification,
including a revised economic motivation, estimand, data
validation procedure, and evaluation framework.

---

## 11. References

Anderson, M. C., Banker, R. D., & Janakiraman, S. N. (2003).
Are selling, general, and administrative costs "sticky"?
Journal of Accounting Research, 41(1), 47–63.

Banker, R. D., & Byzalov, D. (2014).
Asymmetric cost behavior.
Journal of Management Accounting Research, 26(2), 43–79.

Hastie, T., Tibshirani, R., & Friedman, J. (2009).
The Elements of Statistical Learning: Data Mining, Inference,
and Prediction (2nd ed.). Springer.

The literature review will be expanded and verified before
finalizing the empirical methodology.