import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression


def predict_energy(df):

    df = df.copy()

    # Create a sequential feature
    df["Day"] = np.arange(1, len(df) + 1)

    X = df[["Day"]]
    y = df["Energy (kWh)"]

    model = LinearRegression()
    model.fit(X, y)

    future_days = np.arange(len(df) + 1, len(df) + 31)

    predictions = model.predict(future_days.reshape(-1, 1))

    prediction_df = pd.DataFrame({
        "Day": future_days,
        "Predicted Energy (kWh)": predictions
    })

    prediction_df["Predicted Carbon (kg CO₂)"] = (
        prediction_df["Predicted Energy (kWh)"] * 0.82
    )

    return prediction_df