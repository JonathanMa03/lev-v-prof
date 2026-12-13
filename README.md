# Predicting value added at Chilean firms

Jonathan Ma · Johns Hopkins University · Elements of Statistical Learning (553.634), Fall 2026

Does separating skilled and unskilled labor improve prediction of value added for unseen firms, and do flexible models improve prediction further? The analysis runs entirely in R. [Research design](specs/research_design.md)

## Run from the repository root

Use R 4.6 or newer. The preparation script uses `tools::sha256sum()` to verify the dataset archive.

```sh
Rscript -e 'p <- scan("requirements_r.txt", what = "", comment.char = "#", quiet = TRUE); missing <- p[!vapply(p, requireNamespace, logical(1), quietly = TRUE)]; if (length(missing)) install.packages(missing, repos = "https://cloud.r-project.org")'
Rscript code/pipeline/prepare.R
Rscript code/pipeline/partition.R
Rscript code/pipeline/analyze.R
```

The first command for data preparation caches the verified `prodest` 1.0.2 source archive and extracts the bundled Chilean firm data without installing `prodest`. The pipeline builds the feature table, reserves entire firms, selects settings on the training folds, refits, and scores the common holdout.

- `data/metadata/` records the archive and cohort eligibility.
- `results/tables/tuning.csv` shows the fixed Cobb–Douglas specifications and the GAM and tree settings tested.
- `results/tables/selected.csv` shows settings chosen using training folds.
- `results/tables/test_metrics.csv` and `test_predictions.csv` report held-out results.
- `results/models/fits.rds` stores the final R fits and their settings.

Open [the analysis notebook](code/notebooks/chilean_analysis.Rmd) in RStudio after running the three scripts. Click **Knit** to review the training plots, model choices, and held-out comparisons. From a terminal with Pandoc available:

```sh
Rscript -e 'rmarkdown::render("code/notebooks/chilean_analysis.Rmd")'
```

The [presentation](specs/presentation.md) and [report](specs/report.md) specifications contain the course requirements.

## Data and code

Source data: Instituto Nacional de Estadísticas de Chile, Encuesta Nacional Industrial Anual (ENIA), sectoral subsample distributed in [Rovigatti's prodest 1.0.2](https://cran.r-project.org/package=prodest). The original project code uses the [MIT License](LICENSE).

## Build the final report

Run the three analysis scripts above, then run `quarto render docs/paper/report.qmd` with Quarto and a TeX installation that includes XeLaTeX. The [source](docs/paper/report.qmd) and [PDF](docs/paper/report.pdf) include the prior-value-added and interaction checks and the random forest. The pinned dataset archive is in `data/raw/`.

## Build the presentation

After running the analysis, regenerate the slide figures and compile the deck:

```sh
Rscript docs/pre/make_figures.R
latexmk -cd -pdf docs/pre/presentation.tex
```

The compiled [presentation PDF](docs/pre/presentation.pdf) is the slide-only
copy. The [LaTeX source](docs/pre/presentation.tex) contains the speaker cues.
