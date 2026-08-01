import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="Spending Analyzer", layout="wide")

st.title("💸 Personal Spending Dashboard")

# === CONFIG ===
DATE_COLUMN = "date"
AMOUNT_COLUMN = "amount"
CATEGORY_COLUMN = "category name"
INCOME_COLUMN = "income"
TITLE_COLUMN = "title"

@st.cache_data
def load_and_clean_data(file):
    df = pd.read_csv(file)
    df.columns = df.columns.str.strip().str.lower()

    # === CLEAN ===
    # Fill missing titles (often empty for Balance Corrections)
    df[TITLE_COLUMN] = df[TITLE_COLUMN].fillna("Untitled")

    df[DATE_COLUMN] = pd.to_datetime(df[DATE_COLUMN], errors='coerce')
    df[AMOUNT_COLUMN] = pd.to_numeric(df[AMOUNT_COLUMN], errors='coerce')
    return df

# === Upload CSV ===
uploaded_file = st.file_uploader("Upload Cashew CSV", type=["csv"])

if uploaded_file:
    all_transactions = load_and_clean_data(uploaded_file)
    initial_row_count = len(all_transactions)
    all_transactions = all_transactions.dropna(subset=[DATE_COLUMN, AMOUNT_COLUMN])
    dropped_rows = initial_row_count - len(all_transactions)

    if dropped_rows > 0:
        st.warning(f"Skipped {dropped_rows} rows with invalid date or amount.")

    # Define synthetic categories to exclude from expenses and income
    synthetic_categories = ["transfer", "balance correction"]
    exclude_pattern = '|'.join(synthetic_categories)

    # --- Filter for Expenses ---
    # Expenses are negative amounts, excluding synthetic categories.
    expenses = all_transactions[
        (all_transactions[AMOUNT_COLUMN] < 0) &
        (~all_transactions[CATEGORY_COLUMN].str.lower().str.contains(exclude_pattern, na=False, regex=True))
    ].copy()
    expenses[AMOUNT_COLUMN] = expenses[AMOUNT_COLUMN].abs()

    # --- Calculate Income ---
    # Income is positive amounts where income=True, excluding synthetic categories.
    income_df = all_transactions[
        (all_transactions[AMOUNT_COLUMN] > 0) &
        (all_transactions[INCOME_COLUMN] == True) &
        (~all_transactions[CATEGORY_COLUMN].str.lower().str.contains(exclude_pattern, na=False, regex=True))
    ]
    calculated_income = income_df[AMOUNT_COLUMN].sum()

    # === EARNINGS INPUT ===
    st.subheader("💰 Income")
    total_earnings = st.number_input(
        "Enter your total earnings (₹)",
        min_value=0.0,
        value=calculated_income,
        step=1000.0,
        help="Auto-calculated from your CSV. You can override this value."
    )

    # === METRICS ===
    total_spend = expenses[AMOUNT_COLUMN].sum()
    total_transactions = len(expenses)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Earnings", f"₹{total_earnings:.2f}")
    col2.metric("Total Spend", f"₹{total_spend:.2f}")
    col3.metric("Transactions", total_transactions)

    # === CATEGORY BREAKDOWN ===
    st.subheader("📊 Category Breakdown")

    category_summary = (
        expenses.groupby(CATEGORY_COLUMN)[AMOUNT_COLUMN]
        .sum()
        .sort_values(ascending=False)
    )
    
    category_summary_df = category_summary.reset_index()
    
    pie_chart = alt.Chart(category_summary_df).mark_arc(innerRadius=50).encode(
        theta=alt.Theta(field=AMOUNT_COLUMN, type="quantitative", title="Amount"),
        color=alt.Color(field=CATEGORY_COLUMN, type="nominal", title="Category"),
        tooltip=[CATEGORY_COLUMN, alt.Tooltip(AMOUNT_COLUMN, format='~s')]
    )
    st.altair_chart(pie_chart, use_container_width=True)

    # === DAILY TREND ===
    st.subheader("📅 Daily Spending Trend")

    daily_spend = (
        expenses.groupby(expenses[DATE_COLUMN].dt.date)[AMOUNT_COLUMN]
        .sum()
    )

    daily_spend_df = daily_spend.reset_index()
    daily_spend_df.rename(columns={'index': 'Date'}, inplace=True)

    line_chart = alt.Chart(daily_spend_df).mark_line(point=True).encode(
        x=alt.X('Date:T', title='Date'),
        y=alt.Y(f'{AMOUNT_COLUMN}:Q', title='Amount (₹)'),
        tooltip=['Date:T', alt.Tooltip(AMOUNT_COLUMN, format='~s')]
    ).interactive()
    st.altair_chart(line_chart, use_container_width=True)

    # === SPIKE DAYS ===
    st.subheader("⚡ Spike Days (> ₹1000)")

    SPIKE_THRESHOLD = 1000
    spike_days = daily_spend[daily_spend > SPIKE_THRESHOLD]

    if len(spike_days) == 0:
        st.success("No spike days 🎯")
    else:
        st.warning("High spending days detected:")
        st.dataframe(spike_days)

    # === TOP TRANSACTIONS ===
    st.subheader("🔥 Top 5 Transactions")

    top_txn = expenses.sort_values(by=AMOUNT_COLUMN, ascending=False).head(5)
    st.dataframe(top_txn[[DATE_COLUMN, TITLE_COLUMN, CATEGORY_COLUMN, AMOUNT_COLUMN]])

    # === SEARCH TRANSACTIONS ===
    st.subheader("🔍 Search Transactions")
    search_query = st.text_input("Search by title (e.g., 'biriyani', 'tatkal', 'instamart')")
    if search_query:
        search_results = expenses[expenses[TITLE_COLUMN].str.contains(search_query, case=False, na=False)]
        st.dataframe(search_results[[DATE_COLUMN, TITLE_COLUMN, CATEGORY_COLUMN, AMOUNT_COLUMN]])

    lifestyle_categories = ["Dining", "Shopping", "Entertainment"]
    lifestyle_spend = expenses[
        expenses[CATEGORY_COLUMN].isin(lifestyle_categories)
    ][AMOUNT_COLUMN].sum()

    lifestyle_percent = (lifestyle_spend / total_spend) * 100 if total_spend else 0

    # === CONSULTING ADVICE ===
    st.subheader("💡 Financial Consulting")
    needs_advice = st.radio("Would you like universal spending consulting advice based on your spending?", ("No", "Yes"))

    if needs_advice == "Yes":
        st.write("### 🧑‍💼 Your Universal Spending Advice")
        
        if total_earnings > 0:
            savings = total_earnings - total_spend
            savings_rate = (savings / total_earnings) * 100
            
            st.write(f"**Net Savings:** ₹{savings:.2f} ({savings_rate:.1f}%)")
            
            st.markdown("#### 1. Savings & The 50/30/20 Rule")
            if savings_rate >= 20:
                st.success(f"**Excellent!** You are saving {savings_rate:.1f}% of your income. The recommended minimum is 20%.")
            elif savings_rate > 0:
                st.warning(f"**Needs Improvement.** You are saving {savings_rate:.1f}%. Try cutting down non-essential expenses to reach a 20% savings goal.")
            else:
                st.error(f"**Critical:** You are spending more than you earn! Immediate budget review is highly recommended.")

            st.markdown("#### 2. Lifestyle Spending Check")
            if lifestyle_percent > 30:
                st.error(f"Your lifestyle spending (Dining, Shopping, Entertainment) is **{lifestyle_percent:.1f}%** of your total expenses. A good rule of thumb is to keep wants under 30%. Consider reducing dining and entertainment expenses.")
            else:
                st.success(f"Your lifestyle spending is **{lifestyle_percent:.1f}%**, which is well-managed.")
                
            st.markdown("#### 3. Expense Optimization")
            if not category_summary.empty:
                top_category = category_summary.index[0]
                top_cat_amt = category_summary.iloc[0]
                st.info(f"Your highest expense category is **{top_category}** (₹{top_cat_amt:.2f}). To increase your savings, analyze these transactions first to find any recurring, unnecessary costs.")
                
        else:
            st.info("⚠️ Please enter your total earnings at the top to receive a complete financial consultation.")