# Model Evaluation Report

## Dataset and evaluation

- Dataset: `heart.csv` (303 rows; 13 input features and a binary `target`)
- Split: 80% training / 20% test, using `random_state=0`
- Training rows: 242
- Test rows: 61
- Positive class for precision and recall: `target = 1`

The scores below are from the notebook's test split. They are useful for comparing the models in this exercise, not for estimating clinical performance.

| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| Logistic Regression | 85.25% | 83.78% | 91.18% | 87.32% |
| Gaussian Naive Bayes | 85.25% | 83.78% | 91.18% | 87.32% |
| Linear SVM | 81.97% | 81.08% | 88.24% | 84.51% |
| K-Nearest Neighbors (k=7) | 67.21% | 71.88% | 67.65% | 69.70% |
| Decision Tree | 81.97% | 84.85% | 82.35% | 83.58% |
| **Random Forest** | **90.16%** | **88.89%** | **94.12%** | **91.43%** |

The Random Forest confusion matrix on this split was:

|  | Predicted 0 | Predicted 1 |
|---|---:|---:|
| Actual 0 | 23 | 4 |
| Actual 1 | 2 | 32 |

## Interpretation and caveats

The Random Forest had the highest scores among the models tested. The notebook also searches many random seeds and selects a model based on accuracy on this same test set. Reusing the test set for model selection leaks information from the evaluation data and can make the reported results optimistic. Use a validation set or cross-validation for model selection, then evaluate once on a separate untouched test set before drawing stronger conclusions.

These are results from one small split of one dataset. The project is for educational demonstration only and has not been validated for diagnosis, screening, or treatment decisions.
