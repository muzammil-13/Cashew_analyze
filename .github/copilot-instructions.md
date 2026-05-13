# Copilot Instructions for Cashew Analyzer

## Project Overview

**Cashew Analyzer** is a Streamlit-based personal finance dashboard that processes Cashew app CSV exports. It provides spending analysis, anomaly detection, and financial consulting advice based on the 50/30/20 budgeting rule.

## Setup & Running

### Dependencies
- Python 3.7+
- pandas
- streamlit
- matplotlib

Install with:
```bash
pip install streamlit pandas matplotlib
```

### Running the Application
```bash
streamlit run app.py
```

The app runs on `http://localhost:8501`. Users upload a `cashew_export.csv` file via the web UI.

### Running Analysis Scripts
```bash
python analyze_spending.py
```

Reads `cashew_export.csv` locally and outputs a CLI spending report.

## Architecture

The project has two entry points with overlapping logic:

1. **app.py (Streamlit Interactive Dashboard)**
   - Accepts file upload via UI
   - Displays interactive visualizations (pie chart for categories, line chart for daily trends)
   - Provides financial consulting feedback based on user inputs
   - Real-time metric calculations

2. **analyze_spending.py (CLI Report Generator)**
   - Batch processing of CSV data
   - Terminal-based spending report output
   - Useful for automation or scheduled runs

Both files share the same data processing pattern but differ in presentation layer.

## Key Conventions

### Data Processing
- **CSV Column Names**: Standardized to lowercase with whitespace stripped
  - Required: `date`, `amount`, `category name`
  - Optional: `type` (in analyze_spending.py), `title`
  
- **Expense Filtering**:
  - `app.py`: Expenses identified by negative amounts (ignores TYPE column)
  - `analyze_spending.py`: Expenses identified by TYPE == "expense"
  - Both: Filter out "Transfer" entries by category name (case-insensitive)
  
- **Amount Handling**: All expense amounts converted to positive values (abs())

### Thresholds & Categories
- **Spike Day Threshold**: ₹1,000 (defined in both files, not DRY)
- **Lifestyle Categories**: ["Dining", "Shopping", "Entertainment"]
- **Lifestyle Spending Threshold**: 30% of total expenses (or 25% in analyze_spending.py)
- **Target Savings Rate**: 20% (50/30/20 rule)

### Currency Symbol
- Always use "₹" (Indian Rupee) in output text, not abbreviations
- Format: `₹{amount:.2f}`

## Common Tasks

### Adding a New Chart/Visualization
- Use matplotlib (Streamlit doesn't use Plotly in this project)
- Create fig/ax with `plt.subplots()` and pass to `st.pyplot(fig)`
- Don't forget to set `ax.set_ylabel()` for clarity

### Adding a New Expense Category Analysis
- Add category name to `lifestyle_categories` list in both files
- Update thresholds if the new category changes the spending dynamics
- Update the consulting advice section with new logic

### Modifying Expense Detection Logic
- **Must be consistent** across both `app.py` and `analyze_spending.py`
- After changes, verify:
  - Sample CSV with various transaction types filters correctly
  - Transfers are properly excluded
  - Amounts are positive in output

### Testing with Sample Data
- Use the `cashew_export.csv` file in the repo root as test data
- Add diverse transactions: income, expenses, transfers, various categories
- Test edge cases: missing titles, invalid dates, mixed case categories
