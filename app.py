import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from tabs import (
    ai_assistant,
    player_stats,
    team_analysis,
    model_builder,
    predictions
)

# Page configuration
st.set_page_config(
    page_title="SportsAI Pro",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-size: 1.1rem;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("# 🏆 SportsAI Pro")
st.markdown("### AI-Powered Sports Analytics & Predictive Modeling")

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    
    sport = st.selectbox(
        "Select Sport",
        ["MLB", "NBA", "NFL", "NHL", "Soccer", "Tennis (ATP/WTA)"]
    )
    
    data_source = st.selectbox(
        "Data Source",
        ["ESPN", "Stats API", "Custom Upload"]
    )
    
    st.markdown("---")
    st.markdown("### About")
    st.info(
        "SportsAI Pro combines AI analysis with machine learning to provide "
        "comprehensive sports insights, player analysis, team comparisons, and "
        "predictive models across major sports leagues."
    )

# Main tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🤖 AI Assistant",
    "📊 Player Stats",
    "👥 Team Analysis",
    "🔮 Predictive Models",
    "📈 Dashboard"
])

with tab1:
    ai_assistant.render(sport)

with tab2:
    player_stats.render(sport)

with tab3:
    team_analysis.render(sport)

with tab4:
    model_builder.render(sport)

with tab5:
    predictions.render(sport)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p style='color: #888;'>SportsAI Pro © 2026 | Powered by Python • Streamlit • ML</p>
</div>
""", unsafe_allow_html=True)
