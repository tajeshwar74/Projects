# Bugs and Known Limitations

## Resolved

- **Tkinter names were undefined (`NameError`).** The notebook now uses an explicit `tkinter as tk` import rather than relying on wildcard imports.
- **A feature was passed in the wrong position.** The previous GUI prediction code repeated the `thalach` input instead of using the `exang` input. The standalone app builds a DataFrame using the model's 13 named input columns in the correct order.
- **`joblib` was missing from the selected notebook environment.** `requirements.txt` now lists the notebook's direct dependencies; install them into the same environment used by the notebook.
- **Tkinter's event loop could block or crash the notebook kernel.** The GUI now lives in `app.py`; the notebook launches it in a separate process.
- **Random Forest accuracy was printed with the Decision Tree label.** The report identifies the Random Forest results separately.

## Known limitations

- **Test-set tuning can inflate the reported scores.** The notebook searches many random seeds and selects by test-set accuracy. Prefer cross-validation or a validation split for tuning and keep a final test set untouched.
- **Input validation is basic.** The app checks that every field is numeric but does not check whether values are clinically plausible or within the dataset's feature ranges.
- **Model artifact is generated locally.** `model_joblib_heart` is ignored by Git. Train and save the model from the notebook before launching `app.py`.
- **Model compatibility depends on package versions.** Use the pinned versions in `requirements.txt` when loading a saved model.
- **Predictions are not medical advice.** The dataset and model are not validated for clinical use.
