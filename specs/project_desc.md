# Project Description

## Working Title

Beyond Conventional Production Functions:
A Statistical Learning Approach to Economic Productivity

## Academic Information

- Course: Elements of Statistical Learning (553.634)
- Institution: Johns Hopkins University
- School: Whiting School of Engineering
- Department: Applied Mathematics and Statistics
- Semester: Fall 2026
- Author: Jonathan Ma
- License: MIT

---

## 1. Project Overview

This project investigates the extent to which conventional parametric
economic production functions adequately characterize the relationship
between productive inputs and economic output.

Traditional economic models impose assumptions concerning functional
form, input elasticities, substitutability, and returns to scale.
Although these assumptions facilitate estimation and interpretation,
they may restrict the model's ability to represent nonlinear and
heterogeneous economic relationships.

The objective is to investigate these restrictions using statistical
learning methods, beginning with an economically motivated linear
regression benchmark and progressively introducing alternative
modeling approaches with different levels of complexity and flexibility.

The project will evaluate whether relaxing conventional functional-form
assumptions provides meaningful improvements in predictive performance,
while examining the consequences for economic interpretation,
estimation stability, and model complexity.

The project is application-driven rather than algorithm-driven.
Statistical learning methods should address substantive limitations
of conventional economic specifications rather than serve solely as
an exercise in algorithm comparison.

---

## 2. Economic Motivation

A conventional production function represents economic output as a
function of productive inputs:

$$
Y = F(K,L),
$$

where:

- $Y$ denotes economic output.
- $K$ denotes capital input.
- $L$ denotes labor input.

A commonly used specification is the Cobb-Douglas production function:

$$
Y = AK^\alpha L^\beta,
$$

where $A$ represents productivity and $\alpha$ and $\beta$ represent
production elasticities under the structural economic model.

Taking logarithms gives:

$$
\log Y = \log A + \alpha \log K + \beta \log L.
$$

The Cobb-Douglas specification imposes constant input elasticities
and a particular relationship between productive inputs.

Under additional economic assumptions, the sum of the elasticities
characterizes returns to scale:

$$
\alpha + \beta
\begin{cases}
< 1 & \text{Decreasing returns to scale},\\
= 1 & \text{Constant returns to scale},\\
> 1 & \text{Increasing returns to scale}.
\end{cases}
$$

These restrictions provide economically interpretable benchmarks
against which more flexible statistical models can be evaluated.

However, observed economic relationships may vary across countries,
development levels, institutional environments, and time periods.

A conventional parametric specification may therefore fail to capture:

- Nonconstant input responsiveness.
- Nonlinear relationships.
- Interactions between productive inputs.
- Heterogeneity across economic environments.
- Differences in productivity relationships across time.

Statistical learning provides a framework for investigating these
possibilities without imposing the full functional structure of a
conventional production function.

The exact economic specification will be finalized after reviewing
the available data and establishing a defensible statistical
research design.

---

## 3. Research Questions

The primary research question is:

> To what extent does relaxing conventional production-function
> assumptions improve the empirical characterization and
> out-of-sample prediction of economic output?

Supporting research questions include:

1. How adequately does a conventional log-linear production function
   characterize observed input-output relationships?

2. Is there evidence of nonlinear relationships between productive
   inputs and economic output?

3. Do interactions between productive inputs provide meaningful
   explanatory or predictive information?

4. How does predictive performance change as model complexity and
   flexibility increase?

5. What tradeoffs arise between economic interpretability and
   predictive accuracy?

6. Which modeling approach provides the most appropriate balance
   between predictive performance, interpretability, and complexity?

Improved predictive performance from flexible models is not assumed
in advance.

Evidence that a conventional economic specification performs
comparably to more flexible alternatives is also a meaningful
research outcome.

---

## 4. Data

### 4.1 Prospective Data Source

The Penn World Table is a prospective primary data source.

It provides internationally comparable measures of economic output,
capital, employment, productivity, and related economic quantities.

Official source:

https://www.rug.nl/ggdc/productivity/pwt/

The final dataset version and variable definitions must be verified
against the original documentation before implementation.

