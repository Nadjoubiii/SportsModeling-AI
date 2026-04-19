import pandas as pd

def get_player_stats(sport, player_name, season):
    """Get sample player statistics"""
    
    # Sample data for demo
    player_data = {
        "name": player_name.title(),
        "team": "Team A",
        "position": "DH",
        "season": season,
        "avg": 0.312,
        "hr": 42,
        "rbi": 118,
        "ops": 0.947,
        "war": 6.5,
        "ab": 525,
        "h": 164,
        "sb": 8,
        "cs": 2,
        "bb": 68,
        "so": 95
    }
    
    return player_data


def get_team_standings(sport):
    """Get league standings for a sport"""
    
    standings = pd.DataFrame({
        "Rank": range(1, 6),
        "Team": ["Team A", "Team B", "Team C", "Team D", "Team E"],
        "Wins": [95, 92, 88, 85, 80],
        "Losses": [67, 70, 74, 77, 82],
        "Win%": [0.587, 0.568, 0.543, 0.525, 0.494],
        "Games Back": ["-", "3.0", "7.0", "10.0", "15.0"]
    })
    
    return standings


def get_historical_stats(player_name, seasons):
    """Get historical stats for a player across multiple seasons"""
    
    history = pd.DataFrame({
        "Season": seasons,
        "AVG": [0.295, 0.301, 0.308, 0.312],
        "HR": [35, 38, 40, 42],
        "RBI": [105, 110, 115, 118],
        "OPS": [0.912, 0.925, 0.935, 0.947],
        "WAR": [5.2, 5.7, 6.1, 6.5]
    })
    
    return history


def get_sports_apis():
    """Get available sports data APIs"""
    
    apis = {
        "free": [
            {
                "name": "ESPN API",
                "sport": ["MLB", "NBA", "NFL", "NHL", "Soccer"],
                "url": "https://www.espn.com/apis/",
                "auth": "No",
                "rate_limit": "Moderate"
            },
            {
                "name": "Stats API (MLB)",
                "sport": ["MLB"],
                "url": "https://statsapi.mlb.com/",
                "auth": "No",
                "rate_limit": "High"
            },
            {
                "name": "API-Football",
                "sport": ["Soccer"],
                "url": "https://api-football-v1.p.rapidapi.com/",
                "auth": "Key",
                "rate_limit": "Limited"
            },
            {
                "name": "Tennis Explorer API",
                "sport": ["Tennis"],
                "url": "https://www.tennisexplorer.com/",
                "auth": "No",
                "rate_limit": "Low"
            }
        ],
        "paid": [
            {
                "name": "SportsData.io",
                "url": "https://sportsdata.io/",
                "cost": "$$$",
                "features": "Complete data for all sports"
            },
            {
                "name": "Sportradar",
                "url": "https://www.sportradar.com/",
                "cost": "$$$",
                "features": "Real-time data, advanced analytics"
            }
        ]
    }
    
    return apis
