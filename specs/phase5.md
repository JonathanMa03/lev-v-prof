# Phase 5 — Exploratory Analysis and Statistical Learning

**Status:** Pending validated production dataset.

**Primary language:** R.

---

## 1. Objectives

Phase 5 investigates corporate cost behavior using a coherent
family of progressively flexible regression models.

The objectives are to:

- Characterize financial growth distributions.
- Establish conventional regression benchmarks.
- Investigate asymmetric cost responsiveness.
- Examine restrictions imposed by conventional models.
- Introduce polynomial and spline basis expansions.
- Investigate regularization.
- Estimate generalized additive models.
- Investigate selected financial interactions.
- Estimate economically interpretable cost-response functions.

Each methodological extension must address an identifiable
restriction of a preceding model.

Additional complexity must be justified through statistical
support, interpretability, and validation performance.

---

## 2. Statistical Framework

Let

$$
Y_{it}
=
\log\left(\frac{C_{it}}{C_{i,t-1}}\right)
$$

denote annual SG&A growth, and let

$$
X_{it}
=
\log\left(\frac{R_{it}}{R_{i,t-1}}\right)
$$

denote annual revenue growth.

Let $\mathbf{Z}_{i,t-1}$ denote validated historical financial
characteristics.

The regression framework is

$$
Y_{it}
=
f(X_{it},\mathbf{Z}_{i,t-1})
+
\epsilon_{it}.
$$

The primary estimand is the conditional mean within the
validated eligible reporting population.

See [Phase 0](phase0.md) for the complete estimand definition
and interpretation boundaries.

---

## 3. Exploratory Data Analysis

Exploratory model development must use development-period
observations only.

### 3.1 Univariate Analysis

Investigate:

- Means and medians.
- Variance and standard deviation.
- Quantiles.
- Interquartile ranges.
- Median absolute deviations.
- Skewness and tail behavior.
- Missingness.
- Extreme observations.

Potential visualizations include:

- Histograms.
- Density estimates.
- Empirical cumulative distribution functions.
- Boxplots.
- Quantile plots.

### 3.2 Bivariate Cost Behavior

Investigate the relationship between revenue growth and
cost growth using:

- Scatterplots.
- Binned conditional averages.
- Conventional linear fits.
- Asymmetric linear fits.
- Exploratory smooth curves.
- Conditional dispersion.
- Predictor density and support.

Particular attention should be given to observations near
zero revenue growth and regions of substantial expansion
or contraction.

### 3.3 Asymmetry Diagnostics

Investigate:

- Frequency of positive and negative revenue changes.
- Distribution of cost changes within each regime.
- Cost responsiveness across revenue-change magnitudes.
- Potential slope changes near zero revenue growth.
- Support for comparable expansion and contraction magnitudes.

Exploratory patterns must not be treated as confirmed
evidence of cost stickiness.

### 3.4 Multivariate Analysis

Investigate:

- Predictor correlations.
- Redundant financial ratios.
- Firm-size heterogeneity.
- Capital intensity.
- Financial leverage.
- Historical profitability.
- Potential interaction structures.
- Concurvity among candidate smooth terms.

### 3.5 Longitudinal Analysis

Investigate:

- Annual financial distributions.
- Within-firm dependence.
- Persistence in cost growth.
- Persistence in revenue growth.
- Changes in industry composition.
- Expansion and contraction episodes.
- Distribution shifts across years.
- Concentration of observations among firms.

### 3.6 Accounting-Related Sensitivity

Investigate whether the empirical distributions are
sensitive to:

- Irregular fiscal-year duration.
- Adjacent filing discrepancies.
- Small prior-period financial quantities.
- Reporting-entity changes.
- Detailed industry composition.

Accounting corrections must be implemented in the Python
production pipeline.

R must not silently modify accounting definitions.

---

## 4. Reference Predictors

Establish simple predictive benchmarks.

### 4.1 Zero Cost Growth

$$
\hat Y_{it}^{(0)}=0.
$$

