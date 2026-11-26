from pathlib import Path
import tkinter as tk
from tkinter import messagebox

import joblib
import pandas as pd


FEATURE_COLUMNS = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal",
]

FIELD_LABELS = [
    "Enter Your Age",
    "Male Or Female [1/0]",
    "Enter Value of CP",
    "Enter Value of trestbps",
    "Enter Value of chol",
    "Enter Value of fbs",
    "Enter Value of restecg",
    "Enter Value of thalach",
    "Enter Value of exang",
    "Enter Value of oldpeak",
    "Enter Value of slope",
    "Enter Value of ca",
    "Enter Value of thal",
]


def main():
    model_path = Path(__file__).resolve().with_name("model_joblib_heart")
    if not model_path.is_file():
        raise FileNotFoundError(
            f"Model file not found: {model_path}. Run the notebook's model-training "
            "and save cells first."
        )

    model = joblib.load(model_path)
    window = tk.Tk()
    window.title("Heart Disease Prediction System")

    tk.Label(
        window,
        text="Heart Disease Prediction System",
        bg="black",
        fg="white",
    ).grid(row=0, columnspan=2)

    entries = []
    for row, field_label in enumerate(FIELD_LABELS, start=1):
        tk.Label(window, text=field_label).grid(row=row, column=0)
        entry = tk.Entry(window)
        entry.grid(row=row, column=1)
        entries.append(entry)

    result_label = tk.Label(window, text="")
    result_label.grid(row=len(FIELD_LABELS) + 2, columnspan=2)

    def predict():
        try:
            values = [int(entry.get()) for entry in entries[:9]]
            values.append(float(entries[9].get()))
            values.extend(int(entry.get()) for entry in entries[10:])
        except ValueError:
            messagebox.showerror(
                "Invalid input",
                "Enter a valid number in every field; oldpeak may be a decimal.",
            )
            return

        input_data = pd.DataFrame([values], columns=FEATURE_COLUMNS)
        prediction = int(model.predict(input_data)[0])
        result_label.config(
            text=(
                "No Heart Disease"
                if prediction == 0
                else "Possibility of Heart Disease"
            )
        )

    tk.Button(window, text="Predict", command=predict).grid(
        row=len(FIELD_LABELS) + 1, columnspan=2
    )
    window.mainloop()


if __name__ == "__main__":
    main()
