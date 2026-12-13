# Fit on development firms, then score each final model on the common holdout.
library(mgcv)
library(rpart)

panel <- read.csv("data/processed/chilean_firms.csv")
partitions <- read.csv("results/tables/partitions.csv")
stopifnot(!anyDuplicated(partitions$firm), setequal(panel$firm, partitions$firm))
data <- merge(panel, partitions, by = "firm", sort = TRUE)
stopifnot(all(data$split %in% c("train", "test")),
          !anyDuplicated(data[c("firm", "year")]))
data$year <- factor(data$year)
train <- data[data$split == "train", ]
test <- data[data$split == "test", ]
stopifnot(!any(train$firm %in% test$firm), all(is.na(test$fold)),
          !anyNA(train$fold), identical(sort(unique(train$fold)), 1:5))
for (fold in 1:5) {
  stopifnot(all(table(train$year[train$fold != fold]) > 0))
}

baseline <- log_value_added ~ log_capital + log_labor + year
split_labor <- log_value_added ~ log_capital + log_skilled_labor + log_unskilled_labor + year
tree_formula <- update(baseline, . ~ . + skilled_share + lag_log_investment)

fit_linear <- function(rows, formula) lm(formula, data = rows)
fit_gam <- function(rows, value, use_history = FALSE, use_interaction = FALSE) {
  formula <- log_value_added ~ s(log_capital, k = value) + s(log_labor, k = value) +
    s(skilled_share, k = value) + s(lag_log_investment, k = value) + year
  if (use_history) formula <- update(formula, . ~ . + s(lag_log_value_added, k = value))
  if (use_interaction) {
    formula <- update(formula, . ~ . + ti(log_capital, skilled_share, k = c(4, 4)))
  }
  gam(formula, data = rows, method = "REML")
}
fit_tree <- function(rows, value) {
  rpart(tree_formula, data = rows, method = "anova",
        control = rpart.control(cp = 0, minbucket = 15, maxdepth = value, xval = 0))
}
fit_forest <- function(rows, value) {
  set.seed(634)
  randomForest::randomForest(update(tree_formula, . ~ . + lag_log_value_added),
                             data = rows, mtry = value, ntree = 500, nodesize = 10)
}
candidates <- list(
  "Cobb-Douglas OLS" = list(grid = "Total employment",
                           fit = function(rows, value) fit_linear(rows, baseline)),
  "Split-labor Cobb-Douglas" = list(grid = "Skilled and unskilled labor",
                                  fit = function(rows, value) fit_linear(rows, split_labor)),
  "Additive GAM" = list(grid = c(4, 6, 8), fit = fit_gam),
  "CD + prior value added" = list(grid = "Linear history term",
                                 fit = function(rows, value) {
                                   fit_linear(rows, update(baseline, . ~ . + lag_log_value_added))
                                 }),
  "GAM + interaction" = list(grid = c(4, 6, 8),
                             fit = function(rows, value) fit_gam(rows, value, use_interaction = TRUE)),
  "GAM + prior value added" = list(grid = c(4, 6, 8),
                                  fit = function(rows, value) fit_gam(rows, value, use_history = TRUE)),
  "GAM + history + interaction" = list(grid = c(4, 6, 8),
    fit = function(rows, value) fit_gam(rows, value, use_history = TRUE, use_interaction = TRUE)),
  "Regression tree" = list(grid = 2:6, fit = fit_tree),
  "Random forest + history" = list(grid = c(2, 4, 6), fit = fit_forest)
)

score_training <- function(name, candidate) {
  values <- candidate$grid
  out <- matrix(NA_real_, nrow(train), length(values))
  for (fold in 1:5) {
    validation <- train$fold == fold
    fitting <- train[!validation, ]
    assessment <- train[validation, ]
    for (i in seq_along(values)) {
      fit <- candidate$fit(fitting, values[i])
      out[validation, i] <- predict(fit, newdata = assessment)
    }
  }
  stopifnot(all(is.finite(out)))
  errors <- train$log_value_added - out
  data.frame(model = name, setting = as.character(values),
             cv_rmse = sqrt(colMeans(errors^2)), cv_mae = colMeans(abs(errors)))
}

