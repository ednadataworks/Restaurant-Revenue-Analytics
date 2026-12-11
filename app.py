"""Restaurant revenue analytics dashboard - Group 08."""

from pathlib import Path

import pandas as pd
import streamlit as st

PAYMENT_COLUMNS = [
    "card", "cash", "meal_vouchers", "deliveroo", "uber_eats", "just_eat"
]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

st.set_page_config(
    page_title="Restaurant Analytics | Group 08",
    page_icon="🍽️",
    layout="wide",
)


@st.cache_data
def load_data():
    """Load and prepare the revenue dataset."""
    data_file = Path(__file__).resolve().parent / "data" / "group_08.csv"

    df = pd.read_csv(data_file, parse_dates=["date"])
    for column in [*PAYMENT_COLUMNS, "total"]:
        df[column] = pd.to_numeric(df[column], errors="coerce").fillna(0)

    df["year"] = df["date"].dt.year
    df["day_of_week"] = df["date"].dt.day_name()
    df["is_active"] = df["total"] > 0
    return df


def weekly_summary(data):
    return (
        data[data["is_active"]]
        .groupby("day_of_week")["total"]
        .agg(["mean", "sum", "count"])
        .reindex(DAYS)
    )


def show_kpis(data):
    active = data[data["is_active"]]
    averages = weekly_summary(data)["mean"].dropna()
    best_day = averages.idxmax() if not averages.empty else "N/A"

    columns = st.columns(4)
    columns[0].metric("Total Revenue", f"€{data['total'].sum():,.2f}")
    columns[1].metric(
        "Average Active-Day Revenue",
        f"€{active['total'].mean() if not active.empty else 0:,.2f}",
    )
    columns[2].metric("Days with Revenue", len(active))
    columns[3].metric("Best Performing Day", best_day)


def overview(data):
    st.header("Restaurant Performance Overview")
    show_kpis(data)
    st.divider()

    monthly = (
        data.set_index("date")
        .resample("MS")["total"]
        .sum()
        .rename_axis("Month")
        .reset_index(name="Revenue (€)")
    )
    st.subheader("Monthly Revenue Evolution")
    st.line_chart(
        monthly,
        x="Month",
        y="Revenue (€)",
        alt="Restaurant revenue trend by month",
    )

    yearly = (
        data.groupby("year", as_index=False)["total"]
        .sum()
        .rename(columns={"year": "Year", "total": "Revenue (€)"})
    )
    weekly = (
        weekly_summary(data)["mean"]
        .dropna()
        .rename_axis("Day")
        .reset_index(name="Average Revenue (€)")
    )
    left, right = st.columns(2)
    with left:
        st.subheader("Revenue by Year")
        st.bar_chart(
            yearly,
            x="Year",
            y="Revenue (€)",
            alt="Total restaurant revenue by year",
        )
    with right:
        st.subheader("Revenue by Weekday")
        st.bar_chart(
            weekly,
            x="Day",
            y="Average Revenue (€)",
            alt="Average revenue by weekday on days with sales",
        )


def yearly_analysis(data):
    st.subheader("Yearly Revenue Comparison")
    yearly = (
        data.groupby("year", as_index=False)["total"]
        .sum()
        .rename(columns={"year": "Year", "total": "Total Revenue (€)"})
    )
    st.bar_chart(
        yearly,
        x="Year",
        y="Total Revenue (€)",
        alt="Total restaurant revenue by year",
    )
    st.dataframe(yearly, hide_index=True, alt="Annual restaurant revenue")
    st.info("2023 starts on February 15, so annual totals are not directly comparable.")

    comparable = data[
        (data["date"].dt.month > 2)
        | ((data["date"].dt.month == 2) & (data["date"].dt.day >= 15))
    ]
    comparison = (
        comparable[comparable["is_active"]]
        .groupby("year")
        .agg(
            revenue=("total", "sum"),
            average_active_day=("total", "mean"),
            active_days=("total", "count"),
        )
        .reset_index()
        .rename(
            columns={
                "year": "Year",
                "revenue": "Revenue (€)",
                "average_active_day": "Average Active-Day Revenue (€)",
                "active_days": "Active Days",
            }
        )
    )
    st.subheader("Comparable Period: February 15 - December 31")
    st.dataframe(
        comparison,
        hide_index=True,
        alt="Revenue comparison for the same calendar period",
    )


def weekly_analysis(data):
    st.subheader("Weekly Revenue Performance")
    weekly = weekly_summary(data).rename(
        columns={
            "mean": "Average Revenue (€)",
            "sum": "Total Revenue (€)",
            "count": "Active Days",
        }
    )
    chart_data = (
        weekly["Average Revenue (€)"]
        .dropna()
        .rename_axis("Day")
        .reset_index()
    )
    st.bar_chart(
        chart_data,
        x="Day",
        y="Average Revenue (€)",
        alt="Average revenue by weekday on days with sales",
    )
    st.dataframe(
        weekly.rename_axis("Day").reset_index(),
        hide_index=True,
        alt="Revenue totals and active days by weekday",
    )


def payment_analysis(data):
    st.subheader("Revenue by Payment Method")
    payments = (
        data[PAYMENT_COLUMNS]
        .sum()
        .loc[lambda values: values > 0]
        .rename_axis("Payment Method")
        .reset_index(name="Revenue (€)")
    )
    if payments.empty:
        st.info("No payment data available for this selection.")
        return

    st.bar_chart(
        payments,
        x="Payment Method",
        y="Revenue (€)",
        horizontal=True,
        alt="Recorded revenue by payment method",
    )


def main():
    st.title("🍽️ Restaurant Revenue Analytics")
    st.caption("TBS Education | MSc AI & Business Analytics | Group 08")

    try:
        df = load_data()
    except FileNotFoundError:
        st.error(
            "Dataset not found. Put group_08.csv in a data folder "
            "next to this app."
        )
        st.stop()

    page = st.sidebar.selectbox(
        "Page",
        ["Overview", "Revenue Analysis", "Weekly Performance"],
    )
    st.sidebar.subheader("Filters")

    years = sorted(df["year"].unique())
    selected_years = st.sidebar.multiselect("Select Year(s)", years, default=years)
    if not selected_years:
        st.warning("Please select at least one year.")
        st.stop()

    year_data = df[df["year"].isin(selected_years)]
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(year_data["date"].min().date(), year_data["date"].max().date()),
        min_value=year_data["date"].min().date(),
        max_value=year_data["date"].max().date(),
    )
    if not isinstance(date_range, (tuple, list)) or len(date_range) != 2:
        st.info("Please select a start and end date.")
        st.stop()

    start_date, end_date = date_range
    data = year_data[
        year_data["date"].dt.date.between(start_date, end_date)
    ].copy()
    if data.empty:
        st.warning("No data available for this selection.")
        st.stop()

    if page == "Overview":
        overview(data)
    elif page == "Revenue Analysis":
        st.header("Revenue Analysis")
        yearly_analysis(data)
        st.divider()
        payment_analysis(data)
    else:
        weekly_analysis(data)

    st.divider()
    with st.expander("Explore Raw Data"):
        st.dataframe(data, hide_index=True, alt="Filtered restaurant revenue data")
        st.download_button(
            "Download Filtered Data",
            data=data.to_csv(index=False),
            file_name="group_08_filtered.csv",
            mime="text/csv",
        )

    st.sidebar.divider()
    st.sidebar.caption("Python for Data Science - Final Project")


main()
