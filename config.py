"""
SportsAI Pro Configuration
Central configuration for all app settings
"""

import os
from dotenv import load_dotenv

load_dotenv()

# App Configuration
APP_NAME = "SportsAI Pro"
APP_VERSION = "1.0.0"
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

# Sports Configuration
SUPPORTED_SPORTS = [
    "MLB",
    "NBA", 
    "NFL",
    "NHL",
    "Soccer",
    "Tennis (ATP/WTA)"
]

# Data Sources
DATA_SOURCES = [
    "ESPN",
    "Stats API",
    "Custom Upload"
]

# ML Models
ML_MODELS = [
    "Linear Regression",
    "Random Forest",
    "Gradient Boosting",
    "Neural Network",
    "XGBoost"
]

# Target Variables
TARGET_VARIABLES = [
    "Win Prediction",
    "Player Performance",
    "Score Prediction",
    "Injury Risk"
]

# Features
DEFAULT_FEATURES = [
    "Historical AVG",
    "Games Played",
    "Team Win%",
    "Recent Form"
]

ALL_FEATURES = [
    "Player Age",
    "Games Played",
    "Historical AVG",
    "Team Win%",
    "Home/Away",
    "Opponent Rank",
    "Recent Form",
    "Injury Status",
    "Team Offensive Rating",
    "Team Defensive Rating"
]

# Model Parameters
MODEL_PARAMS = {
    "test_size": 0.2,
    "random_state": 42,
    "max_depth": 10,
    "n_estimators": 100,
    "learning_rate": 0.1
}

# UI Configuration
PAGE_CONFIG = {
    "page_title": "SportsAI Pro",
    "page_icon": "🏆",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Metrics & Goals
METRICS = {
    "target_accuracy": 0.85,
    "min_confidence": 0.60,
    "max_predictions_per_day": 100
}

# Cache Settings
CACHE_DURATION = 3600  # 1 hour in seconds
CACHE_ENABLED = True

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

def get_sports_api_info():
    """Get information about available sports APIs"""
    return {
        "free_apis": [
            {
                "name": "ESPN API",
                "url": "https://www.espn.com/apis/",
                "sports": ["MLB", "NBA", "NFL", "NHL", "Soccer"]
            },
            {
                "name": "MLB Stats API",
                "url": "https://statsapi.mlb.com/",
                "sports": ["MLB"]
            },
            {
                "name": "Football Data API",
                "url": "https://www.football-data.org/",
                "sports": ["Soccer"]
            }
        ],
        "paid_apis": [
            {
                "name": "SportsData.io",
                "url": "https://sportsdata.io/",
                "tier": "Pro"
            },
            {
                "name": "Sportradar",
                "url": "https://www.sportradar.com/",
                "tier": "Enterprise"
            }
        ]
    }
