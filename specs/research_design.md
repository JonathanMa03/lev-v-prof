# Chilean firm production research design

## Research question

Does separating skilled and unskilled labor improve prediction of value added for unseen firms, and do flexible models improve prediction further?

## Data and target

Use the ENIA sectoral subsample bundled as `chilean` in the pinned [prodest 1.0.2 source package](https://cran.r-project.org/package=prodest). Its [data documentation](https://cran.r-project.org/web/packages/prodest/refman/prodest.html#chilean) describes 2,544 firm-year rows from 1996–2006. The archive contains 497 unique firms.

| Field | Use |
| --- | --- |
| `Y` | Logged value added, the response |
| `sX` | Logged capital |
| `fX1`, `fX2` | Logged skilled and unskilled labor. Exponentiate before adding to construct total employment. Skilled share is skilled labor divided by total labor. |
| `inv` | Logged investment from the same firm's immediately preceding calendar year |
| `idvar`, `timevar` | Firm identifier for splitting and year for a common time control |

Interpret the labor columns as natural logs of comparable quantities, following the package documentation. The public documentation does not detail zero handling in the original survey preprocessing. The analysis uses the bundled log values as supplied. Exclude contemporaneous materials because accounting overlap with value added could obscure the interpretation. The lag requires a preceding-year firm record, so every model uses the common sample of 1,944 eligible firm-years from 401 firms. Never substitute the previous available row when years are nonconsecutive. The evaluation applies to firms with usable prior investment.

## Model comparison

Include year as a factor in each candidate. The task predicts value added for an unseen firm in one of the observed years given its inputs. This is a predictive exercise with no causal interpretation of slopes.

| Model | Specification and question |
| --- | --- |
| Cobb–Douglas OLS | Log capital and log total labor. How much can the two core inputs predict? |
| Split-labor Cobb–Douglas | Replace log total labor with separate log skilled and log unskilled labor terms. Keep log capital and year. Does allowing different labor elasticities help prediction? |
| Additive GAM | Fit a penalized univariate smooth for log capital, log total labor, skilled share, and lagged log investment. |
| Regression tree | Split on the same inputs available to the GAM and year. The split structure can represent interactions. |

The two Cobb–Douglas fits differ only in how they represent labor. The GAM and tree also use prior investment, so their comparison with CD reflects differences in both inputs and functional form.

## Validation

Use seed 634 and reserve 80 complete firms. Assign the other 321 firms to five folds balanced by firm count. Every model uses the same training and validation rows. The common primary metric is pooled out-of-fold firm-year RMSE in log value added. MAE is secondary. Firms with more eligible years contribute more prediction rows. The reported training CV scores for selected settings are tuning scores.

Use an 11-year source panel with the first eligible prior-investment target year in 1997. All fitting folds have examples of all eligible years. Each investment lag comes from the same firm. In the tree, year is offered as a split predictor.

Use fixed specifications for both Cobb–Douglas regressions. Tune GAM basis size over 4, 6, and 8, with REML smoothing within each fit. Tune tree depth over 2 through 6 with a fixed minimum leaf size of 15 firm-years. Refit each selected specification using all 321 development firms. Evaluate RMSE and MAE on the same 80 held-out firms. Record model choice based on training CV before looking at test scores. The holdout was previously used in this project. This revision evaluates the models on the same firms for a paired comparison, without claiming fresh external validation.

## Final report extensions

Use the previous calendar year's log value added as a predictor when it would
be known at prediction time. Retain the presentation firm split and evaluate
every model on the same eligible rows. Add a linear history term to Cobb–Douglas
and compare four GAMs crossing history availability with a capital-by-skilled-share
tensor-product interaction. Neither interaction margin replaces its main effect.
Use a history-enabled random forest as a third distinct modeling approach
alongside the GAM and single tree. Tune the forest's split candidate count on
the same five firm-grouped folds.
