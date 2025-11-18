import streamlit as st
import pandas as pd
from sqlalchemy import create_engine


@st.cache_resource(ttl=300)
def get_conn():
    return create_engine("mysql+mysqlconnector://" \
    "4WbWyupWCd3hqWf.root:tNYOux4d2tMVPa1T@" \
    "gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/NCAAFB")

def execute_query(query):
    df = pd.read_sql(query, con=get_conn())
    return df

@st.cache_data(ttl=300)
def fetch_data():
    return {
        "no_of_teams": execute_query(
            "select count(distinct team_id) from Teams").values[0],
        "no_of_active_players": execute_query(
            """select count(distinct player_id) from Players 
            where status='ACT'""").values[0],
        "no_of_seasons": execute_query(
            "select count(distinct season_id) from Seasons").values[0],
        "no_of_coaches": execute_query(
            "select count(distinct coach_id) from Coaches").values[0],
        "no_of_venues": execute_query(
            "select count(distinct venue_id) from Venues").values[0],
        "no_of_conferences": execute_query(
            "select count(distinct conference_id) from Conferences").values[0],
        "teams_and_their_conferences": execute_query(
            """select row_number() over (order by t.name, c.name) as `S.No`, 
            t.name as `Team name`, c.name as `Conferences name` from Teams t 
            join Conferences c on t.conference_id=c.conference_id"""),
        "no_of_games_played_by_active_players": execute_query(
            """select row_number() over (order by p.player_id) as `S.No`, 
            concat(p.first_name, ', ', p.last_name) as `Player name`, 
            count(*) as `Games played` from Players p join Player_Statistics ps 
            on p.player_id=ps.player_id where status='ACT' 
            group by p.player_id limit 20"""),
        "seasons_and_their_status": execute_query(
            """select row_number() over (order by year desc) as `S.No`, 
            year as `Year`, status as `Status` from Seasons order by year desc""")
    }

st.cache_data(ttl=300)
def fetch_teams_data():
    return {
        "teams_conferences_venues_divisions_data": execute_query(
            """select row_number() over (order by t.name) as `S.No`, t.name as `Team name`, 
            t.market as `Team market`, t.alias as `Team alias`, c.name as `Conference name`, 
            d.name as `Division name`, v.name as `Venue name`, v.city as City, v.state as State, 
            v.country as Country, v.zip as Zip, v.address as Address, v.capacity as Capacity, 
            v.surface as Surface from Teams t 
            join Conferences c on t.conference_id=c.conference_id 
            join Venues v on t.venue_id=v.venue_id
            join Divisions d on t.division_id=d.division_id"""),
        "team_roster": execute_query(
            """select row_number() over (order by name) as `S.No`, name as `Team name`, 
            market as Market, alias as Alias, founded as Founded, mascot as Mascot, 
            fight_song as `Fight song`, championships_won as `Championships won` from Teams""")
    }

st.cache_data(ttl=300)
def fetch_players_data():
    return {
        "players_data": execute_query(
            """select row_number() over (order by concat(p.first_name, ' ', p.last_name)) as `S.No`, 
            concat(p.first_name, ' ', p.last_name) as `Player name`, p.birth_place as `Birth place`, 
            p.position as Position, p.eligibility as Eligibility, p.height as Height, p.weight as Weight,
            t.name as `Team name` from Players p join Teams t on p.team_id=t.team_id""")
    }

st.cache_data(ttl=300)
def fetch_season_data():
    return {
        "season_data": execute_query(
            """select row_number() over (order by year) as `S.No`, year as `Season year`, 
            start_date as `Start date`, end_date as `End date`, status as Status from Seasons"""),
        "season_ranking_data": execute_query(
            """select row_number() over (order by s.year desc, 
            sum(r.points) desc) as `S.No`, 
            s.year as `Season year`, t.name as `Team name`, 
            sum(r.points) as `Team point` from Rankings r 
            join Teams t on r.team_id=t.team_id
            join Seasons s on r.season_id=s.season_id
            group by s.year, t.name"""
        )
    }

