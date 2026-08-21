import streamlit as st

from utils.analytics import get_statistics
from utils.data_generator import generate_data
from utils.csv_handler import upload_csv
from utils.carbon_calculator import calculate_carbon
from utils.charts import energy_chart, carbon_chart
from utils.llm_analysis import generate_executive_analysis
from ml.predictor import predict_energy

st.set_page_config(
    page_title="CarbonLens AI",
    page_icon="🌍",
    layout="wide",
)

st.markdown(
    """
<style>
  .kpi-card { padding: 0.25rem 0.5rem; }
  h2 { margin-top: 1rem; }
  .stProgress > div > div { background-color: #2ecc71; }
</style>
""",
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("🌍 CarbonLens AI")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "📊 Analytics",
        "📈 Prediction",
        "📄 Reports"
    ]
)

st.sidebar.markdown("---")

plant = st.sidebar.selectbox(
    "Select Plant",
    [
        "BHEL Plant 1",
        "BHEL Plant 2",
        "Manufacturing Unit",
        "Demo Plant"
    ]
)

st.sidebar.markdown("---")

# --------------------------------------------------
# Upload Dataset ONCE
# --------------------------------------------------

if "energy_df" not in st.session_state:

    uploaded_file = upload_csv()

    if uploaded_file is None:
        st.session_state.energy_df = generate_data()
    else:
        st.session_state.energy_df = uploaded_file

df = st.session_state.energy_df
df = calculate_carbon(df)

# --------------------------------------------------
# Dashboard
# --------------------------------------------------

if page == "🏠 Dashboard":

    st.title("🌍 CarbonLens AI")
    st.caption("AI-Powered Industrial Sustainability Intelligence Platform")
    st.divider()


    # ---------------- KPIs ---------------- #

    total_energy = df["Energy (kWh)"].sum()
    total_carbon = df["Carbon (kg CO₂)"].sum()
    total_cost = df["Cost (₹)"].sum()
    st.write("Total Carbon:", total_carbon)

    highest_machine = df.loc[df["Energy (kWh)"].idxmax()]

    prediction_df = predict_energy(df)


    predicted_energy = prediction_df[
        "Predicted Energy (kWh)"
    ].mean()

    predicted_carbon = prediction_df[
        "Predicted Carbon (kg CO₂)"
    ].mean()

    average_energy = df["Energy (kWh)"].mean()
    anomalies = df[df["Energy (kWh)"] > average_energy * 1.25]

    energy_efficiency_score = 100 / (1 + (average_energy / 1000))
    anomaly_score = 100 * (1 - (len(anomalies) / max(len(df), 1)))
    sustainability_score = (0.8 * energy_efficiency_score) + (0.2 * anomaly_score)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "⚡ Total Energy",
        f"{total_energy:,.0f} kWh"
    )

    c2.metric(
        "🌱 Carbon",
        f"{total_carbon:,.2f} kg CO₂"
    )

    c3.metric(
        "💰 Cost",
        f"₹{total_cost:,.0f}"
    )

    c4.metric(
        "🌍 Sustainability",
        f"{sustainability_score:.1f}/100"
    )

    detected_anomalies = [
        {
            "machine": str(row["Machine"]),
            "energy": float(row["Energy (kWh)"]),
            "average_energy": float(average_energy),
        }
        for _, row in anomalies.iterrows()
    ]

    summary = {
        "plant": plant,
        "total_energy": float(total_energy),
        "total_carbon": float(total_carbon),
        "total_cost": float(total_cost),
        "highest_machine": highest_machine["Machine"],
        "highest_energy": float(highest_machine["Energy (kWh)"]),
        "predicted_energy": float(predicted_energy),
        "predicted_carbon": float(predicted_carbon),
        "anomalies": detected_anomalies,
    }

    with st.container(border=True):
        st.markdown("## 🤖 CARBONLENS AI INTELLIGENCE")
        st.caption("AI-powered analysis of your plant's energy performance.")

        st.subheader("⚠️ AI Energy Warnings")
        if anomalies.empty:
            st.success("✅ No significant energy anomalies detected.")
        else:
            for warning in detected_anomalies:
                st.warning(
                    f"""⚠️ High Energy Consumption

{warning['machine']} is consuming significantly more energy than the plant average.

Energy: {warning['energy']:,.2f} kWh
Plant average: {warning['average_energy']:,.2f} kWh

Investigate operating conditions, runtime, and maintenance requirements."""
                )

        st.subheader("📋 AI Sustainability Assessment")
        if st.button("🤖 Run AI Sustainability Check"):
            with st.spinner("Analyzing industrial energy data..."):
                analysis = generate_executive_analysis(summary)
            st.session_state.ai_report_analysis = analysis

        if "ai_report_analysis" in st.session_state:
            analysis = st.session_state.ai_report_analysis
            if analysis.startswith("AI analysis is temporarily unavailable"):
                st.warning(analysis)
            else:
                st.success("AI analysis complete")
                st.markdown(analysis)

            st.download_button(
                label="⬇ Download AI Report",
                data=analysis,
                file_name="CarbonLens_AI_Report.txt",
                mime="text/plain",
            )

    st.divider()

    # ---------------- Plant Health Indicator ---------------- #
    def _health_status_from_score(score_0_100: float) -> str:
        if score_0_100 >= 80:
            return "🟢 Excellent"
        if score_0_100 >= 65:
            return "🟢 Good"
        if score_0_100 >= 45:
            return "🟡 Moderate"
        return "🔴 At Risk"

    health_score = float(max(0.0, min(100.0, sustainability_score)))
    plant_health_label = _health_status_from_score(health_score)

    with st.container(border=True):
        h1, h2 = st.columns([1, 2])
        with h1:
            st.markdown(
                """
                <div style="font-size:40px; line-height:1; font-weight:800;">
                    %s
                </div>
                """ % plant_health_label,
                unsafe_allow_html=True,
            )
            st.caption("Plant Health (normalized from dataset sustainability metrics)")
        with h2:
            st.write(f"Health Score: {health_score:.1f}/100")
            st.progress(float(health_score) / 100, text="")
    st.divider()


    # ---------------- Dataset ---------------- #


    st.subheader("📋 Uploaded Energy Dataset")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ---------------- Charts ---------------- #

    left, right = st.columns(2)

    with left:
        st.plotly_chart(
            energy_chart(df),
            use_container_width=True
        )

    with right:
        st.plotly_chart(
            carbon_chart(df),
            use_container_width=True
        )

    st.divider()

    # --------------------------------------------------
    # Analytics
