# 📊 NDLA Azure Monthly Costs Dashboard

An interactive Streamlit dashboard for visualizing and analyzing Microsoft Azure cloud costs for NDLA.

## App Goals

This dashboard provides insights into NDLA's Azure spending by:
- **Visualizing monthly cost trends** - Track total Azure costs across months with interactive charts
- **Breaking down costs by product** - Understand which Azure products and services drive the most spending
- **Filtering and exploring data** - Filter by specific months and products to focus on relevant cost segments
- **Interactive analysis** - Zoom, hover, and interact with charts to explore cost patterns in detail

## Features

- **Monthly Azure Charges Chart** - Bar chart showing total costs per month with interactive filtering
- **Cost Breakdown Chart** - Horizontal bar chart displaying cost distribution by Azure product for a selected month
- **Smart Filters** - Filter by month range and product type with "All" options to view complete data ranges
- **Interactive Visualizations** - Hover for details, drag to zoom, and click legend items to toggle visibility
- **Raw Data Viewer** - Access to underlying cost data for detailed analysis
- **Help & Usage Guide** - Built-in help section explaining all features and interactive capabilities

## Data Source

The app reads cost data from `chartdata.csv`, which contains detailed Azure billing information including service names, product details, and usage charges in Norwegian Krone (NOK).

## How to run it on your own machine

1. Install the requirements

   ```
   $ pip install -r requirements.txt
   ```

2. Run the app

   ```
   $ streamlit run streamlit_app.py
   ```

3. Open your browser and navigate to the displayed URL (typically `http://localhost:8501`)