st.cache_data(ttl=300)
def fetch_ranking_data():
    return {
        "ranking_data": execute_query(
            """select row_number() over (order by s.year desc, r.week) as `S.No`, s.year as `Season year`, 
            r.week as `Week`, t.name as `Team name`, r.rank as `Rank`,  
            r.points as `Points`, r.fp_votes as `First-place votes`, r.wins as `Wins`, r.losses as `Losses`, 
            r.ties as `Ties` from Seasons s 
            join Rankings r on s.season_id=r.season_id
            join Teams t on r.team_id=t.team_id""")
    }

st.cache_data(ttl=300)
def fetch_venue_data():
    return {
        "venue_data": execute_query(
            """select row_number() over (order by name) as `S.No`, name as `Venue name`, 
            city as `City`, state as `State`, capacity as `Capacity`, surface as `Surface` 
            from Venues"""),
        "map_data": execute_query(
            """select latitude, longitude from Venues"""
        )
    }

st.cache_data(ttl=300)
def fetch_coach_data():
    return {
        "coach_data": execute_query(
            """select row_number() over (order by c.full_name) as `S.No`, 
            c.full_name as `Coach name`, c.position as `Position`, 
            t.name as `Associated Team`, t.market as `Team market` 
            from Coaches c join Teams t on c.team_id=t.team_id""")
    }

st.cache_data(ttl=300)
def fetch_analysis_data():
    query1 = """
    select row_number() over (order by t.name) as `S.No`, 
    t.name as `Team name`, 
    count(distinct r.season_id) as `Top 5 ranked season count` 
    from Rankings r join Teams t on r.team_id=t.team_id
    where r.rank<=5 group by t.name 
    having count(distinct r.season_id)>1"""

    query2 = """
    select row_number() over (order by s.year desc, 
    t.name) as `S.No`, t.name as `Team name`, 
    s.year as `Season year`, avg(points) as `Avg Ranking Point` 
    from Rankings r join Seasons s 
    on r.season_id=s.season_id
    join Teams t on t.team_id=r.team_id
    group by s.year, t.name;"""

    query3 = """
    select row_number() over (
    order by sum(ifnull(fp_votes,0)) desc) as `S.No`, 
    t.name as `Team name`, 
    sum(ifnull(fp_votes,0)) as `No of First-place votes` 
    from Rankings r join Teams t 
    on r.team_id=t.team_id group by t.name;"""

    query4 = """
    select row_number() over (
    order by concat(p.first_name, ' ', p.last_name), 
    t.name) as `S.No`, 
    concat(p.first_name, ' ', p.last_name) as `Player name`, 
    t.name as `Team name`, count(distinct ps.season_id) as `Season count` 
    from Player_Statistics ps join Players p 
    on ps.player_id=p.player_id
    join Teams t on ps.team_id=t.team_id
    group by p.first_name, p.last_name, t.name
    having count(distinct ps.season_id)>1;"""

    query5 = """
    select row_number() over (order by p.position) as `S.No`, 
    position as `Position`, t.name as `Team name`, 
    count(*) as `No of players` from Players p join Teams t 
    on p.team_id=t.team_id group by p.position, t.name;"""

    return {
        "top5_ranking_teams_across_multiple_Seasons": {
            "query": query1,
            "result": execute_query(query1)
        },
        "avg_ranking_pts_per_team_by_season": {
            "query": query2,
            "result": execute_query(query2)
        },
        "first_place_votes_of_each_teams_across_weeks": {
            "query": query3,
            "result": execute_query(query3)
        },
        "players_appeared_in_multi_season_for_same_team": {
            "query": query4,
            "result": execute_query(query4)
        },
        "most_common_player_position_and_their_distrib_across_teams":{
            "query": query5,
            "result": execute_query(query5)
        }
    }