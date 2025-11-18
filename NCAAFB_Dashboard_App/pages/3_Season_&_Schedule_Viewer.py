import streamlit as st
import pandas as pd
import plotly.express as px
from app_utils import fetch_season_data


season_data = fetch_season_data().get("season_data")
season_ranking_data = fetch_season_data().get("season_ranking_data")
st.title("Season & Schedule Viewer")
st.divider()

st.header("Available Season data")
st.dataframe(season_data, hide_index=True)
st.divider()

st.header("Total points of the available Teams secured in each Season")
st.dataframe(season_ranking_data, hide_index=True)

fig = px.line(
    season_ranking_data,
    x="Season year",
    y="Team point",
    color="Team name",
    # markers=True,
    title="Total points of the available Teams secured in each Season"
)
st.plotly_chart(fig)