# --------------------------------------------------

elif page == "📊 Analytics":

    st.title("📊 Energy Analytics")

    stats = get_statistics(df)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Average Energy",
        f"{stats['average_energy']:.2f} kWh"
    )

    c2.metric(
        "Average Carbon",
        f"{stats['average_carbon']:.2f} kg CO₂"
    )

    c3.metric(
        "Total Energy",
        f"{stats['total_energy']:,.0f} kWh"
    )

    c4.metric(
        "Total Carbon",
        f"{stats['total_carbon']:,.2f} kg CO₂"
    )

    st.divider()

    st.subheader("🏭 Machine Performance")

    highest = df.loc[df["Energy (kWh)"].idxmax()]
    lowest = df.loc[df["Energy (kWh)"].idxmin()]

    left, right = st.columns(2)

    with left:
        st.error(
            f"""
Highest Energy Consumer

Machine: {highest['Machine']}

Energy: {highest['Energy (kWh)']:.2f} kWh

Carbon: {highest['Carbon (kg CO₂)']:.2f} kg CO₂
"""
        )

    with right:
        st.success(
            f"""
Lowest Energy Consumer

Machine: {lowest['Machine']}

Energy: {lowest['Energy (kWh)']:.2f} kWh

Carbon: {lowest['Carbon (kg CO₂)']:.2f} kg CO₂
"""
        )

    st.divider()

    st.subheader("📈 Energy Distribution")

    st.plotly_chart(
        energy_chart(df),
        use_container_width=True
    )

    st.subheader("🌱 Carbon Distribution")

    st.plotly_chart(
        carbon_chart(df),
        use_container_width=True
    )

    st.divider()

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

# --------------------------------------------------
# Prediction
# --------------------------------------------------

elif page == "📈 Prediction":

    st.title("📈 AI Energy Prediction")

    prediction_df = predict_energy(df)

    st.subheader("30-Day Forecast")

    st.dataframe(
        prediction_df,
        use_container_width=True,
        hide_index=True
    )

    st.line_chart(
        prediction_df.set_index("Day")
    )

    avg_energy = prediction_df[
        "Predicted Energy (kWh)"
    ].mean()

    avg_carbon = prediction_df[
        "Predicted Carbon (kg CO₂)"
    ].mean()

    c1, c2 = st.columns(2)

    c1.metric(
        "Average Predicted Energy",
        f"{avg_energy:.2f} kWh"
    )

    c2.metric(
        "Average Predicted Carbon",
        f"{avg_carbon:.2f} kg CO₂"
    )

    st.divider()

    st.info(
        f"""
📈 AI Forecast

Average predicted energy consumption over the next 30 days is
{avg_energy:.2f} kWh.

Estimated average carbon emissions are
{avg_carbon:.2f} kg CO₂.
"""
    )

# --------------------------------------------------
# Reports
# --------------------------------------------------

elif page == "📄 Reports":

    st.title("📄 Reports")

    st.success("Report generation will be available in Version 2.")

    st.download_button(
        label="⬇ Download Current Dataset",
        data=df.to_csv(index=False),
        file_name="carbonlens_report.csv",
        mime="text/csv"
    )

# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.caption(
    "CarbonLens AI • AI-Powered Industrial Energy & Carbon Analytics Platform"
)