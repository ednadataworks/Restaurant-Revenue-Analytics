# Restaurant-Revenue-Analytics

Python · Streamlit · Pandas · Data Visualization · Business Analytics

An interactive revenue analytics web application designed to help a restaurant owner increase income while gaining more free time, based on two years of daily sales data (2023–2024).

## Project Overview

This applied analytics project answers a practical business question: how can a restaurant owner improve revenue while freeing up personal time based on recent sales performance? Built in 4 hours as part of *Python for Data Science* (TBS Education — MSc in Artificial Intelligence & Business Analytics), it combines data processing and visualization in Python with a multi-page Streamlit app and actionable operational recommendations.

The analysis includes:
- Exploring daily and monthly revenue trends across 686 calendar days (537 active revenue-generating days)
- Handling partial-year bias by creating a comparable period view (February 15 – December 31) between 2023 and 2024
- Evaluating average and total revenue across weekdays to pinpoint peak demand and low-performing days
- Breaking down sales across payment and delivery channels (`card`, `cash`, `meal_vouchers`, `deliveroo`, `uber_eats`, `just_eat`)
- Formulating concrete operational recommendations to improve profitability and owner work-life balance

## Data

The quantitative analysis uses the `group_08.csv` restaurant revenue dataset covering **February 15, 2023 to December 31, 2024** (**686 total days**, **537 active days** with recorded revenue, and **€130,577.20** in cumulative revenue).

Key variables examined include:
- `date`: Daily transaction date (used to derive `year`, `day_of_week`, and active operating status)
- Payment & delivery channels: `card`, `cash`, `meal_vouchers`, `deliveroo`, `uber_eats`, `just_eat`
- Outcome: `total` daily revenue (€)

## Key Insights & Methodology

- **Overall performance:** Total recorded revenue reached **€130,577.20** across **537 active days**, averaging **€243.16 per active day**, with 2024 outperforming 2023.
- **Weekly dynamics:** **Saturday** is the highest-performing day on average, whereas **Tuesday** records the lowest average revenue (€177.75/day across 70 active days).
- **Channel breakdown:** Card payments drive the vast majority of revenue, while third-party delivery platforms (*Deliveroo* and *Uber Eats*) show no recorded revenue in the dataset.
- **Operational recommendations:**
  - *Optimize opening days:* Consider closing on **Tuesdays** to increase the owner's free time with minimal impact on total revenue.
  - *Maximize peak days:* Prioritize staffing, inventory, and service capacity on **Saturdays**.
  - *Diversify revenue streams:* Evaluate partnerships with delivery platforms to capture additional demand.

## Project Output

The repository includes:
- `app.py`: Multi-page interactive Streamlit web application (*Overview*, *Revenue Analysis*, *Weekly Performance*) featuring dynamic sidebar filters, `@st.cache_data` optimization, and filtered CSV export
- `Projet_Groupe8.pdf`: Executive presentation summarizing the business problem, key findings, Streamlit demo, and strategic recommendations
- `requirements.txt`: Python dependencies (`streamlit`, `pandas`)
- `data/group_08.csv`: Source daily revenue dataset

## Run Locally

```bash
python -m venv .venv

# Windows
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py

# macOS / Linux
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
