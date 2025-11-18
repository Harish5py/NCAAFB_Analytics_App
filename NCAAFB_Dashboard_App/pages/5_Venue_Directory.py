import streamlit as st
import pandas as pd
from app_utils import fetch_venue_data


venue_data = fetch_venue_data().get("venue_data")
map_data = fetch_venue_data().get("map_data")
st.title("Venue Directory")
st.divider()

st.header("Available Venue data")
st.dataframe(venue_data, hide_index=True)
st.divider()

st.header("Select options to filter the Venue data")
col = st.columns(2)
selected_col = col[0].selectbox(
    "Select a column to filter", 
    ["State", "Surface"], None)
selected_val = col[1].selectbox(
    "Select a value to filter", 
    venue_data[selected_col].unique() if selected_col else [], None)
st.dataframe(venue_data.loc[
    venue_data[selected_col]==selected_val, 
    [col for col in venue_data.columns if col!="S.No"]
    ].reset_index(drop=True) if selected_val else pd.DataFrame())
st.divider()

st.header("Map")
st.map(map_data, color="#e1ff00ff")