### 4.2 Historical Mean Cost Growth

For a training sample $\mathcal{T}$,

$$
\hat Y_{it}^{(\mathrm{mean})}
=
\frac{1}{|\mathcal{T}|}
\sum_{(j,s)\in\mathcal{T}}Y_{js}.
$$

### 4.3 Historical Firm-Specific Cost Growth

Where sufficient historical information is available,
consider a firm-specific historical average.

Such a predictor must use only information available
under the intended evaluation design.

A documented fallback is required for firms without
adequate historical observations.

These reference predictors establish whether estimated
cost-response models provide meaningful incremental
predictive information.

---

## 5. Symmetric Linear Regression

Begin with

$$
Y_{it}
=
\beta_0+\beta_1X_{it}+\epsilon_{it}.
$$

The ordinary least-squares estimator is

$$
\hat{\boldsymbol{\beta}}
=
\arg\min_{\boldsymbol{\beta}}
\sum_{i,t}
\left(
Y_{it}-\beta_0-\beta_1X_{it}
\right)^2.
$$

The fitted cost elasticity is

$$
\eta(x)=\beta_1.
$$

This specification imposes constant and symmetric
cost responsiveness.

Evaluate:

- Coefficient estimates.
- Residual distributions.
- Systematic residual curvature.
- Heteroskedasticity.
- Influential observations.
- Within-firm dependence.
- Training and validation error.

---

## 6. Conventional Asymmetric Cost Model

Define the contraction indicator

$$
D_{it}
=
\mathbf{1}(X_{it}<0).
$$

Estimate

$$
Y_{it}
=
\beta_0
+
\beta_1X_{it}
+
\beta_2D_{it}X_{it}
+
\epsilon_{it}.
$$

The fitted cost elasticity is

$$
\eta(x)
=
\begin{cases}
\beta_1, & x>0,\\
\beta_1+\beta_2, & x<0.
\end{cases}
$$

Under positive expansion and contraction elasticities,
cost stickiness corresponds to

$$
\beta_2<0.
$$

The derivative-based asymmetry measure is

$$
A(a)
=
\beta_1-(\beta_1+\beta_2)
=
-\beta_2.
$$

The finite-change asymmetry measure is

$$
A_F(a)=-a\beta_2.
$$

The model permits different slopes during expansion and
contraction while maintaining continuity at zero.

However, it imposes constant elasticity within each regime.

### 6.1 Hinge Representation

The model can equivalently be expressed as

$$
Y_{it}
=
\beta_0
+
\beta_1X_{it}
+
\beta_2\min(X_{it},0)
+
\epsilon_{it}.
$$

Alternatively,

$$
Y_{it}
=
\beta_0+\beta_1X_{it}
-\beta_2(-X_{it})_+
+\epsilon_{it},
$$

where

$$
(u)_+=\max(u,0).
$$

This provides a direct connection between conventional
cost-stickiness regression and spline basis expansions.

---

## 7. Multiple Linear Regression

Introduce historical financial characteristics:

$$
Y_{it}
=
\beta_0
+
\beta_1X_{it}
+
\beta_2D_{it}X_{it}
+
\mathbf{Z}_{i,t-1}^{\top}\boldsymbol{\gamma}
+
\epsilon_{it}.
$$

This specification evaluates whether additional financial
information improves conventional cost-response models.

It also provides a controlled reference for evaluating
nonlinear specifications with identical predictors.

Without interaction terms, historical financial
characteristics shift the conditional cost-growth level
but do not alter the revenue-growth elasticity.

---

## 8. Polynomial Regression

Relax the constant-elasticity assumption through

$$
Y_{it}
=
\beta_0
+
\sum_{k=1}^{d}\beta_kX_{it}^{k}
+
\mathbf{Z}_{i,t-1}^{\top}\boldsymbol{\gamma}
+
\epsilon_{it}.
$$

The fitted cost elasticity becomes

$$
\eta(x)
=
\sum_{k=1}^{d}k\beta_kx^{k-1}.
$$

