# SportsAI Pro - README

## 🏆 About SportsAI Pro

SportsAI Pro is an AI-powered sports analytics and predictive modeling platform built with Streamlit. The application combines:

- **🤖 AI Assistant**: Ask questions about player/team analysis with AI-powered responses
- **📊 Player Statistics**: Look up detailed player stats and career trends
- **👥 Team Analysis**: Compare teams, view standings, and analyze head-to-head records
- **🔮 Predictive Models**: Build custom ML models for sports predictions
- **📈 Predictions Dashboard**: View upcoming game predictions and model performance

## 🎯 Supported Sports

- MLB (Baseball)
- NBA (Basketball)
- NFL (Football)
- NHL (Hockey)
- Soccer
- Tennis (ATP/WTA)

## ⚙️ Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Setup

1. **Clone or download the project**
   ```bash
   cd SportsModeling-AI
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment variables** (optional for AI features)
   ```bash
   cp .env.example .env
   # Edit .env and add your DeepSeek API key
   ```

## 🚀 Running the App

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 📦 Deployment

### Option 1: Deploy to Streamlit Cloud (Recommended)

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Go to [Streamlit Cloud](https://share.streamlit.io/)**
   - Sign in with GitHub
   - Click "New app"
   - Select your repository, branch, and main file (app.py)
   - Click "Deploy"

### Option 2: Deploy to Heroku

1. **Create `Procfile`**
   ```
   web: streamlit run --logger.level=error --server.port=$PORT app.py
   ```

2. **Create `setup.sh`**
   ```bash
   mkdir -p ~/.streamlit/
   echo "[server]
   port = $PORT
   enableCORS = false
   headless = true
   " > ~/.streamlit/config.toml
   ```

3. **Deploy**
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Option 3: Deploy to AWS/Azure/Google Cloud

Follow platform-specific containerization guides for Docker deployment.

## 🔑 API Configuration

### DeepSeek API (Optional)

To enable advanced AI analysis:

1. Get API key from [DeepSeek](https://platform.deepseek.com/)
2. Add to `.env` file:
   ```
   DEEPSEEK_API_KEY=your_key_here
   ```

### Sports Data APIs

The app integrates with multiple free and paid sports data sources:

- **MLB Stats API**: Free, no authentication
- **ESPN API**: Free tier available
- **Soccer Data**: Various free options available
- **Tennis Data**: Web scraping and APIs

## 📁 Project Structure

```
SportsModeling-AI/
├── app.py                      # Main Streamlit app
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
├── tabs/
│   ├── ai_assistant.py       # AI chat interface
│   ├── player_stats.py       # Player statistics
│   ├── team_analysis.py      # Team comparison
│   ├── model_builder.py      # ML model builder
│   └── predictions.py        # Predictions dashboard
├── data/
│   ├── sample_data.py        # Sample/demo data functions
│   └── api_connectors.py     # API integration (future)
└── models/
    └── saved_models/         # Trained models storage
```

## 🛠️ Features

### AI Assistant Tab
- Natural language questions about sports
- DeepSeek integration for analysis
- Demo mode without API key

### Player Statistics
- Search individual players
- View career statistics
- Historical trends
- Position/sport-specific metrics

### Team Analysis
- League standings
- Head-to-head comparisons
- Team metrics and visualization
- Radar charts for capability comparison

### Model Builder
- Select model algorithm
- Choose target variable
- Feature engineering
- Model training with progress tracking
- Performance metrics visualization

### Predictions Dashboard
- Upcoming game forecasts
- Player performance predictions
- Model accuracy tracking
- Confidence level indicators

## 🧠 Machine Learning Models

Currently supports:
- Linear Regression
- Random Forest
- Gradient Boosting
- XGBoost
- Neural Networks (with TensorFlow)

## 📊 Data Sources

### Free APIs
- MLB Stats API (baseball-reference.com)
- ESPN API
- Sports-Reference APIs
- OpenWeather for historical weather

### Paid Services
- SportsData.io (complete stats)
- Sportradar (real-time data)
- Genius Sports (enterprise)

## 🔮 Future Enhancements

- [ ] Real-time odds integration
- [ ] Advanced sentiment analysis
- [ ] Injury prediction models
- [ ] Player comparison tool
- [ ] Export reports (PDF/Excel)
- [ ] User authentication
- [ ] Betting line tracking
- [ ] Social media sentiment analysis
- [ ] Docker support
- [ ] Mobile app version

## 🐛 Troubleshooting

### Common Issues

**"Module not found" errors**
```bash
pip install -r requirements.txt --upgrade
```

**API Rate Limiting**
- Add delays between API calls
- Implement caching for historical data
- Consider paid tier for high-volume usage

**Slow Performance**
- Use model caching
- Implement data pagination
- Optimize query sizes

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## 📧 Support

For issues or questions:
- Create an issue on GitHub
- Check the documentation
- Review Streamlit docs at https://docs.streamlit.io

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Data from various sports APIs
- ML models from scikit-learn and TensorFlow

---

**Version**: 1.0.0
**Last Updated**: April 2026
**Maintainer**: Your Name
