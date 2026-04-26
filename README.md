# Cashew Analyzer Dashboard

> A data-driven personal finance analytics and consulting dashboard built using Python and Streamlit. It automates the ingestion, transformation, and insight generation of your Cashew app CSV exports, acting like your personal financial advisor.

## Features

* **Automated Data Processing:** Seamlessly ingests Cashew CSV exports, standardizing columns and automatically detecting expenses.
* **Financial Overview:** View top-level metrics comparing your Total Earnings against Total Spend.
* **Interactive Visualizations:** Analyze your spending with category breakdown pie charts and daily spending trend line charts.
* **Anomaly Detection:** Automatically flags "Spike Days" where spending exceeds ₹1,000.
* **Transaction Search & Details:** Easily search through transaction titles and view your top 5 highest transactions.
* **Personal Financial Consulting:** Get automated, custom advice based on your spending habits:
  * *Savings Rate Analysis:* Compares your net savings against the 50/30/20 rule.
  * *Lifestyle Spending Check:* Monitors non-essential spending (Dining, Shopping, Entertainment).
  * *Expense Optimization:* Identifies top spending categories for potential cutbacks.

## Getting Started

1. Ensure you have Python installed.
2. Install the required dependencies:
   ```bash
   pip install streamlit pandas matplotlib
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```
4. Upload your `cashew_export.csv` directly in the web UI!
