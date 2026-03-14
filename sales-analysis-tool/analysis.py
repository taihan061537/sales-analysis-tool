import pandas as pd
df = pd.read_csv("sales.csv")
print(df.head())
df["profit"] = df["price"] - df["cost"]
profit_rank = df.groupby("product")["profit"].sum().sort_values(ascending=False)
print(profit_rank)
profit_rank.to_csv("result.csv")
import matplotlib.pyplot as plt

profit_rank.plot(kind="bar")

plt.title("Profit Ranking")
plt.savefig("graph.png")
plt.show()