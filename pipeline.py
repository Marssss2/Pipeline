import pandas as pd

df = pd.read_csv("data/raw_data.csv")

df = df.dropna()
df["sales"] = df["sales"].astype(int)

df.to_csv("data/clean_data.csv", index=False)

print("TOTAL SALES:", df["sales"].sum())
#add all sales only