Alternative public economic datasets may be considered if they
provide a more defensible or computationally manageable research
design.

Preference should be given to documented, research-ready datasets
that require minimal reconstruction.

### 4.2 Candidate Variables

Potential response variables include:

- Real economic output.
- Log real economic output.
- Output per worker.
- Other economically justified output measures.

Potential explanatory variables include:

- Capital stock or capital services.
- Employment.
- Hours worked.
- Human capital.
- Other documented productive inputs.
- Selected economic characteristics.

These are candidate variables rather than finalized model inputs.

The final response and predictor definitions must be determined
jointly to avoid mechanically induced relationships, circular
definitions, and inappropriate comparisons.

In particular, productivity measures constructed from output and
productive inputs must not automatically be included as independent
predictors.

### 4.3 Observation Structure

The data may take the form of a cross-sectional or country-year
panel dataset.

The observation structure should be selected according to the
research question, measurement consistency, available sample size,
and intended generalization task.

A panel structure should not be adopted solely because it increases
the number of observations.

The project should use the simplest observation structure that
supports a meaningful statistical analysis.

### 4.4 Data Feasibility

Before developing the modeling pipeline, establish:

- Clear response and predictor definitions.
- Measurement consistency.
- Appropriate units of measurement.
- Adequate sample size.
- Sufficient predictor variation.
- Acceptable missingness.
- Cross-sectional and temporal comparability.
- Appropriate empirical support for nonlinear modeling.
- A defensible validation design.
- Reproducible data acquisition.

The dataset must be evaluated independently of whether preliminary
model results support a desired economic conclusion.

Data feasibility should be established through a small number of
focused diagnostics rather than an extensive sequence of
developmental notebooks.

---

## 5. Statistical Modeling Framework

The modeling framework will contain a conventional linear regression
baseline and at least three distinct alternative modeling approaches.

The alternatives should span different levels of complexity,
flexibility, and interpretability.

The same underlying response definition and evaluation framework
must be maintained across the primary model comparison.

### 5.1 Baseline: Linear Regression

The primary benchmark will be an ordinary least squares regression
motivated by conventional production theory.

A candidate specification is

$$
\log Y_i =
\beta_0 +
\beta_K \log K_i +
\beta_L \log L_i +
\epsilon_i.
$$

Additional predictors may be included where economically justified.

The baseline analysis should examine:

- Coefficient estimates.
- Economic interpretation.
- Residual behavior.
- Functional-form adequacy.
- Heteroskedasticity.
- Multicollinearity.
- Influential observations.
- Relevant dependence structures.
- Predictive performance.

The baseline must be treated as a substantive economic model,
rather than merely a minimum-performance reference.

Its limitations should motivate the subsequent modeling approaches.

### 5.2 Alternative Modeling Approaches

The provisional modeling sequence consists of three distinct
alternatives to ordinary least squares.

#### Alternative 1: Regularized Regression

Regularized regression investigates whether controlling coefficient
magnitude improves estimation stability and generalization.

A candidate ridge regression objective is

$$
\widehat{\boldsymbol{\beta}}_\lambda
=
\arg\min_{\boldsymbol{\beta}}
\left\{
\sum_{i=1}^{n}
(y_i-\beta_0-\mathbf{x}_i^\top\boldsymbol{\beta})^2
+
\lambda\sum_{j=1}^{p}\beta_j^2
\right\}.
$$

An economically motivated expanded predictor space may include
polynomial terms and interactions.

Regularization is particularly relevant when these expansions
introduce correlated predictors or increase estimation variance.

Potential economic motivation includes the translog production
function:

$$
\begin{aligned}
\log Y_i ={}&
\beta_0
+\beta_K\log K_i
+\beta_L\log L_i\\
&+\frac{1}{2}\gamma_{KK}(\log K_i)^2\\
&+\frac{1}{2}\gamma_{LL}(\log L_i)^2\\
&+\gamma_{KL}\log K_i\log L_i
+\epsilon_i.
\end{aligned}
$$

This specification relaxes constant-elasticity assumptions while
retaining an economically motivated parametric structure.

Regularization should only be introduced if the final predictor
space provides a meaningful reason to investigate shrinkage.

