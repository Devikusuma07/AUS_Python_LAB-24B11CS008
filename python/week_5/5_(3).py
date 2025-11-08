import pandas as pd 
import matplotlib.pyplot as plt 
import matplotlib.dates as mdates 
df_preview = pd.read_csv("tips.csv") 
if "date" in df_preview.columns: 
 df = pd.read_csv("tips.csv", parse_dates=["date"]) 
else: 
 df = df_preview.copy() 
 df["date"] = pd.date_range(start="2025-10-01", periods=len(df), freq="D") 
df = df.sort_values("date") 

g, ax = plt.subplots( gsize=(10, 6))
ax.plot(df["date"], df["total_bill"], marker='o', linestyle='-', color='teal') 
ax.set_title("Total Bill Over Time", fontsize=14) 
ax.set_xlabel("Date", fontsize=12) 
ax.set_ylabel("Total Bill ($)", fontsize=12) 
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %d, %Y')) 
ax.xaxis.set_major_locator(mdates.AutoDateLocator()) 
plt.xticks(rotation=45) 
plt.tight_layout() 
plt.show()



