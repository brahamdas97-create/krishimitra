# 🌾 AgroVision — Smart Agriculture Dashboard

A polished Streamlit mini project for a student GitHub portfolio. AgroVision demonstrates crop exploration, rule-based crop suggestions, demo soil/irrigation monitoring, and analytics charts.

## Features
- Overview dashboard with KPI cards and charts
- Crop Advisor using user-entered soil NPK, pH, and moisture
- Soil & Irrigation demo status
- Crop Explorer with filtering and CSV download
- Professional green dashboard styling

## Run locally
1. Install Python 3.10+.
2. Open this project folder in VS Code.
3. Create and activate a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Launch:

   ```bash
   streamlit run app.py
   ```

## GitHub upload
From this folder, run:

```bash
git init
git add .
git commit -m "Add AgroVision smart agriculture Streamlit project"
```

Then connect this folder to your GitHub repository or copy it into your existing `BTech-IT-Projects` repository and push using GitHub Desktop.

## Important
This is an educational demo. Crop suggestions are simplistic rules; displayed data is sample data. It does not use live weather, real sensors, or validated agronomy recommendations. Always consult local agricultural experts for real-world decisions.
