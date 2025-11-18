import streamlit as st
import pandas as pd
from app_utils import fetch_coach_data


coach_data = fetch_coach_data().get("coach_data")
st.title("Coaches Table")
st.divider()

st.header("Coaches and their Associated Teams")
st.dataframe(coach_data.fillna("-"), hide_index=True)
st.divider()

st.header("Select options to filter the Coach data")
col = st.columns(2)
selected_col = col[0].selectbox(
    "Select a column to filter", 
    ["Coach name", "Associated Team"], None)
selected_val = col[1].selectbox(
    "Select a value to filter", 
    coach_data[selected_col].unique() if selected_col else [], None)
st.dataframe(coach_data.loc[
    coach_data[selected_col]==selected_val, 
    [col for col in coach_data.columns if col!="S.No"]
    ].reset_index(drop=True) if selected_val else pd.DataFrame())