import streamlit as st
from app_utils import fetch_data


data = fetch_data()
st.title("Welcome to NCAAFB Dashboard")
st.divider()

st.header("Overview")
col = st.columns(3)
col[0].metric(
    "Total No. of Teams", 
    value=data.get("no_of_teams"), 
    border=True)
col[1].metric(
    "Total No. of Active Players", 
    value=data.get("no_of_active_players"), 
    border=True)
col[2].metric(
    "Total No. of Seasons", 
    value=data.get("no_of_seasons"), 
    border=True)
col[0].metric(
    "Total No. of Coaches", 
    value=data.get("no_of_coaches"), 
    border=True)
col[1].metric(
    "Total No. of Venues", 
    value=data.get("no_of_venues"), 
    border=True)
col[2].metric(
    "Total No. of Conferences", 
    value=data.get("no_of_conferences"), 
    border=True)
st.divider()


st.header("Teams and their Conferences")
# with st.expander("Click to view the data"):
st.dataframe(data.get("teams_and_their_conferences"), hide_index=True)
st.divider()

st.header("No. of Games played by each Active players")
# with st.expander("Click to view the data"):
st.dataframe(data.get("no_of_games_played_by_active_players"), hide_index=True)
st.divider()

st.header("Seasons and their status")
# with st.expander("Click to view the data"):
st.dataframe(data.get("seasons_and_their_status"), hide_index=True)
