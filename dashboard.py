import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

url = "https://raw.githubusercontent.com/datasets/oil-prices/master/data/brent-daily.csv"
df = pd.read_csv(url)

#explore the dataset
print(df.head()) #show first 5 rows
print(df.info()) # structure of the dataset
print(df.describe()) #summary stats

# convert date column to datetime format
df['Date'] = pd.to_datetime(df['Date'])

#sort by date (just in case it s not ordered)
df = df.sort_values('Date')

df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month

plt.style.use("seaborn-v0_8") #nicer style
fig, axes = plt.subplots(2, 2, figsize=(16, 10))

#1. full history line chart 
sns.lineplot(ax=axes[0,0], x="Date", y="Price", data=df, color="Blue")
axes[0,0].set_title("Brent Oil prices (Full History)")
axes[0,0].set_xlabel("Date")
axes[0,0].set_ylabel("Price (USD)")

#2. Recent years line chart (2015-2025)
recent = df[df['Year'] >= 2015]
sns.lineplot(ax=axes[0,1], x="Date", y="Price", data=recent, color="green")
axes[0,1].set_title("Brent Oil Prices (2015-2025)")
axes[0,1].set_xlabel("Date")
axes[0,1].set_ylabel("Price (USD)")

#3. Yeraly average prices
yearly_avg = df.groupby("Year")["Price"].mean().reset_index()
sns.barplot(ax=axes[1,0], x="Year", y="Price", data=yearly_avg, color="orange")
axes[1,0].set_title("Average Price per year")
axes[1,0].set_xlabel("Year")
axes[1,0].set_ylabel("Avg Price (USD)")
axes[1,0].tick_params(axis='x', rotation=45)

#4 price distribution histogram
sns.histplot(ax=axes[1,1], data=df, x="Price", bins=40, kde=True, color="purple")
axes[1,1].set_title("Distribution of oil Prices")
axes[1,1].set_xlabel("Price (USD)")
axes[1,1].set_ylabel("Frequency")

plt.tight_layout()
plt.show()