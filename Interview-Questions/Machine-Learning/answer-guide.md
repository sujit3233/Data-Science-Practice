# Machine Learning — Answer guide

Reference explanations, not a record of completed work. Explain concepts in your own words and demonstrate with a real example where relevant.

## Q01 — What are supervised, unsupervised and reinforcement learning?

Supervised learns from labeled examples, unsupervised finds structure without target labels, and reinforcement learning learns actions from rewards through interaction.

## Q02 — Regression versus classification?

Regression predicts numeric quantities; classification predicts class labels or class probabilities.

## Q03 — Explain overfitting and underfitting.

Overfitting captures training noise and generalizes poorly; underfitting misses useful structure and performs poorly even on training data.

## Q04 — What is data leakage?

Information unavailable at prediction time influences training or evaluation, leading to optimistic results. Split first and fit preprocessing only on training data.

## Q05 — Why use cross-validation?

It estimates generalization across multiple training-validation splits and helps select models without repeatedly using the final test set.

## Q06 — Compare Linear, Ridge and Lasso regression.

Linear regression minimizes squared error; Ridge adds L2 regularization; Lasso adds L1 regularization and can make coefficients zero.

## Q07 — How does logistic regression work?

It models class log-odds as a linear function of features and applies a sigmoid for binary probabilities.

## Q08 — What is a confusion matrix?

A table of actual versus predicted classes; for binary classification it contains TP, TN, FP and FN.

## Q09 — When prefer precision or recall?

Precision matters when false positives are costly; recall matters when missing positives is costly. Consider thresholds, F1 and business costs.

## Q10 — Compare KMeans and DBSCAN.

KMeans partitions points around k centroids; DBSCAN finds density-connected clusters and marks some points as noise, requiring density parameters.

## Q11 — Random forest versus decision tree?

A random forest aggregates multiple trees trained with randomness to reduce variance; a single tree is simpler but often less stable.

## Q12 — MAE, RMSE and R²: what do they tell you?

MAE averages absolute errors; RMSE penalizes large errors more and has target units; R² measures performance relative to a mean baseline and may be negative on test data.
