import pandas as pd

data = {
    "Date": ["2026-01-15", "2026-02-20"]
}

df = pd.DataFrame(data)

df["Date"] = pd.to_datetime(df["Date"])

df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

print(df)