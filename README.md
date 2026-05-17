# 🇮🇳 India Cost of Living Dashboard

An end-to-end data science project analysing cost of living across 167 Indian cities.

## 🔴 Live Web App
👉 👉 [Launch App](https://col-india.netlify.app)

## 📊 Project Overview
This project helps job seekers, students, and professionals understand 
what their salary actually gets them across Indian cities — by breaking 
down rent, food, transport, utilities and internet costs.

## 🛠️ Built With
- **Python** (pandas, plotly) — data cleaning & EDA
- **Power BI** — interactive dashboard
- **HTML/CSS/JS** — live web application
- **Data Source** — Numbeo via Kaggle (167 cities)

## 📁 Project Structure
- `notebooks/` — data cleaning and chart generation scripts
- `data/` — cleaned dataset (india_clean.csv)
- `visuals/` — exported EDA charts
- `web/` — live web app source code
- `app.py` — Streamlit dashboard

## 📈 Key Findings
- Mumbai rent is 3× higher than Jaipur for the same lifestyle
- Hyderabad offers the best salary-to-cost ratio among metros
- Tier-2 cities cost 38% less on average than Tier-1
- Rent drives 60%+ of monthly cost differences between cities

## 🚀 Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```