# 🚀 SportsAI Pro - Quick Start Guide

## 30-Second Setup

### Option 1: Local Development (Recommended for Testing)

```bash
# 1. Navigate to project directory
cd SportsModeling-AI

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

**That's it!** The app opens at `http://localhost:8501`

---

## 2-Minute Cloud Deployment (Streamlit Cloud)

### Step 1: Prepare for GitHub
```bash
git init
git add .
git commit -m "Deploy SportsAI Pro"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/SportsModeling-AI.git
git push -u origin main
```

### Step 2: Deploy
1. Go to [share.streamlit.io](https://share.streamlit.io/)
2. Sign in with GitHub
3. Click "New app"
4. Select repo: `SportsModeling-AI`
5. Main file: `app.py`
6. Deploy!

**URL**: `https://YOUR_USERNAME-sportsmodelingai.streamlit.app/`

---

## Features Walkthrough

### 1️⃣ AI Assistant Tab
- Ask sports questions naturally
- Optional: Paste your OpenAI API key for advanced analysis
- Demo mode works without API key

### 2️⃣ Player Stats Tab
- Search any player name
- View career statistics
- See performance trends

### 3️⃣ Team Analysis Tab
- Compare two teams
- View league standings
- Radar chart comparison

### 4️⃣ Predictive Models Tab
- Configure ML model
- Select features
- Train and view results
- Export predictions

### 5️⃣ Dashboard Tab
- View all upcoming predictions
- Check model accuracy
- Filter by confidence level

---

## API Keys (Optional)

For AI Assistant enhanced features, add OpenAI API key:

1. Get API key: [api.openai.com](https://api.openai.com/)
2. Create `.env` file:
   ```
   OPENAI_API_KEY=sk-XXXXXXXXXXXXX
   ```

---

## Troubleshooting

### Port Already in Use?
```bash
streamlit run app.py --logger.level=error --server.port=8502
```

### Dependencies Missing?
```bash
pip install -r requirements.txt --upgrade
```

### GitHub Connection Issues?
```bash
git remote -v  # Check remote
git remote set-url origin https://github.com/YOUR_USERNAME/SportsModeling-AI.git
```

---

## File Structure

```
SportsModeling-AI/
├── app.py                    ← Main app (run this!)
├── requirements.txt          ← Dependencies
├── README.md                ← Full documentation
├── PROPOSAL.md              ← Business proposal
├── QUICKSTART.md            ← This file
├── .env.example             ← Copy to .env for API keys
│
├── tabs/                    ← Feature tabs
│   ├── ai_assistant.py
│   ├── player_stats.py
│   ├── team_analysis.py
│   ├── model_builder.py
│   └── predictions.py
│
└── data/                    ← Data functions
    └── sample_data.py
```

---

## Next Steps

1. ✅ Run locally: `streamlit run app.py`
2. ✅ Test all 5 tabs
3. ✅ Deploy to Streamlit Cloud
4. ✅ Share link with stakeholders
5. ✅ Review PROPOSAL.md for business details

---

## Performance Tips

- First load takes ~30 seconds (normal for Streamlit)
- Subsequent interactions are instant
- Models cache after first training
- Refresh page if stuck loading

---

## Support & Next Steps

**Questions?** Check:
- `README.md` - Full documentation
- `PROPOSAL.md` - Business model & roadmap
- Streamlit docs: https://docs.streamlit.io

**Ready to scale?**
- Add real data APIs
- Implement user authentication
- Deploy to production infrastructure
- Gather user feedback

---

**Version**: 1.0.0 MVP
**Last Updated**: April 2026
**Status**: ✅ Ready to Deploy
