# Predicting value added at Chilean firms

Jonathan Ma · EN.553.434/634 Elements of Statistical Learning · Fall 2026

- `report.pdf` is the final report. `report.qmd` is its editable Quarto source.
- `code/pipeline/` contains the data preparation, firm partition, and modeling scripts.
- `data/raw/prodest_1.0.2.tar.gz` is the pinned CRAN source archive. It contains the original ENIA subsample at `prodest/data/chilean.rda` and its documentation at `prodest/man/chilean.Rd`. Preparation extracts the data and verifies the archive checksum.

- `data/processed/` and `results/tables/` contain the CSVs the report reads.

## Render the report

Open `report.qmd` in RStudio and select **Render**, or run `quarto render report.qmd` from this folder. Rendering the bundled results works offline with R, knitr, rmarkdown, Quarto, and XeLaTeX already installed. Keep the folder structure intact.

## Refit from raw data

Use R 4.6 or newer for this workflow. Run these commands from the submission folder:

```sh
Rscript -e 'p <- scan("requirements_r.txt", what = "", comment.char = "#", quiet = TRUE); missing <- p[!vapply(p, requireNamespace, logical(1), quietly = TRUE)]; if (length(missing)) install.packages(missing, repos = "https://cloud.r-project.org")'
Rscript code/pipeline/prepare.R
Rscript code/pipeline/partition.R
Rscript code/pipeline/analyze.R
quarto render report.qmd
```

The held-out firms and development folds use seed 634. If any required CSV is missing, the report setup runs the three pipeline scripts automatically. This takes longer than rendering the bundled CSVs and requires the same R version and modeling packages as refitting.
