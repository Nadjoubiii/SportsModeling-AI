import streamlit as st
import pandas as pd
import plotly.graph_objects as go

def render(sport):
    """Predictions Dashboard Tab - View upcoming predictions"""
    
    st.markdown("## 📈 Predictions Dashboard")
    st.markdown(f"*AI-powered predictions for {sport} games and player performance*")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Upcoming Predictions", "12", "games")
    with col2:
        st.metric("Model Accuracy", "84.7%", "↑ 2.3%")
    with col3:
        st.metric("Confidence Avg", "78.3%", "→ 0.1%")
    
    st.markdown("---")
    
    st.markdown("### Game Predictions")
    
    # Sample predictions data
    predictions = pd.DataFrame({
        "Date": ["2025-04-20", "2025-04-21", "2025-04-22", "2025-04-23", "2025-04-24"],
        "Home Team": ["Team A", "Team B", "Team C", "Team D", "Team E"],
        "Away Team": ["Team B", "Team C", "Team D", "Team E", "Team A"],
        "Predicted Winner": ["Team A", "Team B", "Team C", "Team D", "Team E"],
        "Confidence": [78.5, 72.3, 81.2, 65.8, 76.4],
        "Predicted Score": ["4-2", "3-1", "5-2", "2-1", "4-3"]
    })
    
    # Display with color coding
    st.dataframe(
        predictions.style.format({
            "Confidence": "{:.1f}%"
        }),
        use_container_width=True,
        hide_index=True
    )
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Confidence Distribution")
        
        confidence_data = pd.DataFrame({
            "Confidence Range": ["60-70%", "70-80%", "80-90%", "90-100%"],
            "Count": [3, 5, 6, 2]
        })
        
        fig = go.Figure(data=[
            go.Bar(x=confidence_data["Confidence Range"], y=confidence_data["Count"])
        ])
        fig.update_layout(title="Predictions by Confidence Level")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Model Performance Over Time")
        
        performance = pd.DataFrame({
            "Week": ["Week 1", "Week 2", "Week 3", "Week 4", "Week 5"],
            "Accuracy": [81.2, 82.5, 84.7, 83.9, 85.1]
        })
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=performance["Week"],
            y=performance["Accuracy"],
            mode='lines+markers',
            name='Accuracy'
        ))
        fig.update_layout(title="Weekly Prediction Accuracy")
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("### Player Performance Predictions")
    
    player_preds = pd.DataFrame({
        "Player": ["Player 1", "Player 2", "Player 3", "Player 4", "Player 5"],
        "Team": ["Team A", "Team B", "Team C", "Team D", "Team E"],
        "Prediction Type": ["Points", "Rebounds", "Assists", "Points", "Rebounds"],
        "Predicted Value": [24.5, 8.2, 6.1, 28.3, 9.7],
        "Confidence": [82.1, 75.3, 68.9, 87.2, 79.4]
    })
    
    st.dataframe(
        player_preds.style.format({
            "Predicted Value": "{:.1f}",
            "Confidence": "{:.1f}%"
        }),
        use_container_width=True,
        hide_index=True
    )
    
    st.markdown("---")
    
    st.markdown("### Advanced Filters")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        min_conf = st.slider("Min Confidence", 0, 100, 70)
    with col2:
        pred_type = st.selectbox("Prediction Type", ["All", "Win/Loss", "Score", "Player Stats"])
    with col3:
        timeframe = st.selectbox("Timeframe", ["Next 7 Days", "Next 14 Days", "All Upcoming"])
    
    if st.button("🔍 Apply Filters"):
        st.info(f"Filters applied: Confidence > {min_conf}%, Type: {pred_type}, Timeframe: {timeframe}")
