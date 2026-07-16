def calculate_carbon(df):

    emission_factor = 0.82

    if "Carbon (kg CO₂)" not in df.columns:

        df["Carbon (kg CO₂)"] = (
            df["Energy (kWh)"] * emission_factor
        ).round(2)

    return df