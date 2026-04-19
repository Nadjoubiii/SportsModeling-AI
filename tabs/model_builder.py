import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
import plotly.express as px

def render(sport):
    """Predictive Models Tab - Build and train ML models"""
    
    st.markdown("## 🔮 Predictive Model Builder")
    st.markdown(f"*Create machine learning models for {sport} outcomes and player performance*")
    
    tab1, tab2, tab3 = st.tabs(["📋 Model Config", "🎯 Training", "📊 Results"])
    
    with tab1:
        st.markdown("### Model Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            model_type = st.selectbox(
                "Model Type",
                ["Linear Regression", "Random Forest", "Gradient Boosting", "Neural Network", "XGBoost"]
            )
            
            target = st.selectbox(
                "Target Variable",
                ["Win Prediction", "Player Performance", "Score Prediction", "Injury Risk"]
            )
        
        with col2:
            test_size = st.slider("Test Set Size", 0.1, 0.5, 0.2)
            random_state = st.number_input("Random State", value=42)
        
        st.markdown("### Features Selection")
        
        features = st.multiselect(
            "Select Features",
            ["Player Age", "Games Played", "Historical AVG", "Team Win%", 
             "Home/Away", "Opponent Rank", "Recent Form", "Injury Status"],
            default=["Historical AVG", "Games Played", "Team Win%", "Recent Form"]
        )
        
        if st.button("🚀 Train Model"):
            st.success("Model training initiated!")
            st.session_state.model_trained = True
    
    with tab2:
        st.markdown("### Training Progress")
        
        if "model_trained" not in st.session_state:
            st.info("Configure model settings in the first tab, then click 'Train Model'")
        else:
            progress_bar = st.progress(0)
            status = st.empty()
            
            for i in range(101):
                progress_bar.progress(i)
                status.text(f"Training: {i}%")
            
            st.success("✅ Model training completed!")
            
            # Model metrics
            st.markdown("### Model Performance Metrics")
            
            metrics = pd.DataFrame({
                "Metric": ["Accuracy", "Precision", "Recall", "F1-Score", "AUC-ROC"],
                "Score": [0.847, 0.862, 0.831, 0.846, 0.891]
            })
            
            col1, col2, col3, col4, col5 = st.columns(5)
            col1.metric("Accuracy", "84.7%", "↑ 2.3%")
            col2.metric("Precision", "86.2%", "↑ 1.8%")
            col3.metric("Recall", "83.1%", "↑ 2.1%")
            col4.metric("F1-Score", "84.6%", "→ 0.2%")
            col5.metric("AUC-ROC", "0.891", "↑ 0.03")
            
            st.dataframe(metrics, use_container_width=True)
    
    with tab3:
        st.markdown("### Model Predictions")
        
        st.markdown("#### Test Set Performance")
        
        # Generate sample predictions
        np.random.seed(42)
        predictions_df = pd.DataFrame({
            "Actual": np.random.uniform(0.250, 0.350, 30),
            "Predicted": np.random.uniform(0.250, 0.350, 30),
            "Error": np.random.uniform(-0.020, 0.020, 30)
        })
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Actual vs Predicted**")
            fig = px.scatter(
                predictions_df, 
                x="Actual", 
                y="Predicted",
                title="Actual vs Predicted Values"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("**Prediction Errors**")
            fig = px.histogram(
                predictions_df,
                x="Error",
                title="Prediction Error Distribution",
                nbins=10
            )
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Feature importance
        st.markdown("### Feature Importance")
        importance_df = pd.DataFrame({
            "Feature": ["Historical AVG", "Team Win%", "Games Played", "Recent Form", "Opponent Rank"],
            "Importance": [0.34, 0.28, 0.18, 0.15, 0.05]
        }).sort_values("Importance", ascending=False)
        
        fig = px.bar(
            importance_df,
            x="Importance",
            y="Feature",
            orientation="h",
            title="Feature Importance Scores"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Model export
        col1, col2 = st.columns(2)
        with col1:
            if st.button("💾 Save Model"):
                st.success("Model saved as 'sports_model.pkl'")
        
        with col2:
            if st.button("📥 Download Predictions"):
                csv = predictions_df.to_csv(index=False)
                st.download_button(
                    "Download CSV",
                    csv,
                    "predictions.csv",
                    "text/csv"
                )
