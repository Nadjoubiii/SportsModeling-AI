import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


PLOTLY_STATIC_CONFIG = {
    "displayModeBar": False,
    "staticPlot": True,
    "scrollZoom": False,
}


TEAM_DATA = {
    "Team A": {"wins": 95, "losses": 67, "run_diff": 185, "offense": 4.82, "defense": 3.94, "speed": 75, "power": 85, "consistency": 81},
    "Team B": {"wins": 92, "losses": 70, "run_diff": 162, "offense": 4.75, "defense": 4.01, "speed": 80, "power": 82, "consistency": 78},
    "Team C": {"wins": 88, "losses": 74, "run_diff": 101, "offense": 4.51, "defense": 4.12, "speed": 74, "power": 79, "consistency": 76},
    "Team D": {"wins": 85, "losses": 77, "run_diff": 62, "offense": 4.38, "defense": 4.20, "speed": 71, "power": 76, "consistency": 73},
    "Team E": {"wins": 80, "losses": 82, "run_diff": -18, "offense": 4.19, "defense": 4.36, "speed": 69, "power": 72, "consistency": 70}
}


def _team_metrics_df(team_name):
    team = TEAM_DATA[team_name]
    return pd.DataFrame(
        {
            "Metric": ["Wins", "Losses", "Run Diff", "Offensive Rating"],
            "Value": [team["wins"], team["losses"], team["run_diff"], team["offense"]],
        }
    )


def _build_standings():
    rows = []
    for team_name, values in TEAM_DATA.items():
        games = values["wins"] + values["losses"]
        rows.append(
            {
                "Team": team_name,
                "Wins": values["wins"],
                "Losses": values["losses"],
                "Win%": round(values["wins"] / games, 3),
            }
        )

    standings = pd.DataFrame(rows).sort_values(["Win%", "Wins"], ascending=[False, False]).reset_index(drop=True)
    standings.insert(0, "Rank", range(1, len(standings) + 1))
    return standings


def _comparison_value(team_name, metric):
    team = TEAM_DATA[team_name]
    if metric == "Win Rate":
        games = team["wins"] + team["losses"]
        return round((team["wins"] / games) * 100, 1)
    if metric == "Offense":
        return team["offense"]
    if metric == "Defense":
        return team["defense"]
    return round((team["offense"] * 0.4) + ((100 - team["defense"] * 10) * 0.25) + (team["power"] * 0.2) + (team["consistency"] * 0.15), 1)

def render(sport):
    """Team Analysis Tab - Team performance and comparison"""
    
    st.markdown("## 👥 Team Analysis & Comparison")
    
    col1, col2, col3 = st.columns(3)
    
    teams = list(TEAM_DATA.keys())

    with col1:
        team1 = st.selectbox("Select Team 1", teams)
    
    with col2:
        team2_options = [team for team in teams if team != team1]
        team2 = st.selectbox("Select Team 2", team2_options)
    
    with col3:
        metric = st.selectbox("Compare By", ["Win Rate", "Offense", "Defense", "Advanced Stats"])
    
    st.markdown("---")
    
    # Team standings
    st.markdown("### League Standings")
    standings = _build_standings()
    st.table(standings)
    
    st.markdown("---")
    
    # Comparison visualization
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"### {team1} Overview")
        team_metrics = _team_metrics_df(team1)
        
        fig = px.bar(team_metrics, x="Metric", y="Value", title=f"{team1} Stats")
        fig.update_layout(hovermode=False, uirevision=f"{team1}_overview")
        st.plotly_chart(fig, use_container_width=True, config=PLOTLY_STATIC_CONFIG, key=f"{team1}_overview_chart")
    
    with col2:
        st.markdown(f"### {team2} Overview")
        team_metrics2 = _team_metrics_df(team2)
        
        fig2 = px.bar(team_metrics2, x="Metric", y="Value", title=f"{team2} Stats")
        fig2.update_layout(hovermode=False, uirevision=f"{team2}_overview")
        st.plotly_chart(fig2, use_container_width=True, config=PLOTLY_STATIC_CONFIG, key=f"{team2}_overview_chart")

    st.markdown("### Selected Metric Comparison")
    comparison_df = pd.DataFrame(
        {
            "Team": [team1, team2],
            "Value": [_comparison_value(team1, metric), _comparison_value(team2, metric)]
        }
    )
    comparison_fig = px.bar(comparison_df, x="Team", y="Value", title=f"{metric} Comparison")
    comparison_fig.update_layout(hovermode=False, uirevision="team_metric_comparison")
    st.plotly_chart(comparison_fig, use_container_width=True, config=PLOTLY_STATIC_CONFIG, key="team_metric_comparison_chart")
    
    st.markdown("---")
    
    # Radar chart for comparison
    st.markdown("### Radar Comparison")
    
    categories = ["Offense", "Defense", "Speed", "Power", "Consistency"]
    team1_vals = [TEAM_DATA[team1]["offense"] * 20, (5.0 - TEAM_DATA[team1]["defense"]) * 20, TEAM_DATA[team1]["speed"], TEAM_DATA[team1]["power"], TEAM_DATA[team1]["consistency"]]
    team2_vals = [TEAM_DATA[team2]["offense"] * 20, (5.0 - TEAM_DATA[team2]["defense"]) * 20, TEAM_DATA[team2]["speed"], TEAM_DATA[team2]["power"], TEAM_DATA[team2]["consistency"]]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=team1_vals,
        theta=categories,
        fill='toself',
        name=team1
    ))
    fig.add_trace(go.Scatterpolar(
        r=team2_vals,
        theta=categories,
        fill='toself',
        name=team2
    ))
    
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        showlegend=True,
        height=500,
        hovermode=False,
        uirevision="team_radar"
    )
    
    st.plotly_chart(fig, use_container_width=True, config=PLOTLY_STATIC_CONFIG, key="team_radar_chart")
    
    st.markdown("---")
    
    # Head to head
    st.markdown("### Head-to-Head Record")
    h2h_seed = sum(ord(ch) for ch in f"{sport}:{team1}:{team2}")
    team1_wins = 3 + (h2h_seed % 6)
    team2_wins = 8 - team1_wins
    h2h = pd.DataFrame({
        "Stat": ["Games Played", f"{team1} Wins", f"{team2} Wins", "Avg Score Diff"],
        "Value": [8, team1_wins, team2_wins, round((TEAM_DATA[team1]["offense"] - TEAM_DATA[team2]["offense"]) * 2.5, 1)]
    })
    st.table(h2h)