#### Alternative 2: Generalized Additive Models

Generalized additive models investigate whether smooth nonlinear
relationships improve upon conventional parametric specifications.

A candidate specification is

$$
\log Y_i =
\beta_0 +
f_K(\log K_i) +
f_L(\log L_i) +
\epsilon_i.
$$

The smooth functions may be estimated using penalized regression
splines.

A representative penalized objective is

$$
\sum_{i=1}^{n}
\left[
y_i-\beta_0-\sum_{j=1}^{p}f_j(x_{ij})
\right]^2
+
\sum_{j=1}^{p}
\lambda_j
\int [f_j''(t)]^2\,dt.
$$

The smoothing parameters regulate the tradeoff between fidelity
to the observed data and functional complexity.

This approach provides a direct framework for investigating
departures from constant input responsiveness.

Selected smooth interactions may be considered where supported
by the available data.

#### Alternative 3: Tree-Based Regression

Tree-based regression investigates whether more flexible interaction
structures and heterogeneous relationships provide additional
predictive information.

Potential approaches include:

- Regression trees.
- Random forests.
- Gradient-boosted regression trees.

The final tree-based method should be selected according to sample
size, computational requirements, interpretability, and relevance
to the research question.

Tree-based methods provide a useful contrast to global parametric
models and smooth additive models because they can represent
conditional relationships through recursive partitioning.

The primary comparison should include a selected tree-based
approach rather than an unnecessarily large collection of ensembles.

### 5.3 Model Progression

The provisional modeling framework is:

| Model | Primary Motivation |
|---|---|
| Ordinary least squares | Conventional economic benchmark |
| Regularized regression | Shrinkage and estimation stability |
| Generalized additive model | Smooth nonlinear relationships |
| Tree-based regression | Flexible interactions and heterogeneity |

The precise alternatives remain subject to data feasibility.

Different hyperparameter settings of the same modeling approach
should not be treated as separate methodological contributions.

Additional models may be considered if they provide a clear
statistical or economic benefit.

Model development should prioritize understanding a small number
of distinct approaches rather than maximizing the number of
implemented algorithms.

---

## 6. Economic Interpretation

The project should investigate what the fitted models imply about
observed economic relationships.

For a differentiable conditional regression function

$$
m(k,l) =
\mathbb{E}[\log Y\mid\log K=k,\log L=l],
$$

local input responsiveness can be characterized by

$$
\eta_K(k,l)
=
\frac{\partial m(k,l)}{\partial k}
$$

and

$$
\eta_L(k,l)
=
\frac{\partial m(k,l)}{\partial l}.
$$

Under a conventional log-linear regression, these quantities are
constant:

$$
\eta_K(k,l)=\beta_K,
\qquad
\eta_L(k,l)=\beta_L.
$$

More flexible models allow these conditional relationships to
vary across the predictor space.

Potential interpretation tools include:

- Regression coefficient estimates.
- Estimated smooth functions.
- Local derivatives.
- Partial dependence.
- Accumulated local effects.
- Interaction visualizations.
- Residual diagnostics.
- Effective degrees of freedom.
- Model-specific complexity measures.

Interpretation tools must be appropriate for the fitted model
and the dependence structure of the predictors.

Estimated functions and derivatives should be interpreted within
regions of adequate empirical support.

Conditional regression derivatives must not automatically be
interpreted as causal effects or structural production elasticities.

---

## 7. Statistical Learning Foundations

The project is grounded in the statistical learning framework
presented in The Elements of Statistical Learning by Hastie,
Tibshirani, and Friedman.

Relevant concepts include:

- Supervised learning.
- Expected prediction error.
- Linear regression.
- Bias-variance tradeoff.
- Shrinkage and regularization.
- Basis expansions.
- Regression splines.
- Smoothing splines.
- Effective degrees of freedom.
- Generalized additive models.
- Recursive partitioning.
- Ensemble learning.
- Cross-validation.
- Model assessment and selection.

Relevant textbook chapters include:

