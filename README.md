# Cashew Analyzer Dashboard

**[🚀 Try the Live Demo!](https://cashewanalyzer.streamlit.app)**

> A data-driven personal finance analytics and consulting dashboard built using Python and Streamlit. It automates the ingestion, transformation, and insight generation of your Cashew app CSV exports, acting like your personal financial advisor.

<img src="docs/Analyzer-Dashboard.png" alt="Cashew Analyzer Dashboard Screenshot" width="800">

## What it does

* **Automated Financial Overview:** Seamlessly ingests Cashew CSV exports to provide top-level metrics comparing your earnings and spending.  
  <img src="docs/overview.jpg" alt="Financial Overview Screenshot" width="250">

* **Interactive Visualizations:** Analyze your spending patterns through category breakdown pie charts and daily spending trend lines.  
  <img src="docs/visualizations.jpg" alt="Visualizations Screenshot" width="250">

* **Transaction Analysis & Search:** Automatically flags "Spike Days" (> ₹1000), lists Top 5 highest transactions, and features a live search for specific transaction titles.  
  <img src="docs/transactions.jpg" alt="Transaction Analysis Screenshot" width="250">

* **Personal Financial Consulting:** Get automated, custom advice based on your spending habits, comparing your net savings against the 50/30/20 rule, and monitoring non-essential lifestyle spending.  
  <img src="docs/consulting.jpg" alt="Financial Consulting Screenshot" width="250">

## Getting Started

1. Ensure you have Python installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```
4. Upload your `cashew_export.csv` directly in the web UI!
