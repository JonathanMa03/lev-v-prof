# Research design and data specification

Does relaxing constant input responsiveness improve prediction of contemporaneous output for countries withheld from training? Use the latest year in the pinned PWT 11.0 release, 2023. A cross-section uses the publisher's current-PPP measures at one point in time and avoids training on other years of the same country. Each eligible country receives equal weight. The target is interpolation across comparable economies in the same year. Geographic or future-period generalization would require a different split.

| Role | PWT field | Definition in workbook legend |
| --- | --- | --- |
| Response | `cgdpo` | Output-side real GDP at current PPPs, millions of 2021 US dollars |
| Capital input | `cn` | Capital stock at current PPPs, millions of 2021 US dollars |
| Labor input | `emp` | Persons engaged, in millions |

Source and license are available from the [University of Groningen release page](https://www.rug.nl/ggdc/productivity/pwt/?lang=en) and [Dataverse record](https://doi.org/10.34894/FABVLR). Variable definitions were checked against the official workbook's Legend sheet. Use natural logs of aggregate levels across all models. Require positive, finite values for each measure. Of 185 countries, five lack capital stock and six lack employment, with one overlapping exclusion. The resulting 175 observations have positive output and inputs. Capital services, hours, human capital, and productivity indices are outside this specification. Capital stock proxies for productive capital and headcount proxies for labor input. The complete-case sample can underrepresent economies with limited data coverage.

## Validation and tuning

Seed 634 fixes an 80/20 country split after sorting by country code (140 training, 35 test). All tuning uses common five-fold training CV and pooled validation RMSE. Refit the selected specification on all training rows and evaluate once on the common test set. Report RMSE as primary and MAE and test R² as secondary. The test R² reference is the training-mean predictor. Errors are log-output differences. Country relationships and the single split limit how much precision we can attach to small metric differences.

| Model | Fit and tuning rationale |
| --- | --- |
| Cobb–Douglas OLS | Estimate a global intercept and slopes for log capital and log labor. The slopes are constant conditional log–log associations. |
| Translog ridge | Add both squared terms and an interaction to allow varying slopes. Center the raw log inputs and standardize the expanded columns on each fitting fold. Minimize mean squared error plus λ times the sum of squared standardized coefficients with a free intercept. Half-decade steps from 10⁻⁵ to 1 span weak to substantial shrinkage. Curvature and interaction terms can be correlated with one another. |
| Additive GAM | Fit thin-plate smooths with smoothing estimated by REML inside each fit. Compare per-term basis dimensions 4, 6, and 8 to vary the maximum complexity while keeping each basis small relative to the training size. Additivity permits nonlinear slopes and rules out interactions. |
| Regression tree | Fit squared-error splits with depth caps 2 through 6, a minimum leaf size of five, and a zero complexity threshold. The depth caps span coarse to more detailed partitions while the minimum leaf size curbs small terminal groups. |

Compare OLS fitted vs residuals and Cook's distance, assess variance patterns with a studentized Breusch–Pagan statistic, and inspect VIF for the two inputs. Report normal-approximation HC3 intervals for coefficients and their sum. The models estimate conditional associations and can reflect omitted productivity, joint input choices, measurement differences, and shared country characteristics. Interpret the sum of OLS slopes as a returns-to-scale benchmark under structural production assumptions. Treat local slopes at observed pairs as descriptive, especially for sparse combinations of correlated inputs.

## First run

OLS estimates are about 0.783 for capital and 0.230 for labor. Their sum is 1.013 with a 95% HC3 interval of 0.984–1.041. The studentized Breusch–Pagan statistic is 10.03 (p ≈ 0.007) and the input VIF is 3.11. The GAM fits almost one effective degree of freedom per input. Ridge reduces held-out RMSE from 0.4082 to 0.4065, with slightly higher MAE (0.2818 vs 0.2773) and higher training CV RMSE (0.4522 vs 0.4464). The tree has test RMSE 0.6474. OLS is the provisional recommendation given the small ridge improvement on the primary metric, the CV and MAE results, and the interpretability of two constant slopes.

The test set has been inspected for this first run. Document any subsequent model changes and treat comparison on these same countries as exploratory.

## Explain the comparison

- **Why these inputs?** Output-side GDP addresses productive capacity. Capital stock and employment are documented proxies for the two inputs in Cobb–Douglas. The same two inputs enter every model, so flexibility drives the specification comparison.
- **What does each alternative test?** Translog ridge adds curvature and an interaction with shrinkage. The additive GAM lets each input have its own smooth response. The regression tree replaces the global surface with piecewise-constant predictions and allows interactions through its split paths.
- **What do the checks support?** The training-only unpenalized translog scores 0.4551 in CV, compared with 0.4522 for tuned ridge and 0.4464 for OLS. The descriptive paired holdout bootstrap puts the ridge-minus-OLS RMSE difference of −0.0017 in a percentile interval of about −0.0227 to 0.0132. That interval conditions on the fitted models and an independent-country resampling assumption.
- **What can we conclude?** For same-year prediction from these two aggregate inputs, OLS gives a useful balance of accuracy and interpretability. The fitted slopes describe country-level associations. The design does not identify the effects of increasing either input or establish forecasting performance.