- Chapter 2: Overview of Supervised Learning.
- Chapter 3: Linear Methods for Regression.
- Chapter 5: Basis Expansions and Regularization.
- Chapter 7: Model Assessment and Selection.
- Chapter 8: Model Inference and Averaging.
- Chapter 9: Additive Models, Trees, and Related Methods.
- Chapter 10: Boosting and Additive Trees.
- Chapter 15: Random Forests.

The selected methodology should demonstrate an understanding of
the underlying statistical principles, not simply familiarity
with software implementations.

For each modeling approach, document:

- The statistical motivation.
- The mathematical formulation.
- The assumptions being imposed or relaxed.
- The fitting procedure.
- The role of hyperparameters.
- The interpretation of model complexity.
- The principal advantages and limitations.

Only chapters and concepts relevant to the final analysis need
to be discussed in detail.

---

## 8. Computational Workflow

The project uses a Python and R workflow with a strict separation
between Python data preparation and exploration and R statistical modeling.

### 8.1 Python: Data Engineering, Exploration, and Dashboard

Python prepares reproducible, validated datasets, explores training data,
and displays the analysis in a dashboard.

Responsibilities include:

- Data acquisition.
- Raw data storage.
- Schema inspection.
- Data cleaning.
- Data integration, if necessary.
- Variable construction.
- Missingness diagnostics.
- Data integrity checks.
- Sample eligibility.
- Data provenance.
- Exporting analysis-ready datasets.
- Training-data plots and descriptive summaries.
- Dashboard display of R-generated diagnostics and model comparisons.

Python notebooks may be used for focused data-quality diagnostics
and feasibility assessment.

R computes all model fits, diagnostics, tuning results, and performance
comparisons that the dashboard displays.

Potential dependencies include:

- pandas
- numpy
- requests
- pyarrow
- openpyxl
- jupyter

Additional dependencies should only be introduced when necessary.

### 8.2 R: Statistical Analysis

R is responsible for all substantive statistical analysis.

Responsibilities include:

- Data partitioning.
- Model-specific preprocessing.
- Baseline regression.
- Regression diagnostics.
- Alternative statistical learning models.
- Cross-validation.
- Hyperparameter tuning.
- Out-of-sample evaluation.
- Model interpretation.
- Statistical uncertainty assessment.
- Analytical visualization.
- Final results generation.

Potential R packages include:

- tidyverse
- arrow
- tidymodels
- glmnet
- splines
- mgcv
- rpart
- ranger
- broom
- patchwork
- knitr

The final package selection should reflect the actual modeling
approaches rather than introduce unnecessary dependencies.

Base R functionality should be preferred where it provides
a sufficiently clear and reproducible implementation.

### 8.3 Python-to-R Interface

Python will export validated datasets in documented, interoperable
formats such as CSV or Parquet.

Each exported dataset should be accompanied by:

- A data dictionary.
- Source information.
- Variable definitions.
- Measurement units.
- Sample eligibility criteria.
- Relevant preprocessing documentation.

R should consume the Python-generated dataset without silently
changing the underlying observation definitions.

Data engineering transformations that do not estimate parameters
from the sample may be implemented in Python.

Data-dependent modeling transformations must be estimated in R
using the appropriate training observations.

These include:

- Standardization.
- Imputation.
- Feature selection.
- Data-dependent basis construction.
- Dimensionality reduction.
- Hyperparameter selection.

The same data-cleaning logic should not be independently
duplicated across Python and R.

### 8.4 Quarto Integration

Quarto will serve as the primary research communication and
report-generation environment.

The final analysis should be reproducible through a combination
of Python data preparation, modular R scripts, and Quarto
documents.

The Quarto document should consume validated data and reproducible
analytical results rather than contain an unnecessarily large
data engineering pipeline.

Figures, tables, and model summaries should be generated directly
from the analysis wherever practical.

The presentation and final report should draw from a shared
analytical workflow to maintain consistency between reported
results.

---

## 9. Statistical Validity

Statistical validity takes precedence over implementation progress.

The project must establish:

- A clearly defined statistical question.
- A defensible observation unit.
- A clearly defined response.
- Economically meaningful predictors.
- Consistent measurement definitions.
- Adequate empirical support.
- An explicit generalization objective.
- An appropriate validation design.
- A documented treatment of missing observations.
- An understanding of major sources of dependence and bias.

