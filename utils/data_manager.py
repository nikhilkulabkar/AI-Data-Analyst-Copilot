
import streamlit as st
import pandas as pd


def load_dataset(uploaded_file):

    if uploaded_file is None:
        return None

    try:

        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        else:
            df = pd.read_excel(uploaded_file)

        st.session_state["shared_df"] = df
        st.session_state["dataset_name"] = uploaded_file.name

        return df

    except Exception as e:

        st.error(f"Dataset loading error: {e}")
        return None


def get_active_dataset():

    return st.session_state.get("shared_df", None)


def get_dataset_name():

    return st.session_state.get("dataset_name", "No dataset loaded")


def clear_dataset():

    st.session_state.pop("shared_df", None)
    st.session_state.pop("dataset_name", None)