tuning <- do.call(rbind, Map(score_training, names(candidates), candidates))
selected <- do.call(rbind, lapply(names(candidates), function(name) {
  rows <- tuning[tuning$model == name, ]
  rows[which.min(rows$cv_rmse), ]
}))
selected <- selected[order(selected$cv_rmse), ]
dir.create("results/tables", recursive = TRUE, showWarnings = FALSE)
dir.create("results/models", recursive = TRUE, showWarnings = FALSE)
export <- function(rows, name) {
  write.csv(rows, file.path("results/tables", paste0(name, ".csv")), row.names = FALSE)
}
export(tuning, "tuning")
export(selected, "selected")

fits <- lapply(names(candidates), function(name) {
  candidate <- candidates[[name]]
  value <- selected$setting[match(name, selected$model)]
  if (is.numeric(candidate$grid)) value <- as.numeric(value)
  list(model = candidate$fit(train, value), setting = value)
})
names(fits) <- names(candidates)
saveRDS(fits, "results/models/fits.rds")
prediction <- do.call(rbind, lapply(names(fits), function(name) {
  fit <- fits[[name]]
  predicted <- predict(fit$model, newdata = test)
  data.frame(model = name, firm = test$firm, year = test$year,
             observed = test$log_value_added, predicted = as.numeric(predicted))
}))
stopifnot(all(is.finite(prediction$predicted)),
          !anyDuplicated(prediction[c("model", "firm", "year")]),
          all(table(prediction$model) == nrow(test)))
prediction$error <- prediction$observed - prediction$predicted
metrics <- aggregate(cbind(square = prediction$error^2, absolute = abs(prediction$error)),
                     list(model = prediction$model), mean)
metrics <- transform(metrics, rmse = sqrt(square), mae = absolute)
metrics <- metrics[match(selected$model, metrics$model), c("model", "rmse", "mae")]
export(prediction, "test_predictions")
export(metrics, "test_metrics")

baseline_fit <- fits[["Cobb-Douglas OLS"]]$model
split_labor_fit <- fits[["Split-labor Cobb-Douglas"]]$model
coefficient_table <- function(fit) data.frame(term = names(coef(fit)), estimate = unname(coef(fit)))
export(coefficient_table(baseline_fit), "baseline_coefficients")
export(coefficient_table(split_labor_fit), "split_labor_coefficients")
export(data.frame(firm = train$firm, year = train$year, fitted = fitted(baseline_fit),
                  residual = residuals(baseline_fit), cooks_distance = cooks.distance(baseline_fit)),
       "baseline_diagnostics")
# Test whether squared residuals vary with the inputs after year adjustment.
# Aggregate estimating scores by firm to allow within-firm dependence.
auxiliary <- lm(I(residuals(baseline_fit)^2) ~ log_capital + log_labor + year, data = train)
aux_design <- model.matrix(auxiliary)
bread <- solve(crossprod(aux_design))
firm_scores <- rowsum(aux_design * residuals(auxiliary), train$firm)
cluster_cov <- bread %*% crossprod(firm_scores) %*% bread
input_terms <- match(c("log_capital", "log_labor"), names(coef(auxiliary)))
input_slopes <- coef(auxiliary)[input_terms]
wald <- drop(crossprod(input_slopes, solve(cluster_cov[input_terms, input_terms], input_slopes)))
export(data.frame(
  test = c("Firm-clustered residual variance Wald", "Shapiro-Wilk IID reference"),
  p_value = c(pchisq(wald, df = length(input_terms), lower.tail = FALSE),
              shapiro.test(residuals(baseline_fit))$p.value),
  reference_threshold = 0.05
), "baseline_diagnostic_tests")
gam_summary <- summary(fits[["Additive GAM"]]$model)$s.table
export(data.frame(term = rownames(gam_summary), edf = gam_summary[, "edf"]), "gam_complexity")
export(data.frame(leaves = sum(fits[["Regression tree"]]$model$frame$var == "<leaf>")),
       "tree_complexity")
export(data.frame(split = c("train", "test"), firms = c(length(unique(train$firm)), length(unique(test$firm))),
                  firm_years = c(nrow(train), nrow(test))), "sample")
print(selected, row.names = FALSE)
print(metrics, row.names = FALSE)
capture.output(sessionInfo(), file = "results/r_session.txt")
