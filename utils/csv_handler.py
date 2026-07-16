import pandas as pd
import streamlit as st


def upload_csv():
    uploaded_file = st.file_uploader("📂 Upload Energy Data", type=["csv"])

    if uploaded_file is None:
        return None

    try:
        df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(
            "❌ Invalid CSV file. Please upload a valid .csv with the required columns."
        )
        st.exception(e)
        return None

    required_columns = ["Machine", "Energy (kWh)"]
    missing = [c for c in required_columns if c not in df.columns]

    if missing:
        st.error(
            "❌ CSV missing required columns: " + ", ".join(missing)
        )
        return None

    # Optional columns that may be absent depending on the source
    # - Date: optional
    # - Cost (₹): optional
    # - Carbon (kg CO₂): may be absent; will be computed downstream.

    # Basic numeric coercion for known numeric columns (helps avoid runtime issues)
    for col in ["Energy (kWh)", "Cost (₹)", "Carbon (kg CO₂)"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop rows with non-numeric energy to prevent downstream math failures
    df = df.dropna(subset=["Energy (kWh)"])

    if df.empty:
        st.error("❌ CSV contains no valid rows after validation. Check numeric values.")
        return None

    return df