Investigate:

- Polynomial degree.
- Functional curvature.
- Numerical conditioning.
- Boundary behavior.
- Sensitivity to extreme observations.
- Out-of-sample generalization.

Orthogonal polynomial bases may be used for numerical
stability.

Polynomial regression is a global basis expansion and
may exhibit unstable behavior in sparsely observed
predictor regions.

A globally smooth polynomial does not preserve the
conventional asymmetric model's possible slope
discontinuity at zero.

A hinge-augmented polynomial specification may therefore
be considered when a nested extension is desirable.

---

## 9. Regression Splines

Represent the cost-response function as

$$
f(x)
=
\sum_{k=1}^{K}\theta_kB_k(x),
$$

where $B_k(x)$ denotes the $k$th spline basis function.

The regression model becomes

$$
Y_{it}
=
\beta_0
+
f(X_{it})
+
\mathbf{Z}_{i,t-1}^{\top}\boldsymbol{\gamma}
+
\epsilon_{it}.
$$

The fitted cost elasticity is

$$
\eta(x)
=
f'(x)
=
\sum_{k=1}^{K}\theta_kB_k'(x).
$$

Regression splines permit local flexibility without
requiring a single global polynomial.

Investigate:

- Basis dimension.
- Knot placement.
- Cubic regression splines.
- Natural boundary conditions.
- Local derivative behavior.
- Extrapolation.
- Sparse predictor support.

Knot placement and data-dependent basis construction
must be estimated using training observations only.

---

## 10. Preserving Potential Asymmetry at Zero

The conventional asymmetric model permits a slope change
at zero revenue growth.

Ordinary cubic splines generally impose smoothness across
that point.

Consequently, an unrestricted smooth spline is not
necessarily a direct generalization of the conventional
asymmetric model.

A possible specification is

$$
f(x)
=
\beta_1x
+
\delta\min(x,0)
+
g(x),
$$

where $g(x)$ is a smooth nonlinear component.

For $x\neq0$,

$$
f'(x)
=
\beta_1
+
\delta\mathbf{1}(x<0)
+
g'(x).
$$

The hinge term preserves the possibility of an abrupt
slope change at zero.

The smooth component permits additional curvature.

Appropriate identifiability constraints must distinguish
the intercept, linear term, hinge term, and smooth
nonlinear component.

Candidate specifications include:

- A globally smooth cost-response function.
- A hinge term combined with a smooth nonlinear component.
- Separate smooth functions for expansion and contraction
  with continuity imposed at zero.

The choice will be guided by statistical support,
interpretability, and validation performance.

A derivative at zero need not exist for a hinge-based
specification.

Left- and right-hand derivatives should be reported
separately where appropriate.

---

## 11. Penalized Regression Splines

Control functional complexity through penalized estimation.

For a spline design matrix $B$, estimate

$$
\hat{\boldsymbol{\theta}}_{\lambda}
=
\arg\min_{\boldsymbol{\theta}}
\left\{
\|\mathbf{y}-B\boldsymbol{\theta}\|_2^2
+
\lambda
\boldsymbol{\theta}^{\top}
\Omega
\boldsymbol{\theta}
\right\}.
$$

For a second-derivative roughness penalty,

$$
\boldsymbol{\theta}^{\top}
\Omega
\boldsymbol{\theta}
=
\int[f''(u)]^2du.
$$

The smoothing parameter $\lambda$ controls the trade-off
between goodness of fit and functional smoothness.

For an appropriately identified penalized least-squares
problem,

$$
\hat{\boldsymbol{\theta}}_{\lambda}
=
(B^\top B+\lambda\Omega)^{-1}B^\top\mathbf{y}.
$$

The penalty applies to the designated smooth component.

Unpenalized intercepts, linear terms, or hinge terms may
be included separately.

A second-derivative penalty must not be naively applied
across a nondifferentiable hinge component.

Investigate:

