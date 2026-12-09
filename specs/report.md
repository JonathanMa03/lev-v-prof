# Final Project Report Guidelines
Use the same group as for your presentation and incorporate the feedback into your final analysis.

Prepare your report in Quarto, as with the mini-projects. Use the following YAML header:
```R
---
title: "Project title"
author: "Student name(s)"
format:
  pdf:
    toc: true
    number-sections: true
execute:
  echo: false
---
```

Organize the report into the five sections below. Show selected plots and tables with explanations.

## 1 Data and exploration
State your question and describe the response, predictors, and sample size. Explain preprocessing decisions and include a few informative plots or summaries.

## 2 Baseline model
Properly fit and interpret linear regression for a continuous response or logistic regression for classification. Justify your predictors, interpret relevant coefficients in context, and discuss appropriate diagnostics and limitations.

## 3 A range of models
Fit at least three alternative modeling approaches, in addition to the baseline, spanning different levels of complexity and flexibility. For example, consider regularization, splines/GAMs, KNN, trees, ensembles, SVMs, LDA/QDA, etc. Explain why you chose the methods and how you tuned them. Different tuning settings of the same method do not count as separate approaches.

Use training data for preprocessing, feature selection, and model tuning, with cross-validation as appropriate. Reserve the same test set for the final comparison of all models.

## 4 Evaluation and conclusions
Compare predictive performance in a compact table using appropriate metrics. Interpret the main results and discuss the tradeoff between interpretability and predictive performance. Did greater complexity or flexibility help? Which model would you recommend, and why?

Discuss limitations and briefly describe any changes made after presentation feedback. For pairs, include a short statement of each partner’s contribution.

## 5 Personal study explanation
One contribution per student, included here as part of the report. Choose a course topic that confused or fascinated you and create the explanation you wish you had when learning it. For example: bias-variance, effective degrees of freedom in smoothing splines, boosting for classification, confusion matrices, LDA versus QDA, risk vs conditional risk vs expected risk etc. The topic need not relate to your dataset.

Explain why you chose it, then explore it in a way you enjoy: your own explanation, a worked example, a figure, a comic, a video, or an interactive demonstration. Include what you learned or are still wondering about. Label each student’s contribution and cite sources; follow the course policy on AI use. Include any video or HTML files with your submission.

This section is graded by completion. Follow what interests you and make something that engages you. You do not need to stress about perfect correctness or polish.

## Submission
Both the report PDF and the .qmd file, including all five sections and each student’s explanation.

Supporting files: R/Python scripts and any linked resource files. Include brief instructions needed to reproduce the report.
Source data files used in the analysis.

Sections 1-4 are assessed on statistical understanding, correct fitting and interpretation, thoughtful model comparison, readability, and reproducibility.

## Chilean firm analysis

Use the [research design](research_design.md) and the common held-out firm
results. Explain how allowing separate skilled and unskilled labor elasticities
changes Cobb–Douglas. Compare both specifications with the GAM and regression
tree. Distinguish CV tuning scores from held-out results.
