import streamlit as st
import pandas as pd


def upload_csv():
    uploaded_file = st.file_uploader(
        "📂 Upload Energy Data (CSV)",
        type=["csv"],
        key="energy_csv_upload",
    )

    if uploaded_file is not None:
        try:
            return pd.read_csv(uploaded_file)
        except Exception as e:
            st.error(f"Unable to read CSV: {e}")
            return None

    return None
