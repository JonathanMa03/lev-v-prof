# Run or source from the repository root.
## ---- load-analysis-data
data <- read.csv("data/processed/pwt_cross_section.csv")
predictors <- c("log_capital", "log_labor")
stopifnot(nrow(data) >= 50, !anyDuplicated(data$countrycode),
          all(is.finite(as.matrix(data[c("log_output", predictors)]))))
data <- data[order(data$countrycode), ]
dir.create("results/tables", recursive = TRUE, showWarnings = FALSE)
export <- function(x, name) {
  write.csv(x, file.path("results/tables", paste0(name, ".csv")), row.names = FALSE)
}

## ---- partition-countries
set.seed(634)
holdout <- sample.int(nrow(data), floor(0.2 * nrow(data)))
train <- data[-holdout, ]
test <- data[holdout, ]
fold <- sample(rep(seq_len(5), length.out = nrow(train)))
export(rbind(data.frame(countrycode = train$countrycode, split = "train", fold = fold),
             data.frame(countrycode = test$countrycode, split = "test", fold = NA)),
       "partitions")

