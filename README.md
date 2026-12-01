# Beyond Conventional Production Functions

Jonathan Ma · Johns Hopkins University · Elements of Statistical Learning (553.634), Fall 2026

This project asks whether flexible statistical learning methods improve prediction of economic output over a Cobb–Douglas benchmark. It uses the 2023 cross-section of Penn World Table 11.0 and compares log-linear OLS, translog ridge, an additive GAM, and a regression tree on a common country holdout. See the [research design](specs/research_design.md) for variable definitions, validation, and interpretation.

## Review the analysis notebooks

From the repository root, use Python 3.12 and R with the packages listed in `requirements_r.txt`.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements_py.txt
Rscript -e 'p <- scan("requirements_r.txt", what = "", comment.char = "#", quiet = TRUE); missing <- p[!vapply(p, requireNamespace, logical(1), quietly = TRUE)]; if (length(missing)) install.packages(missing, repos = "https://cloud.r-project.org")'
python -m jupyterlab
```

Run the notebooks in order. Use the project virtual environment as the Python kernel and make sure `Rscript` is on your PATH for notebook 02.

1. [Data loading and inspection](code/notebooks/01_data_loading.ipynb) downloads the official workbook, records its hash, and checks the legend, schema, and coverage.
2. [Cleaning and exploratory analysis](code/notebooks/02_cleaning_and_eda.ipynb) audits eligibility, writes the transformed dataset, invokes the R partition step, and plots the training data.
3. [Baseline model](code/notebooks/03_baseline.Rmd) shows the shared country split, fits Cobb–Douglas OLS, and interprets HC3 coefficient intervals.
4. [Diagnostics and tuning](code/notebooks/04_diagnostics_and_tuning.Rmd) checks baseline residuals and influence, tunes the three alternatives with training folds, and examines model complexity.
5. [Model evaluation](code/notebooks/05_model_evaluation.Rmd) verifies common holdout coverage and compares log-scale errors.

With Pandoc installed and available to R Markdown, render notebooks 03–05 from a repository-root terminal. Open the generated HTML files in `code/notebooks/` to review executed code, tables, and plots.

```sh
Rscript -e 'for (file in sort(list.files("code/notebooks", pattern = "[.]Rmd$", full.names = TRUE))) rmarkdown::render(file, envir = new.env())'
```

The official workbook is cached at `data/raw/pwt110.xlsx`. Tables, fitted models, and diagnostics are generated in `results/`. For batch reproduction with the same shared code, run `python code/pipeline/prepare.py` followed by `Rscript code/pipeline/analyze.R`. The Python script also accepts `--workbook /path/to/pwt110.xlsx`.

## Course deliverables

The [presentation spec](specs/presentation.md) calls for a five-minute presentation and a slide PDF due Monday, December 7, 2026 at 10:00 a.m. EST. The [report spec](specs/report.md) calls for a Quarto source file, its rendered PDF, supporting code and data, and a personal study explanation.

## Data and license

Feenstra, R. C., Inklaar, R., & Timmer, M. P. (2015). The Next Generation of the Penn World Table. *American Economic Review, 105*(10), 3150–3182. [Paper](https://doi.org/10.1257/aer.20130954)

[Penn World Table 11.0](https://doi.org/10.34894/FABVLR) is available under CC BY 4.0. The repository's original code is distributed under the [MIT License](LICENSE).
