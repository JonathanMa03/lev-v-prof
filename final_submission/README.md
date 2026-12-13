# Predicting value added at Chilean firms

Jonathan Ma · EN.553.434/634 Elements of Statistical Learning · Fall 2026

- `report.pdf` is the final report. `report.qmd` is its editable Quarto source.
- `code/pipeline/` contains the data preparation, firm partition, and modeling scripts.
- `data/raw/prodest_1.0.2.tar.gz` is the pinned CRAN source archive. It contains the original ENIA subsample at `prodest/data/chilean.rda` and its documentation at `prodest/man/chilean.Rd`. Preparation extracts the data and verifies the archive checksum.

## Reproduce

Run these commands from this folder. Use R 4.6 or newer, Quarto, and a LaTeX distribution with XeLaTeX.

```sh
Rscript -e 'p <- scan("requirements_r.txt", what = "", comment.char = "#", quiet = TRUE); missing <- p[!vapply(p, requireNamespace, logical(1), quietly = TRUE)]; if (length(missing)) install.packages(missing, repos = "https://cloud.r-project.org")'
Rscript code/pipeline/prepare.R
Rscript code/pipeline/partition.R
Rscript code/pipeline/analyze.R
quarto render report.qmd
```

The scripts create the processed data, model fits, and metric tables locally. The report uses those outputs and creates its figures during rendering. The held-out firms and development folds use seed 634.
