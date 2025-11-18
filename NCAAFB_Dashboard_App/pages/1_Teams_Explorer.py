import streamlit as st
import pandas as pd
from app_utils import fetch_teams_data


teams_data = fetch_teams_data().get("teams_conferences_venues_divisions_data")
st.title("Teams Explorer")
st.divider()

st.header("Available Team data")
st.dataframe(teams_data[
    ["S.No", "Team name", "Team market", "Team alias", "Conference name", "Venue name"]
    ], hide_index=True)
st.divider()

st.header("Select options to filter the Team data")
col = st.columns(2)
selected_col = col[0].selectbox(
    "Select a column to filter", 
    ["Team name", "Team alias", "Conference name", "Division name", "City", "State"], 
    None)
selected_val = col[1].selectbox(
    "Select a value to filter", 
    teams_data[selected_col].unique() if selected_col else [], 
    None)
st.dataframe(
    teams_data.loc[
        teams_data[selected_col]==selected_val, 
        [col for col in teams_data.columns if col!="S.No"]
    ].reset_index(drop=True) if selected_col else pd.DataFrame())
st.divider()

teams_roster_data = fetch_teams_data().get("team_roster")
st.header("Select a Team name to filter the Team roster data")
selected_team = st.selectbox("Select a value", teams_roster_data["Team name"].unique(), None)
st.dataframe(
    teams_roster_data.loc[
        teams_roster_data["Team name"]==selected_team, 
        [col for col in teams_roster_data.columns if col!="S.No"]
        ].reset_index(drop=True) if selected_team else pd.DataFrame())
