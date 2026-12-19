# Model Notes: Fatima (KNN and Naive Bayes)

## KNN
- Working principle: classifies a website by the majority label among its k closest training examples, using a distance metric.
- Important parameters: `n_neighbors`, `weights` (uniform or distance), `metric` (euclidean or manhattan).
- Preprocessing: `StandardScaler` inside a Pipeline, because KNN is distance-based and sensitive to feature scale.
- Tuning: GridSearchCV, 5-fold stratified CV on the training set, scored by phishing-class F1.

## Naive Bayes (CategoricalNB)
- Working principle: applies Bayes' theorem and assumes features are conditionally independent given the class.
- Why CategoricalNB: all 30 features are discrete values in {-1, 0, 1}, so they are treated as categories rather than continuous numbers.
- Preprocessing: `OrdinalEncoder` with fixed categories [-1, 0, 1] recodes values to {0, 1, 2}, because CategoricalNB needs non-negative integers.
- Important parameters: `alpha` (smoothing), `min_categories=3`.
- Tuning: GridSearchCV over `alpha`, same CV setup as KNN.