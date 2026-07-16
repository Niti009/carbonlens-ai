import plotly.express as px


def energy_chart(df):

    fig = px.bar(
        df,
        x="Machine",
        y="Energy (kWh)",
        color="Energy (kWh)",
        title="Energy Consumption by Machine"
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    return fig


def carbon_chart(df):

    fig = px.pie(
        df,
        names="Machine",
        values="Carbon (kg CO₂)",
        title="Carbon Contribution"
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    return fig
