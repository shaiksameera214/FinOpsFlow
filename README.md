
# FinOpsFlow – Cloud Cost Analytics Dashboard

## Project Overview
FinOpsFlow is a cloud cost analytics project designed to help organizations understand, monitor, and analyze their cloud spending.

It brings cloud billing information into a structured format and provides insights into cloud provider costs, customer-wise expenses, and daily spending trends.

## Problem Statement
Organizations use multiple cloud platforms such as AWS, Microsoft Azure, and Google Cloud Platform (GCP). Their billing information can be stored in different formats, making it difficult to analyze overall cloud expenses and understand how much each customer or service costs.

FinOpsFlow aims to simplify cloud cost analysis through centralized billing data and interactive visualizations.

## Project Objectives
- Analyze cloud billing data from multiple providers.
- Calculate total cloud expenditure.
- Identify customer-wise and provider-wise costs.
- Monitor daily cloud spending.
- Present cost insights through an interactive dashboard.

## Technologies Used
- Python – Data processing and analysis
- Pandas – Data manipulation
- DuckDB – Data storage and SQL queries
- SQL – Billing data analysis
- Streamlit – Interactive dashboard
- Plotly – Data visualization (if used in the project)

## Key Features
- Total cloud cost overview
- Customer-wise cost analysis
- Cloud provider cost comparison
- Daily cloud spending trends
- Billing records displayed in a dashboard

## Project Structure
```text
FinOpsFlow/
│
├── src/
│   ├── app.py
│   ├── database.py
│   ├── ingestion.py
│   ├── load_data.py
│   ├── analysis.py
│   ├── customer_analysis.py
│   ├── daily_analysis.py
│   └── verify_data.py
│
├── data/
├── database/
├── sql/
├── screenshots/
├── requirements.txt
└── README.md
```

## How to Run the Project

1. Clone the repository:
   `git clone https://github.com/shaiksameera214/FinOpsFlow.git`

2. Open the project folder.

3. Install dependencies:
   `pip install -r requirements.txt`

4. Run the dashboard:
   `streamlit run src/app.py`

## Live Dashboard
https://finopsflow-55jaqvdvetqe4uppmwsdzc.streamlit.app/

## GitHub Repository
https://github.com/shaiksameera214/FinOpsFlow

## Future Enhancements
- CSV billing data upload
- Date range filters
- Advanced cost optimization insights
- Budget monitoring and alerts
- Integration with real cloud billing APIs