For economic data, particular attention should be paid to:

- Within-country dependence.
- Temporal dependence.
- Cross-country heterogeneity.
- Common economic shocks.
- Nonstationarity.
- Unobserved productivity differences.
- Simultaneity and endogeneity.
- Measurement error.
- Mechanical relationships between variables.
- Selection bias.
- Retrospective data revisions.

The project should distinguish between:

- Descriptive conditional relationships.
- Predictive relationships.
- Structural economic parameters.
- Causal effects.

The primary analysis is intended to investigate statistical
relationships and predictive generalization.

Structural or causal interpretations require additional
identification assumptions and should not be made solely on
the basis of regression estimates.

A flexible statistical model cannot resolve an invalid measurement
definition or an unidentified economic relationship.

---

## 10. Model Assessment

### 10.1 Generalization Objective

The intended generalization task must be defined before substantive
model development.

Potential objectives include:

- Prediction for previously unobserved countries.
- Prediction for future economic periods.
- Prediction for new observations within a defined population.

These objectives are distinct and may require different validation
strategies.

The final design should identify one primary generalization
objective.

### 10.2 Data Partitioning

The analysis will use a common held-out test dataset for the
primary model comparison.

Depending on the observation structure, appropriate partitioning
strategies may include:

- Cross-sectional holdout.
- Grouped partitioning by country.
- Chronological partitioning.
- Expanding-window validation.

Random observation-level partitioning should not be used by
default when repeated observations or temporal dependence
are present.

The test dataset must not be used to estimate preprocessing
parameters, select predictors, tune models, or repeatedly
revise model specifications.

### 10.3 Hyperparameter Selection

Hyperparameters should be selected using the training data and
an appropriate cross-validation procedure.

The tuning process must document:

- The hyperparameter being selected.
- Its statistical interpretation.
- The candidate tuning range.
- The rationale for the tuning range.
- The resampling design.
- The selection criterion.
- The final selected value.

Tuning grids should be computationally manageable and
methodologically justified.

Large or arbitrary hyperparameter searches should be avoided.

### 10.4 Evaluation Metrics

Potential primary and secondary evaluation metrics include:

- Mean squared error.
- Root mean squared error.
- Mean absolute error.
- Out-of-sample R-squared.

The primary metric should be selected before final model
comparison.

All models should be evaluated using the same response scale
and held-out observations.

If the response is transformed, the interpretation of prediction
errors must reflect that transformation.

Any evaluation on the original output scale must account for
the implications of back-transforming predictions.

### 10.5 Complexity and Interpretability

Predictive performance should be evaluated alongside:

- Model complexity.
- Estimation stability.
- Interpretability.
- Computational requirements.
- Economic usefulness.

The final recommendation should not automatically select the
model with the smallest numerical prediction error.

Small predictive improvements may not justify substantially
greater complexity or reduced interpretability.

### 10.6 Final Evaluation

Model specifications should be finalized using training-based
evidence before the common test evaluation.

The initial presentation should therefore be based on a coherent
and substantially completed modeling workflow.

Subsequent feedback may motivate additional diagnostics,
interpretation, or methodological improvements.

If feedback motivates changes to the fitted models after test
results have been examined, those changes must be documented.

Repeated evaluation on an already examined test set must not
be represented as independent confirmatory evidence.

---

## 11. Analytical Visualization

Visualizations should communicate substantive statistical
findings rather than serve as decorative additions.

Potential visualizations include:

### Exploratory Analysis

- Response and predictor distributions.
- Input-output scatterplots.
- Log-scale relationships.
- Correlation summaries.
- Cross-sectional heterogeneity.
- Temporal patterns, where applicable.

### Baseline Analysis

- Observed versus fitted values.
- Residual versus fitted plots.
- Relevant regression diagnostics.
- Coefficient estimates and uncertainty.

### Alternative Models

- Estimated nonlinear response functions.
- Regularization paths.
- Cross-validation error curves.
- Smooth functions and uncertainty.
- Interaction visualizations.
- Model-specific complexity diagnostics.

