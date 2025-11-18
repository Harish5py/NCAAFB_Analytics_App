import streamlit as st
import pandas as pd
from app_utils import fetch_analysis_data


analysis_data = fetch_analysis_data()
top5_ranking_teams_across_multiple_Seasons = analysis_data.get(
    "top5_ranking_teams_across_multiple_Seasons")
avg_ranking_pts_per_team_by_season = analysis_data.get(
    "avg_ranking_pts_per_team_by_season")
first_place_votes_of_each_teams_across_weeks = analysis_data.get(
    "first_place_votes_of_each_teams_across_weeks")
players_appeared_in_multi_season_for_same_team = analysis_data.get(
    "players_appeared_in_multi_season_for_same_team")
most_common_player_position_and_their_distrib_across_teams = analysis_data.get(
    "most_common_player_position_and_their_distrib_across_teams")

st.title("Possible Analysis")
st.divider()


st.header("1. Which teams have maintained Top 5 rankings across multiple seasons?")
with st.expander("Expand to view the MySQL query"):
    st.code(top5_ranking_teams_across_multiple_Seasons.get("query"), language="sql")
st.dataframe(top5_ranking_teams_across_multiple_Seasons.get("result"), hide_index=True)
st.divider()

st.header("2. What are the average ranking points per team by season?")
with st.expander("Expand to view the MySQL query"):
    st.code(avg_ranking_pts_per_team_by_season.get("query"), language="sql")
st.dataframe(avg_ranking_pts_per_team_by_season.get("result"), hide_index=True)
st.divider()

st.header("3. How many first-place votes did each team receive across weeks?")
with st.expander("Expand to view the MySQL query"):
    st.code(first_place_votes_of_each_teams_across_weeks.get("query"), language="sql")
st.dataframe(first_place_votes_of_each_teams_across_weeks.get("result"), hide_index=True)
st.divider()

st.header("4. Which players have appeared in multiple seasons for the same team?")
with st.expander("Expand to view the MySQL query"):
    st.code(players_appeared_in_multi_season_for_same_team.get("query"), language="sql")
st.dataframe(players_appeared_in_multi_season_for_same_team.get("result"), hide_index=True)
st.divider()

st.header("5. What are the most common player positions and their distribution across teams?")
with st.expander("Expand to view the MySQL query"):
    st.code(most_common_player_position_and_their_distrib_across_teams.get("query"), language="sql")
st.dataframe(most_common_player_position_and_their_distrib_across_teams.get("result"), hide_index=True)
