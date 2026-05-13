import pandas as pd

# === CONFIG ===
FILE_PATH = "cashew_export.csv"
DATE_COLUMN = "date"
AMOUNT_COLUMN = "amount"
CATEGORY_COLUMN = "category name"
TYPE_COLUMN = "type"
TITLE_COLUMN = "title"

# === LOAD DATA ===
df = pd.read_csv(FILE_PATH)
df.columns = df.columns.str.strip().str.lower()

# === CLEAN DATA ===
df[DATE_COLUMN] = pd.to_datetime(df[DATE_COLUMN], errors='coerce')
df[AMOUNT_COLUMN] = pd.to_numeric(df[AMOUNT_COLUMN], errors='coerce')

# Drop invalid rows
df = df.dropna(subset=[DATE_COLUMN, AMOUNT_COLUMN])
df[TITLE_COLUMN] = df[TITLE_COLUMN].fillna("Untitled")

# === FILTER EXPENSES ===
# In Cashew exports, expenses have a negative amount (the type column is often null)
expenses = df[df[AMOUNT_COLUMN] < 0].copy()

# Remove transfers if misclassified
expenses = expenses[~expenses[CATEGORY_COLUMN].str.lower().str.contains("transfer", na=False)]

# Convert to positive values (just in case)
expenses[AMOUNT_COLUMN] = expenses[AMOUNT_COLUMN].abs()

# === TOTAL SPEND ===
total_spend = expenses[AMOUNT_COLUMN].sum()

# === CATEGORY BREAKDOWN ===
category_summary = (
    expenses.groupby(CATEGORY_COLUMN)[AMOUNT_COLUMN]
    .sum()
    .sort_values(ascending=False)
)

# === DAILY SPENDING ===
daily_spend = (
    expenses.groupby(expenses[DATE_COLUMN].dt.date)[AMOUNT_COLUMN]
    .sum()
    .sort_values(ascending=False)
)

# === SPIKE DAYS (threshold: ₹1000) ===
SPIKE_THRESHOLD = 1000
spike_days = daily_spend[daily_spend > SPIKE_THRESHOLD]

# === TOP EXPENSES ===
top_transactions = expenses.sort_values(by=AMOUNT_COLUMN, ascending=False).head(5)

# === OUTPUT REPORT ===
print("\n===== 💸 MONTHLY SPENDING REPORT =====")
print(f"Total Spend: ₹{total_spend:.2f}")

print("\n📊 Category Breakdown:")
for cat, amt in category_summary.items():
    percent = (amt / total_spend) * 100
    print(f"- {cat}: ₹{amt:.2f} ({percent:.1f}%)")

print("\n📅 Top Spending Days:")
for date, amt in daily_spend.head(5).items():
    print(f"- {date}: ₹{amt:.2f}")

print("\n⚡ Spike Days (> ₹1000):")
if len(spike_days) == 0:
    print("None")
else:
    for date, amt in spike_days.items():
        print(f"- {date}: ₹{amt:.2f}")

print("\n🔥 Top 5 Transactions:")
print(top_transactions[[DATE_COLUMN, TITLE_COLUMN, CATEGORY_COLUMN, AMOUNT_COLUMN]])

# === INSIGHTS ===
print("\n🧠 Insights:")

# Lifestyle spend detection
lifestyle_categories = ["Dining", "Shopping", "Entertainment"]
lifestyle_spend = expenses[
    expenses[CATEGORY_COLUMN].isin(lifestyle_categories)
][AMOUNT_COLUMN].sum()

lifestyle_percent = (lifestyle_spend / total_spend) * 100 if total_spend else 0

print(f"- Lifestyle Spend: ₹{lifestyle_spend:.2f} ({lifestyle_percent:.1f}%)")

if lifestyle_percent > 25:
    print("⚠️ High lifestyle spending. Consider tightening this.")
else:
    print("✅ Lifestyle spending is under control.")

# Travel detection
if "Travel" in category_summary:
    print(f"- Travel is your top category at ₹{category_summary['Travel']:.2f}")