- Weak versus strong regularization.
- Effective degrees of freedom.
- Basis dimension adequacy.
- Smoothing parameter selection.
- Stability of fitted curves.
- Stability of estimated derivatives.
- Training and validation error.

---

## 12. Effective Degrees of Freedom

For a linear smoother,

$$
\hat{\mathbf{y}}
=
S_{\lambda}\mathbf{y}.
$$

Its effective degrees of freedom are

$$
\operatorname{df}(\lambda)
=
\operatorname{tr}(S_{\lambda}).
$$

For an appropriately identified penalized least-squares
model with fixed smoothing parameters,

$$
S_{\lambda}
=
B(B^{\top}B+\lambda\Omega)^{-1}B^{\top}.
$$

When the model includes additional unpenalized terms,
the complete design and penalty structure must be
represented in the corresponding smoother matrix.

Effective degrees of freedom provide a measure of fitted
functional complexity.

The distinction between basis dimension and effective
degrees of freedom will be examined empirically.

A larger basis dimension does not necessarily imply a
more complex fitted function when regularization is
sufficiently strong.

---

## 13. Generalized Additive Models

Allow multiple financial predictors to enter through
smooth functions:

$$
Y_{it}
=
\beta_0
+
f_1(X_{it})
+
\sum_{j=1}^{p}f_j^{(Z)}(Z_{ij,t-1})
+
\epsilon_{it}.
$$

The model is estimated using a penalized objective of
the form

$$
\begin{aligned}
\min_{\beta_0,f_1,\ldots,f_p^{(Z)}}
\Bigg\{
&
\sum_{i,t}
\left[
Y_{it}
-
\beta_0
-
f_1(X_{it})
-
\sum_{j=1}^{p}f_j^{(Z)}(Z_{ij,t-1})
\right]^2
\\
&+
\lambda_1J(f_1)
+
\sum_{j=1}^{p}\lambda_j^{(Z)}J(f_j^{(Z)})
\Bigg\}.
\end{aligned}
$$

Here, $J$ denotes an appropriate roughness penalty.

Centering and identifiability constraints must be imposed
on additive components.

The additive model investigates whether nonlinear
relationships involving additional financial predictors
improve generalization.

Without interactions, the revenue-growth elasticity is

$$
\eta(x,\mathbf{z})=f_1'(x).
$$

Thus, nonlinear additive effects of financial characteristics
do not independently establish heterogeneous revenue-growth
elasticities.

Interactions are required to investigate such heterogeneity.

---

## 14. Conventional Interaction Models

Before introducing nonlinear interactions, consider
parametric interactions motivated by resource adjustment
mechanisms.

Let $K_{i,t-1}$ represent capital intensity.

Estimate

$$
\begin{aligned}
Y_{it}
={}&
\beta_0
+
\beta_1X_{it}
+
\beta_2D_{it}X_{it}
+
\gamma K_{i,t-1}
\\
&+
\delta_1X_{it}K_{i,t-1}
+
\delta_2D_{it}X_{it}K_{i,t-1}
+
\epsilon_{it}.
\end{aligned}
$$

For expansion,

$$
\eta(x,k)
=
\beta_1+\delta_1k,
\qquad x>0.
$$

For contraction,

$$
\eta(x,k)
=
\beta_1+\beta_2+(\delta_1+\delta_2)k,
\qquad x<0.
$$

The corresponding asymmetry is

$$
A(a,k)
=
-\beta_2-\delta_2k.
$$

This specification allows expansion and contraction
elasticities to vary with capital intensity.

The model provides an interpretable reference before
introducing nonlinear interaction surfaces.

---

## 15. Nonlinear Interactions

If justified, introduce a selected interaction:

$$
Y_{it}
=
\beta_0
+
f_1(X_{it})
+
f_2(K_{i,t-1})
+
f_{12}(X_{it},K_{i,t-1})
+
\epsilon_{it}.
$$

The conditional cost elasticity becomes

$$
\eta(x,k)
=
f_1'(x)
+
\frac{\partial f_{12}(x,k)}{\partial x}.
$$

Potential interactions include:

