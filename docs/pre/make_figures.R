# Run from the repository root after the Chilean analysis.
library(mgcv)
figures <- "docs/pre/figures"
dir.create(figures, recursive = TRUE, showWarnings = FALSE)
panel <- read.csv("data/processed/chilean_firms.csv")
assignments <- read.csv("results/tables/partitions.csv")
train <- panel[panel$firm %in% assignments$firm[assignments$split == "train"], ]
diagnostics <- read.csv("results/tables/baseline_diagnostics.csv")
mark <- "#125F6370"
plot_inputs <- function(filename, inputs) {
  pdf(file.path(figures, filename), width = 9.4, height = 2.8)
  on.exit(dev.off())
  par(mfrow = c(1, 2), mar = c(4.25, 4.5, 0.55, 0.75), mgp = c(2.5, 0.75, 0),
      las = 1, family = "sans", cex = 1.08)
  for (label in names(inputs)) {
    plot(inputs[[label]], train$log_value_added, xlab = label, ylab = "Log value added",
         pch = 16, cex = 0.55, col = mark)
  }
}
plot_inputs("training.pdf", list("Log capital" = train$log_capital,
                                 "Log total employment" = train$log_labor))
plot_inputs("additional_inputs.pdf", list("Skilled share (%)" = 100 * train$skilled_share,
                                          "Log investment one year earlier" = train$lag_log_investment))

pdf(file.path(figures, "residuals.pdf"), width = 9.2, height = 2.55)
par(mfrow = c(1, 2), mar = c(4.25, 4.5, 0.55, 0.75), mgp = c(2.5, 0.75, 0), las = 1, cex = 1.08)
plot(diagnostics$fitted, diagnostics$residual, xlab = "Fitted log value added", ylab = "Residual",
     pch = 16, cex = 0.55, col = mark)
abline(h = 0, lty = 2)
qqnorm(diagnostics$residual, main = "", xlab = "Normal quantile", ylab = "Residual quantile",
       pch = 16, cex = 0.55, col = mark)
qqline(diagnostics$residual, lty = 2)
dev.off()

fit <- readRDS("results/models/fits.rds")[["Additive GAM"]]$model
pdf(file.path(figures, "gam.pdf"), width = 8.9, height = 2.8)
par(mfrow = c(1, 2), mar = c(4.25, 4.45, 0.55, 0.75), mgp = c(2.5, 0.75, 0),
    las = 1, cex = 1.08)
for (j in c(2, 3)) {
  label <- if (j == 2) "Log total employment" else "Skilled share"
  plot(fit, select = j, se = FALSE, shade = FALSE, rug = TRUE,
       xlab = label, ylab = "Effect (log points)",
       col = "#125F63", lwd = 2.3)
  abline(h = 0, lty = 3, col = "#667782")
}
dev.off()

predictions <- read.csv("results/tables/test_predictions.csv")
firm_mae <- aggregate(abs(error) ~ firm + model, data = predictions, mean)
names(firm_mae)[3] <- "mae"
baseline <- firm_mae[firm_mae$model == "Cobb-Douglas OLS", c("firm", "mae")]
comparison <- c("Split-labor Cobb-Douglas", "Additive GAM", "Regression tree")
gains <- lapply(comparison, function(model) {
  rows <- firm_mae[firm_mae$model == model, ]
  stopifnot(setequal(rows$firm, baseline$firm))
  baseline$mae - rows$mae[match(baseline$firm, rows$firm)]
})
improved <- vapply(gains, function(gain) sum(gain > 0), integer(1))
pdf(file.path(figures, "heldout_predictions.pdf"), width = 9.2, height = 2.75)
par(mar = c(4.0, 5.0, 0.55, 0.8), mgp = c(2.35, 0.7, 0), las = 1, cex = 1.08)
total <- nrow(baseline)
order_rows <- rev(seq_along(improved))
positions <- barplot(improved[order_rows], names.arg = c("Split CD", "GAM", "RT")[order_rows],
                     horiz = TRUE, xlim = c(0, total), xaxs = "i", axes = FALSE,
                     col = c("#66838A", "#125F63", "#66838A")[order_rows], border = NA)
axis(1, at = seq(0, total, by = 20))
title(xlab = "Held-out firms with lower average absolute error than CD")
text(improved[order_rows] + 2, positions,
     labels = paste(improved[order_rows], "of", total), adj = 0, col = "#233E4A")
dev.off()
print(setNames(improved, comparison))
