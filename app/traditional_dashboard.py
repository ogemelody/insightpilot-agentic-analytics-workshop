"""Traditional, read-only Streamlit dashboard for governed dbt outputs."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from insightpilot.dashboard import (
    DEFAULT_DATABASE_PATH,
    DashboardDataError,
    load_dashboard_data,
    load_property_history,
)


st.set_page_config(page_title="InsightPilot Traditional Analytics", layout="wide")
st.title("InsightPilot — Traditional Analytics")
st.caption("Synthetic portfolio • governed dbt metrics • read-only DuckDB")

database_path = Path(st.sidebar.text_input("DuckDB path", str(DEFAULT_DATABASE_PATH)))

try:
    dashboard_data = load_dashboard_data(database_path)
except DashboardDataError as exc:
    st.error(str(exc))
    st.info("This dashboard needs the generated synthetic data and a successful dbt build. No API key is required.")
    st.stop()

kpis = dashboard_data["kpis"]
if not kpis:
    st.warning("No monthly KPI rows were found. Run `make dbt-build` and refresh the page.")
    st.stop()

latest = kpis[-1]
st.subheader(f"Latest portfolio month: {latest['month']}")
metric_columns = st.columns(6)
metric_columns[0].metric("Active properties", int(latest["active_properties"]))
metric_columns[1].metric("Occupancy", f"{float(latest['occupancy_rate']):.2%}")
metric_columns[2].metric("Rent collection", f"{float(latest['rent_collection_rate']):.2%}")
metric_columns[3].metric("Rent collected", f"€{float(latest['rent_collected']):,.2f}")
metric_columns[4].metric("Net operating income", f"€{float(latest['net_operating_income']):,.2f}")
metric_columns[5].metric("Rent target", f"€{float(latest['rent_target']):,.2f}")

st.subheader("Monthly KPI trends")
st.dataframe(kpis, use_container_width=True, hide_index=True)
st.line_chart(kpis, x="month", y=["occupancy_rate", "rent_collection_rate"])

st.subheader("Property-level history")
property_ids = dashboard_data["property_ids"]
selected_property = st.selectbox("Select a property", property_ids)
history = load_property_history(selected_property, database_path)
st.dataframe(history, use_container_width=True, hide_index=True)

st.subheader("DBeaver SQL examples")
st.caption("Open the DuckDB file in DBeaver and run these same governed queries.")
st.code("""SELECT *
FROM portfolio_kpis
ORDER BY month;""", language="sql")
st.code("""SELECT *
FROM property_monthly_metrics
WHERE property_id = 'PROP-011'
ORDER BY month;""", language="sql")