### Model Comparison

- Compact predictive performance summaries.
- Observed versus predicted values.
- Prediction error distributions.
- Performance versus complexity comparisons.

All figures must have interpretable labels, documented units,
and clearly defined statistical quantities.

Uncertainty intervals should only be displayed when their
construction and interpretation can be explained.

The final presentation and report should use selected figures
rather than reproduce every exploratory diagnostic.

---

## 12. Repository Structure

The repository should remain compact and modular.

    project/
    ├── README.md
    ├── LICENSE
    ├── .gitignore
    ├── requirements.txt
    ├── specs/
    │   ├── project_description.md
    │   ├── research_design.md
    │   ├── data_specification.md
    │   ├── statistical_methodology.md
    │   └── evaluation_protocol.md
    ├── code/
    │   ├── python/
    │   │   ├── notebooks/
    │   │   └── pipeline/
    │   └── r/
    │       ├── notebooks/
    │       └── scripts/
    ├── data/
    │   ├── raw/
    │   ├── processed/
    │   └── metadata/
    ├── results/
    │   ├── figures/
    │   ├── tables/
    │   └── models/
    ├── presentation/
    └── report/

The specifications directory serves as the source of truth for
research design and implementation decisions.

The root README should provide a concise project overview and
reproduction instructions.

Detailed research definitions and methodological decisions
should reside in the corresponding specifications.

Directories and files should be created as needed rather than
populated with unnecessary placeholders.

---

## 13. Implementation Plan

Implementation should proceed through a small number of focused
phases.

The objective is to reach a statistically valid modeling dataset
quickly, leaving sufficient time for substantive statistical
analysis and interpretation.

### Phase 0: Research Design and Feasibility

- Review the candidate dataset and its documentation.
- Establish the economic research question.
- Identify the response and predictors.
- Define the observation unit.
- Investigate measurement validity.
- Establish the generalization objective.
- Select the provisional modeling framework.
- Determine whether the project is feasible.

Expected outcome:

A defensible research design and an approved candidate dataset.

Do not proceed with extensive infrastructure development until
the core statistical question is established.

### Phase 1: Python Data Preparation

- Acquire the source data.
- Inspect the schema and variable definitions.
- Construct the analysis dataset.
- Resolve documented data-quality issues.
- Assess missingness and eligibility.
- Validate transformations.
- Export the analysis-ready dataset.
- Document provenance.

Expected outcome:

A reproducible, validated dataset ready for statistical analysis
in R.

Data preparation should be consolidated into a small number of
notebooks or scripts.

### Phase 2: Training-Data Exploration and R Baseline

- Load the finalized dataset.
- Establish the data partitions.
- Conduct training-based exploratory analysis.
- Fit the conventional economic benchmark.
- Interpret the fitted coefficients.
- Examine regression diagnostics.
- Identify limitations of the baseline specification.

Expected outcome:

A properly fitted and interpreted economic benchmark that
motivates the alternative modeling approaches.

### Phase 3: Alternative Models

- Implement the selected regularized regression approach.
- Implement the selected additive modeling approach.
- Implement the selected tree-based approach.
- Establish appropriate tuning procedures.
- Conduct training-based model assessment.
- Examine fitted relationships and model complexity.
- Finalize the primary model specifications.

Expected outcome:

A coherent set of distinct statistical learning models fitted
under a common evaluation framework.

### Phase 4: Evaluation and Presentation

- Evaluate the finalized models.
- Compare predictive performance.
- Examine interpretability and complexity.
- Identify the principal economic and statistical findings.
- Generate selected figures and tables.
- Prepare the research presentation.

Expected outcome:

A concise, interpretable presentation supported by reproducible
statistical results.

The primary modeling workflow should be substantially complete
by this stage.

### Phase 5: Final Analysis and Report

- Incorporate relevant presentation feedback.
- Refine diagnostics and interpretation.
- Conduct justified sensitivity analyses.
- Document any methodological changes.
- Finalize the model comparison.
- Develop the independent statistical learning study component.
- Generate the final Quarto report.
- Verify computational reproducibility.

Expected outcome:

