
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Sales Forecast Dashboard",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
DATA_DIR = BASE_DIR / "data" / "processed"

st.title("Sales & Demand Forecast Dashboard")
st.caption("XGBoost-based sales forecasts | August 16–31, 2017")

@st.cache_data
def load_data():
    features = pd.read_pickle(DATA_DIR / "test_features.pkl")
    predictions = pd.read_csv(
        OUTPUT_DIR / "xgboost_test_forecast.csv"
    )

    data = features[
        ["id", "date", "store_nbr", "family"]
    ].merge(
        predictions,
        on="id",
        how="inner",
        validate="one_to_one"
    )

    data["date"] = pd.to_datetime(data["date"])
    data["sales"] = pd.to_numeric(data["sales"], errors="coerce")
    data = data.dropna(subset=["date", "sales"])

    if data.empty:
        raise ValueError("No forecast records available.")

    return data


try:
    forecast_data = load_data()
except Exception as error:
    st.error(f"Unable to load forecast data: {error}")
    st.stop()

min_date = forecast_data["date"].min().date()
max_date = forecast_data["date"].max().date()

st.sidebar.header("Dashboard Filters")

selected_date = st.sidebar.date_input(
    "Select forecast date",
    value=max_date,
    min_value=min_date,
    max_value=max_date
)

store_options = sorted(forecast_data["store_nbr"].unique())

selected_stores = st.sidebar.multiselect(
    "Select stores",
    options=store_options,
    default=store_options
)

family_options = sorted(forecast_data["family"].unique())

selected_families = st.sidebar.multiselect(
    "Select product families",
    options=family_options,
    default=family_options
)

filtered_data = forecast_data[
    (forecast_data["date"].dt.date == selected_date)
    & (forecast_data["store_nbr"].isin(selected_stores))
    & (forecast_data["family"].isin(selected_families))
].copy()

st.subheader(f"Forecast Summary – {selected_date.strftime('%d %B %Y')}")

if filtered_data.empty:
    st.warning("No forecast records match the selected filters.")
    st.stop()

total_sales = filtered_data["sales"].sum()
average_sales = filtered_data["sales"].mean()
store_count = filtered_data["store_nbr"].nunique()
family_count = filtered_data["family"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Predicted Sales", f"{total_sales:,.2f}")
col2.metric("Average Sales", f"{average_sales:,.2f}")
col3.metric("Stores Selected", store_count)
col4.metric("Product Families", family_count)

st.divider()

daily_data = forecast_data[
    forecast_data["date"].dt.date <= selected_date
].groupby("date", as_index=False)["sales"].sum()

st.subheader("Daily Sales Forecast")

st.line_chart(
    daily_data.set_index("date")["sales"],
    y_label="Predicted Sales"
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Store-wise Sales")

    store_data = (
        filtered_data.groupby("store_nbr")["sales"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(
        store_data,
        horizontal=True
    )

with col2:
    st.subheader("Product Family-wise Sales")

    family_data = (
        filtered_data.groupby("family")["sales"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(
        family_data,
        horizontal=True
    )

st.divider()

st.subheader("Store and Product Family Details")

detail_data = (
    filtered_data.groupby(
        ["store_nbr", "family"],
        as_index=False
    )["sales"]
    .sum()
    .sort_values("sales", ascending=False)
)

st.dataframe(
    detail_data,
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="Download Selected Forecast",
    data=detail_data.to_csv(index=False).encode("utf-8"),
    file_name=f"forecast_{selected_date}.csv",
    mime="text/csv"
)

st.caption(
    "Note: All values are model predictions, not actual sales. "
    "Forecasts are available only for August 16–31, 2017."
)
