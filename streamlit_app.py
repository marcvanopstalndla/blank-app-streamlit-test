import streamlit as st
import pandas as pd
import altair as alt

# App version
APP_VERSION = "1.0.2"

st.title("📊 NDLA Azure Monthly Costs")

# Help button
with st.sidebar.expander("ℹ️ Help & Usage"):
    st.markdown("""
    ### How to use this dashboard
    
    **Filters (left sidebar):**
    - **Month Range**: Select a specific month or "All months" to view data for a date range
    - **Product**: Filter by specific Azure product/service or "All elements" to see all products
    
    **Charts:**
    - **Monthly Azure Charges**: Shows total costs per month based on your filter selections. Hover to see exact values, drag to zoom, and click legend items to toggle visibility.
    - **Cost Elements Breakdown**: Displays the cost distribution by product for a single selected month. Bar chart shows the most expensive products first.
    
    **Interactive Features:**
    - Hover over bars to see detailed cost information
    - Drag to zoom into specific areas
    - Click legend items to show/hide data series
    - Use "Show raw data" checkbox to view the underlying data table
    """)

# Display version in sidebar
st.sidebar.markdown(f"**Version:** {APP_VERSION}")

@st.cache_data

def load_data():
    """Load and preprocess the cost data from `chartdata.csv`."""
    df = pd.read_csv("chartdata.csv", sep=";")
    # clean up cost column and convert to numeric
    df["Cost NOK"] = (
        df["Cost NOK"].astype(str)
        .str.replace(" ", "", regex=False)
        .str.replace(",", "", regex=False)
        .astype(float)
    )
    # convert the month integer (YYYYMM) to a datetime
    df["month"] = pd.to_datetime(df["month"].astype(str), format="%Y%m")
    return df

# load data once
data = load_data()

st.sidebar.header("Filters")

# Month filter with "All" option
months = (
    data["month"].dt.to_period("M").sort_values().astype(str).unique().tolist()
)
month_options = ["All months"] + months
selected_month_option = st.sidebar.selectbox(
    "Choose month range", options=month_options, index=0
)
if selected_month_option == "All months":
    selected_months = months
else:
    selected_months = [selected_month_option]

# Cost element filter with "All" option
cost_elements = sorted(data["Product"].dropna().unique().tolist())
element_options = ["All elements"] + cost_elements
selected_element_option = st.sidebar.selectbox(
    "Choose product", options=element_options, index=0
)
if selected_element_option == "All elements":
    selected_elements = cost_elements
else:
    selected_elements = [selected_element_option]

# Apply filters
filtered = data[
    (data["month"].dt.to_period("M").astype(str).isin(selected_months))
    & (data["Product"].isin(selected_elements))
]

# Monthly costs chart
monthly = (
    filtered.groupby(filtered["month"].dt.to_period("M"))["Cost NOK"]
    .sum()
    .reset_index()
)
monthly["month"] = monthly["month"].dt.to_timestamp()

st.subheader("Monthly Azure Charges")
monthly_chart = (
    alt.Chart(monthly)
    .mark_bar()
    .encode(
        x=alt.X("month:T", title="Month"),
        y=alt.Y("Cost NOK:Q", title="Total cost (NOK)"),
        tooltip=["month:T", "Cost NOK:Q"],
    )
    .properties(width="container", height=400, title="Monthly costs for selected filters")
    .interactive()
)

st.altair_chart(monthly_chart, use_container_width=True)

# Cost elements breakdown for selected month
st.subheader("Cost Elements Breakdown")
month_for_breakdown = st.selectbox(
    "Select month for cost element breakdown",
    options=sorted(filtered["month"].dt.to_period("M").unique().astype(str).tolist()),
    index=0 if len(filtered["month"].dt.to_period("M").unique()) > 0 else None,
)

if month_for_breakdown:
    breakdown_data = filtered[
        filtered["month"].dt.to_period("M").astype(str) == month_for_breakdown
    ].copy()
    
    # Aggregate by Product for the selected month
    element_costs = (
        breakdown_data.groupby("Product")["Cost NOK"]
        .sum()
        .reset_index()
        .sort_values("Cost NOK", ascending=False)
    )
    
    element_chart = (
        alt.Chart(element_costs)
        .mark_bar()
        .encode(
            x=alt.X("Cost NOK:Q", title="Cost (NOK)"),
            y=alt.Y("Product:N", title="Product", sort="-x"),
            tooltip=["Product:N", "Cost NOK:Q"],
        )
        .properties(width="container", height=400, title=f"Cost breakdown by element - {month_for_breakdown}")
        .interactive()
    )
    
    st.altair_chart(element_chart, use_container_width=True)

# show raw data if requested
if st.checkbox("Show raw data"):
    st.dataframe(filtered.sort_values("month", ascending=False))

