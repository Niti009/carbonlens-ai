import pandas as pd
import numpy as np

def generate_data():

    np.random.seed(42)

    machines = [
        "Boiler",
        "Compressor",
        "HVAC",
        "Lathe Machine",
        "Generator",
        "Pump"
    ]

    records = []

    dates = pd.date_range(
        start="2025-01-01",
        periods=365
    )

    emission_factor = 0.82

    for date in dates:

        for machine in machines:

            energy = np.random.randint(250,1200)

            cost = energy * 8.5

            carbon = energy * emission_factor

            records.append({

                "Date": date,
                "Machine": machine,
                "Energy (kWh)": energy,
                "Carbon (kg CO₂)": round(carbon,2),
                "Cost (₹)": round(cost,2)

            })

    return pd.DataFrame(records)