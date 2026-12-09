# Hold out complete firms and share a single balanced-by-firm fold assignment.
panel <- read.csv("data/processed/chilean_firms.csv")
firms <- sort(unique(panel$firm))
stopifnot(length(firms) >= 30L, !anyNA(panel),
          !anyDuplicated(panel[c("firm", "year")]))
set.seed(634)
holdout <- sample(firms, floor(0.2 * length(firms)))
development <- setdiff(firms, holdout)
folds <- sample(rep(seq_len(5), length.out = length(development)))
partitions <- data.frame(firm = firms, split = ifelse(firms %in% holdout, "test", "train"),
                         fold = folds[match(firms, development)])
dir.create("results/tables", recursive = TRUE, showWarnings = FALSE)
write.csv(partitions, "results/tables/partitions.csv", row.names = FALSE)
print(table(partitions$split))