- Revenue growth and capital intensity.
- Revenue growth and financial leverage.
- Revenue growth and firm size.
- Revenue growth and historical revenue trends.

Tensor-product smooths may be used to estimate
interaction surfaces.

A generic tensor-product representation is

$$
f_{12}(x,k)
=
\sum_{r=1}^{K_x}
\sum_{s=1}^{K_k}
\theta_{rs}B_r(x)H_s(k).
$$

Interaction terms must be appropriately penalized and
identified relative to their main effects.

The available sample may not support complex
two-dimensional response surfaces.

Unrestricted interaction searches are outside the
primary project scope.

---

## 16. Model Development Sequence

| Stage | Specification | Restriction investigated |
|---|---|---|
| M0 | Reference predictor | Predictive benchmark |
| M1 | Symmetric linear regression | Constant symmetric elasticity |
| M2 | Asymmetric linear regression | Symmetry |
| M3 | Multiple regression | Limited financial information |
| M4 | Polynomial regression | Constant elasticity and global functional form |
| M5 | Regression splines | Global functional restrictions |
| M6 | Penalized splines | Uncontrolled functional complexity |
| M7 | Additive regression | Linearity of additional predictors |
| M8 | Parametric interactions | Constant responsiveness across firms |
| M9 | Nonlinear interactions | Parametric interaction restrictions |

This sequence is a candidate development framework
rather than a mandatory checklist.

Not every specification is nested within the preceding
specification.

Model comparisons must account for differences in
functional restrictions and predictor information.

A simpler model should be retained when additional
complexity is not justified.

---

## 17. Feature Development and Ablation

Functional flexibility and feature information must
be evaluated separately.

### 17.1 Candidate Feature Sets

| Feature set | Information |
|---|---|
| F0 | Revenue growth |
| F1 | Prior-period financial characteristics |
| F2 | Historical cost and revenue changes |
| F3 | Rolling averages and historical variability |
| F4 | Industry-relative financial information |

### 17.2 Functional Flexibility Experiment

Hold the predictor set fixed while varying the functional
specification.

This evaluates whether relaxing regression assumptions
improves generalization using the same information.

### 17.3 Feature Information Experiment

Hold the regression specification fixed while introducing
or removing feature groups.

This evaluates the incremental predictive information
provided by additional financial characteristics.

### 17.4 Fair Model Comparisons

Models should be evaluated on comparable observations
and validation periods.

When additional features change sample eligibility,
report:

- Changes in sample size.
- Changes in sample composition.
- Performance on a common evaluation sample.
- Performance under the intended missing-data policy.

Improvements resulting from changes in the evaluation
population must not be attributed solely to model
development.

---

## 18. R Implementation

Candidate R libraries include:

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

R responsibilities include:

- Reading validated financial datasets.
- Exploratory analysis.
- Statistical visualization.
- Regression estimation.
- Basis construction.
- Penalized estimation.
- Model diagnostics.
- Cross-validation.
- Statistical inference.
- Sensitivity analysis.

Financial extraction and accounting corrections remain
Python responsibilities.

All data-dependent preprocessing must occur within the
appropriate training procedure.

---

## 19. Expected Deliverables

Phase 5 should produce:

1. Exploratory financial analysis.
2. Statistical support diagnostics.
3. Reference prediction results.
4. Symmetric linear regression estimates.
5. Conventional asymmetric regression estimates.
6. Controlled multiple-regression comparisons.
7. Polynomial regression investigations.
8. Regression spline estimates.
9. Penalized spline estimates.
10. Effective degrees-of-freedom diagnostics.
11. Additive model estimates where justified.
12. Selected interaction estimates where justified.
13. Estimated cost-response functions.
14. Estimated cost elasticity functions.
15. Model diagnostics and reproducible R code.

Model development and assessment are iterative.

Phase 5 and the development-period components of Phase 6
may therefore overlap.

Final test evaluation remains prohibited until the
modeling procedure has been frozen.

See [Phase 6](phase6.md).