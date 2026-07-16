def generate_recommendations(df):

    recommendations = []

    highest_energy = df.loc[df["Energy (kWh)"].idxmax()]

    recommendations.append(
        f"⚡ {highest_energy['Machine']} is consuming the highest energy ({highest_energy['Energy (kWh)']} kWh). Consider inspecting its efficiency."
    )

    highest_carbon = df.loc[df["Carbon (kg CO₂)"].idxmax()]

    recommendations.append(
        f"🌱 {highest_carbon['Machine']} contributes the highest carbon emissions ({highest_carbon['Carbon (kg CO₂)']} kg CO₂)."
    )

    average = df["Energy (kWh)"].mean()

    for _, row in df.iterrows():

        if row["Energy (kWh)"] > average * 1.25:

            recommendations.append(
                f"⚠️ {row['Machine']} is consuming significantly more energy than the average."
            )

    return recommendations