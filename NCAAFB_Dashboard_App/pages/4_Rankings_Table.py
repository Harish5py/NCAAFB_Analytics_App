import streamlit as st
import pandas as pd
from app_utils import fetch_ranking_data


ranking_data = fetch_ranking_data().get("ranking_data")
st.title("Rankings Table")
st.divider()

st.header("Season-wise Weekly Ranking data")
st.dataframe(ranking_data, hide_index=True)
st.divider()

st.header("Select options to filter the Rankings data")
col = st.columns(2)
selected_col = col[0].selectbox(
    "Select a column to filter", 
    ["Team name", "Season year", "Week"], None)
selected_val = col[1].selectbox(
    "Select a value to filter", 
    ranking_data[selected_col].unique() if selected_col else [], None)
st.dataframe(ranking_data.loc[
    ranking_data[selected_col]==selected_val, 
    [col for col in ranking_data.columns if col!="S.No"]
    ].reset_index(drop=True) if selected_val else pd.DataFrame())
st.divider()

st.header("Filteration based on given Rank range")
st.caption(f"Min Rank: {ranking_data.Rank.min()} | Max Rank: {ranking_data.Rank.max()}")
rank_range = st.text_input("Enter the Rank range (eg: 1-5)", "")
try:
    if rank_range:
        min_rank, max_rank = rank_range.strip().split("-")
        min_rank, max_rank = int(min_rank.strip()), int(max_rank.strip())
        st.dataframe(ranking_data.loc[
            (ranking_data["Rank"]>=min_rank) & (ranking_data["Rank"]<=max_rank), 
            [col for col in ranking_data.columns if col!="S.No"]
            ].reset_index(drop=True))
    else:
        st.dataframe(pd.DataFrame())
except:
    st.warning("Enter the Rank range in correct format")
