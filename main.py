import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("unemployment in india.csv")

df.columns=df.columns.str.strip()

df["Date"]=pd.to_datetime(df["Date"],dayfirst=True)
df.dropna(inplace=True)

plt.figure(figsize=(15,5))
trend=df.groupby("Date")

trend=trend["Estimated Unemployment Rate (%)"].mean()
plt.subplot(1,2,1)
plt.plot(trend.index, trend.values, color="b",marker='o',linestyle='--',linewidth=2,markersize=12)

plt.title("Unemployment Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Estimated Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.grid(True)


rgn=df.groupby("Region")
rgn=rgn["Estimated Unemployment Rate (%)"].mean()
rgn.sort_values(ascending=False,inplace=True)
rgn=rgn.head(10)

plt.subplot(1,2,2)
plt.bar(rgn.index, rgn.values)

plt.title("Top 10 State by Average Unemployment Rate")
plt.xlabel("State")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(rotation=70)
plt.grid(True)

df["Month"]=df["Date"].dt.month_name()

mnth=df.groupby("Month")

mnth=mnth["Estimated Unemployment Rate (%)"].mean()

Month_order=["January","February","March","April","May","June","July","August","September","October","November","December"]

mnth = mnth.reindex(Month_order)

plt.figure(figsize=(12,5))

plt.plot(mnth.index, mnth.values, color="g",marker='o',linestyle='-',linewidth=4,markersize=10)

plt.title("Monthly Average Unemployment Rate")
plt.xlabel("Month")
plt.ylabel("Average Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.grid(True)

plt.show()


print("Project Insights")
print("1. Unemployment rate increased sharply during COVID-19 (April-May 2020).")
print("2. Tripura has the highest average unemployment rate.")
print("3. Most months before COVID had relatively stable unemployment.")
print("4. Monthly trend shows a sudden rise in April and May.")
print("Project Completed Successfully")



