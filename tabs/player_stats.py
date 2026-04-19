import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from data.sample_data import get_player_stats


PLOTLY_STATIC_CONFIG = {
    "displayModeBar": False,
    "staticPlot": True,
    "scrollZoom": False,
}

def render(sport):
    """Player Stats Tab - Individual player analysis and lookup"""
    
    st.markdown("## 📊 Player Statistics & Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        player_name = st.text_input("Search Player", placeholder="e.g., Aaron Judge")
    
    with col2:
        season = st.selectbox("Season", ["2025", "2024", "2023", "2022", "2021"])
    
    st.markdown("---")
    
    # Get sample data
    if player_name:
        player_data = get_player_stats(sport, player_name, season)
        
        if player_data is not None:
            # Player profile
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Player", player_data.get("name", "N/A"))
            with col2:
                st.metric("Team", player_data.get("team", "N/A"))
            with col3:
                st.metric("Position", player_data.get("position", "N/A"))
            with col4:
                st.metric("Season", season)
            
            st.markdown("### Advanced Stats")
            
            # Build a stable, formatted stats table for clearer display.
            stats_rows = [
                ("AVG", player_data.get("avg", 0.0), "{:.3f}"),
                ("HR", player_data.get("hr", 0), "{:.0f}"),
                ("RBI", player_data.get("rbi", 0), "{:.0f}"),
                ("OPS", player_data.get("ops", 0.0), "{:.3f}"),
                ("WAR", player_data.get("war", 0.0), "{:.1f}")
            ]
            stats_df = pd.DataFrame(
                [{"Stat": name, "Value": fmt.format(value)} for name, value, fmt in stats_rows]
            )
            st.table(stats_df)
            
            # Career trend
            st.markdown("### Career Trend")
            start_year = int(season) - 5
            years = [str(y) for y in range(start_year, int(season) + 1)]

            # Deterministic synthetic trend so results are stable per player/sport.
            seed = sum(ord(ch) for ch in f"{sport}:{player_name.strip().lower()}:{season}")
            rng = np.random.default_rng(seed)
            base = float(player_data.get("war", 4.0))
            trend_values = np.clip(base - 1.5 + np.linspace(0, 1.8, len(years)) + rng.normal(0, 0.18, len(years)), 0.5, 10.0)

            trend_data = pd.DataFrame({
                "Season": years,
                "Performance (WAR)": np.round(trend_values, 2)
            })
            fig = px.line(trend_data, x="Season", y="Performance (WAR)", markers=True)
            fig.update_layout(yaxis_title="WAR", hovermode=False, uirevision="player_trend")
            st.plotly_chart(fig, use_container_width=True, config=PLOTLY_STATIC_CONFIG, key="player_trend_chart")
    
    else:
        st.markdown("### 👈 Enter a player name to view detailed statistics")
        
        st.markdown("### Top Players (Demo Data)")
        top_players = pd.DataFrame({
            "Name": ["Player A", "Player B", "Player C", "Player D", "Player E"],
            "Team": ["Team 1", "Team 2", "Team 3", "Team 4", "Team 5"],
            "Position": ["1B", "OF", "SS", "C", "2B"],
            "AVG": [.325, .318, .310, .305, .302],
            "HR": [42, 38, 35, 32, 30],
            "RBI": [118, 115, 110, 105, 102],
            "WAR": [6.5, 6.2, 5.8, 5.5, 5.2]
        })
        st.table(top_players)