A complete research report supported by documented source data,
reproducible code, and interpretable statistical results.

---

## 14. Independent Statistical Learning Study

A separate conceptual study component will investigate a
selected statistical learning topic in greater depth.

Potential topics include:

- Effective degrees of freedom in smoothing splines.
- The bias-variance tradeoff.
- Regularization and shrinkage.
- The geometry of ridge regression.
- Smoothing parameters and functional complexity.
- Expected prediction error and conditional risk.
- The relationship between model flexibility and generalization.

The selected topic may complement the production-function
analysis but does not need to depend on the economic dataset.

The study should prioritize conceptual understanding, mathematical
intuition, and clear communication.

Potential approaches include a worked mathematical example,
simulation, original visualization, or interactive demonstration.

The final topic and communication format will be determined
separately from the primary empirical analysis.

---

## 15. Implementation Principles

The following principles apply throughout development:

1. Statistical validity before implementation.

2. Research questions before model selection.

3. Economic motivation before statistical flexibility.

4. Prefer documented, research-ready datasets.

5. Establish feasibility before developing infrastructure.

6. Keep data engineering proportional to the research objective.

7. Use Python for data preparation, exploratory analysis, and the dashboard.

8. Use R for partitioning, modeling, diagnostics, tuning, and evaluation.

9. Maintain a common evaluation framework across models.

10. Justify all substantive preprocessing and modeling decisions.

11. Do not introduce arbitrary thresholds, exclusions, or
    transformations without justification.

12. Do not use held-out test observations for model development.

13. Avoid unnecessary algorithm comparisons.

14. Avoid unnecessary notebooks and redundant validation cycles.

15. Introduce complexity only when it addresses a meaningful
    statistical or economic question.

16. Prefer interpretable models when predictive performance
    is comparable.

17. Preserve source data and document transformations.

18. Maintain consistency between specifications, code, figures,
    presentation results, and the final report.

19. Do not make claims that cannot be supported by the data
    or explained through the statistical methodology.

20. Stop or revise the project if its statistical foundations
    cannot be established within a reasonable scope.

---

## 16. Expected Deliverables

The completed project should contain:

- A documented economic research design.
- A reproducible Python data preparation workflow.
- Original source data and a validated analysis dataset.
- Data definitions and provenance documentation.
- A Python exploratory analysis and dashboard.
- An interpretable linear regression benchmark.
- At least three distinct alternative modeling approaches.
- A documented tuning and validation framework.
- A common held-out model comparison.
- Economic and statistical interpretation.
- Selected analytical figures and tables.
- A research presentation.
- A Quarto-based final research report.
- An independent statistical learning study component.
- Instructions for reproducing the analysis.

All substantive results should be traceable to the underlying
data and analytical code.

---

## 17. Definition of Success

The project is successful if it provides a statistically defensible,
economically interpretable, and reproducible investigation of
conventional production-function assumptions.

The analysis should demonstrate:

- Understanding of conventional economic specifications.
- Correct application of statistical learning methods.
- Appropriate model fitting and validation.
- Thoughtful comparison across different levels of flexibility.
- Understanding of the bias-variance tradeoff.
- Clear interpretation of empirical results.
- Awareness of statistical and economic limitations.
- Effective communication of the main findings.

Success does not require flexible statistical learning models
to outperform conventional economic models.

The contribution lies in systematically investigating
functional-form restrictions, quantifying the consequences of
additional flexibility, and establishing which modeling approach
is most appropriate for the empirical research question.

Statistical learning should be presented as a framework for
investigating substantive economic questions rather than as
a collection of predictive algorithms.

# Repository Structure:

`code/notebooks/`: For investigative materials, ie python and R notebooks or display of plots and results
`code/dashboard/`: For the display dashboard
`code/pipeline/`: For finalized code executables, including R and python
`data/processed/`: for storing cleaned data
`data/raw/`: For storing raw data
`docs/paper/`: For storing the resulting Quarto R document
`docs/pre`: For storing the tex presentation
`specs/presentation.md`: Presentation requirements
`specs/project_desc.md`: A description of what I want to complete in this project
`specs/report.md`: Report requirements