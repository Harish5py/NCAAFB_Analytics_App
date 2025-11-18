import streamlit as st
import pandas as pd
from app_utils import fetch_players_data
import plotly.express as px


players_data = fetch_players_data().get("players_data")
st.title("Players Explorer")
st.divider()

st.header("Active Player's data")
st.dataframe(players_data, hide_index=True)
st.divider()

st.header("Select options to filter the Player's data")
col = st.columns(2)
selected_col = col[0].selectbox(
    "Select a column to filter", 
    ["Player name", "Team name", "Position", "Eligibility"], None)
selected_val = col[1].selectbox(
    "Select a value to filter", 
    players_data[selected_col].unique() if selected_col else [], None)
st.dataframe(players_data.loc[
    players_data[selected_col]==selected_val, 
    [col for col in players_data.columns if col!="S.No"]
    ].reset_index(drop=True) if selected_val else pd.DataFrame())
st.divider()

st.header("Player positions")
chart_data = players_data.Position.value_counts().reset_index()
fig = px.pie(
    chart_data, names="Position", values="count", hole=0.5)
st.plotly_chart(fig)