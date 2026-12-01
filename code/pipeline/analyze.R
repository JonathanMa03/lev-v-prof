# Run from the repository root.
## ---- modeling-packages
library(mgcv)
library(rpart)

## ---- standalone-partitions
source("code/pipeline/partition.R")

## ---- fit-baseline
baseline_formula <- log_output ~ log_capital + log_labor
baseline <- lm(baseline_formula, data = train)

## ---- translog-ridge
translog_basis <- function(rows, center) {
  k <- rows$log_capital - center[1]
  l <- rows$log_labor - center[2]
  cbind(k, l, k_squared = k^2 / 2, l_squared = l^2 / 2, interaction = k*l)
}

fit_ridge <- function(rows, lambda) {
  center <- colMeans(rows[predictors])
  x <- scale(translog_basis(rows, center))
  y <- rows$log_output
  coef <- solve(crossprod(x) + diag(nrow(x) * lambda, ncol(x)),
                crossprod(x, y - mean(y)))
  list(center = center, basis_center = attr(x, "scaled:center"),
       basis_scale = attr(x, "scaled:scale"), intercept = mean(y), coef = coef)
}

predict_ridge <- function(model, rows) {
  x <- scale(translog_basis(rows, model$center),
             center = model$basis_center, scale = model$basis_scale)
  drop(model$intercept + x %*% model$coef)
}

## ---- model-dispatch
fit_model <- function(model, rows, value) {
  switch(model,
         "Cobb-Douglas OLS" = lm(baseline_formula, rows),
         "Translog ridge" = fit_ridge(rows, value),
         "Additive GAM" = gam(log_output ~ s(log_capital, k = value) +
                               s(log_labor, k = value), data = rows, method = "REML"),
         "Regression tree" = rpart(baseline_formula, data = rows, method = "anova",
                                   control = rpart.control(cp = 0, minbucket = 5,
                                                           maxdepth = value, xval = 0)))
}

predict_model <- function(model, fit, rows) {
  if (model == "Translog ridge") predict_ridge(fit, rows) else predict(fit, rows)
}

## ---- cross-validation
grids <- list("Cobb-Douglas OLS" = NA_real_,
              "Translog ridge" = 10^seq(-5, 0, by = 0.5),
              "Additive GAM" = c(4, 6, 8),
              "Regression tree" = 2:6)
tuning <- do.call(rbind, lapply(names(grids), function(model) {
  do.call(rbind, lapply(grids[[model]], function(value) {
    errors <- lapply(seq_len(5), function(i) {
      assessment <- train[fold == i, ]
      fit <- fit_model(model, train[fold != i, ], value)
      assessment$log_output - predict_model(model, fit, assessment)
    })
    data.frame(model = model, value = value, cv_rmse = sqrt(mean(unlist(errors)^2)))
  }))
}))
selected <- do.call(rbind, lapply(names(grids), function(model) {
  scores <- tuning[tuning$model == model, ]
  scores[which.min(scores$cv_rmse), ]
}))
export(tuning, "tuning")
export(selected, "selected")

## ---- refit-models
fits <- setNames(lapply(seq_len(nrow(selected)), function(i) {
  fit_model(selected$model[i], train, selected$value[i])
}), selected$model)
gam_fit <- fits[["Additive GAM"]]
ridge_fit <- fits[["Translog ridge"]]
tree_fit <- fits[["Regression tree"]]
dir.create("results/models", recursive = TRUE, showWarnings = FALSE)
saveRDS(fits, "results/models/fits.rds")

## ---- baseline-uncertainty
x <- model.matrix(baseline)
res <- residuals(baseline)
hat <- hatvalues(baseline)
bread <- solve(crossprod(x))
hc3 <- bread %*% crossprod(x * (res / (1 - hat))) %*% bread
contrasts <- rbind(diag(3), c(0, 1, 1))
estimate <- drop(contrasts %*% coef(baseline))
se <- sqrt(diag(contrasts %*% hc3 %*% t(contrasts)))
critical <- qnorm(.975)
export(data.frame(term = c(names(coef(baseline)), "capital + labor"),
                  estimate = estimate, hc3_se = se,
                  lower_95 = estimate - critical * se,
                  upper_95 = estimate + critical * se), "coefficients")
## ---- baseline-diagnostics
export(data.frame(countrycode = train$countrycode, country = train$country,
                  fitted = fitted(baseline), residual = res,
                  standardized_residual = rstandard(baseline), leverage = hat,
                  cooks_distance = cooks.distance(baseline)), "baseline_diagnostics")
rho <- cor(train$log_capital, train$log_labor)
auxiliary <- lm(I(res^2) ~ log_capital + log_labor, data = train)
bp <- nrow(train) * summary(auxiliary)$r.squared
export(data.frame(input_correlation = rho, input_vif = 1 / (1 - rho^2),
                  bp_statistic = bp, bp_p_value = pchisq(bp, 2, lower.tail = FALSE)),
       "baseline_summary")
## ---- model-complexity
export(data.frame(term = rownames(summary(gam_fit)$s.table),
                  edf = summary(gam_fit)$s.table[, "edf"]), "gam_complexity")
export(data.frame(leaves = sum(tree_fit$frame$var == "<leaf>"),
                  depth = max(floor(log2(as.numeric(rownames(tree_fit$frame)))))),
       "tree_complexity")

## ---- local-slopes
# Estimate local slopes at observed training pairs.
step <- 1e-4
slopes <- lapply(predictors, function(variable) {
  above <- below <- train
  above[[variable]] <- above[[variable]] + step
  below[[variable]] <- below[[variable]] - step
  data.frame(countrycode = train$countrycode, country = train$country, input = variable,
             log_input = train[[variable]],
             ols = unname(coef(baseline)[variable]),
             ridge = (predict_ridge(ridge_fit, above) - predict_ridge(ridge_fit, below)) / (2 * step),
             gam = (predict(gam_fit, above) - predict(gam_fit, below)) / (2 * step))
})
export(do.call(rbind, slopes), "local_slopes")

## ---- holdout-predictions
predictions <- do.call(rbind, lapply(names(fits), function(model) {
  data.frame(countrycode = test$countrycode, country = test$country, model = model,
             observed = test$log_output, predicted = predict_model(model, fits[[model]], test))
}))
predictions$error <- predictions$observed - predictions$predicted
export(predictions, "test_predictions")
## ---- holdout-metrics
null_sse <- sum((test$log_output - mean(train$log_output))^2)
metrics <- do.call(rbind, lapply(names(fits), function(model) {
  errors <- predictions$error[predictions$model == model]
  data.frame(model = model, n_test = length(errors), rmse = sqrt(mean(errors^2)),
             mae = mean(abs(errors)), test_r2 = 1 - sum(errors^2) / null_sse)
}))
export(metrics, "test_metrics")
print(metrics, row.names = FALSE)
capture.output(sessionInfo(), file = "results/r_session.txt")
