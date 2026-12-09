# Predicting value added at Chilean firms

Jonathan Ma · Johns Hopkins University · Elements of Statistical Learning (553.634), Fall 2026

Does separating skilled and unskilled labor improve prediction of value added for unseen firms, and do flexible models improve prediction further?

Use the Chilean firm panel bundled in `prodest` 1.0.2. Predict log value added for firms outside the fitting sample, given their measured inputs and year. Compare Cobb–Douglas with total labor, Cobb–Douglas with separate skilled and unskilled labor, an additive GAM, and a regression tree.

Use the same firm-grouped cross-validation folds for both fixed regressions and to tune the GAM and tree. Evaluate all four on the same held-out firms. See the [research design](research_design.md) for definitions and the evaluation protocol.
