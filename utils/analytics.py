import pandas as pd


def get_statistics(df):

    highest = df.loc[df["Energy (kWh)"].idxmax()]
    lowest = df.loc[df["Energy (kWh)"].idxmin()]

    return {
        "total_energy": df["Energy (kWh)"].sum(),
        "average_energy": df["Energy (kWh)"].mean(),
        "total_carbon": df["Carbon (kg CO₂)"].sum(),
        "average_carbon": df["Carbon (kg CO₂)"].mean(),
        "total_cost": df["Cost (₹)"].sum(),
        "highest_machine": highest["Machine"],
        "highest_energy": highest["Energy (kWh)"],
        "lowest_machine": lowest["Machine"],
        "lowest_energy": lowest["Energy (kWh)"],
    }