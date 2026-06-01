import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

sns.set_theme(style="whitegrid")
COLORS = sns.color_palette("Set2", 10)

upi     = pd.read_csv("data/upi_yearly_growth.csv")
apps    = pd.read_csv("data/app_market_share.csv")
states  = pd.read_csv("data/state_wise_adoption.csv")
monthly = pd.read_csv("data/monthly_trend.csv")
ru      = pd.read_csv("data/rural_urban_gap.csv")
demo    = pd.read_csv("data/demonetization_impact.csv")

# 1. UPI Transaction Growth (2016-2024)
fig, ax1 = plt.subplots(figsize=(11, 5))
ax2 = ax1.twinx()
ax1.bar(upi["Year"], upi["UPI_Transactions_Crore"], color="#2E75B6", alpha=0.8, label="Transactions (Crore)")
ax2.plot(upi["Year"], upi["UPI_Value_Lakh_Crore"], color="#E74C3C", marker="o", linewidth=2.5, label="Value (Lakh Crore)")
ax1.set_title("India UPI Transaction Growth (2016-2024)", fontsize=14, fontweight="bold")
ax1.set_xlabel("Year"); ax1.set_ylabel("Transactions (Crore)", color="#2E75B6")
ax2.set_ylabel("Value (Lakh Crore)", color="#E74C3C")
ax1.legend(loc="upper left"); ax2.legend(loc="upper center")
plt.tight_layout()
plt.savefig("outputs/1_upi_growth.png", dpi=150)
plt.close()
print("[OK] Chart 1 saved: UPI Growth")

# 2. App Market Share Over Years
fig, ax = plt.subplots(figsize=(11, 5))
for app in apps["App"].unique():
    d = apps[apps["App"] == app]
    ax.plot(d["Year"], d["Market_Share_%"], marker="o", linewidth=2.5, label=app)
ax.set_title("UPI App Market Share Battle (2019-2024)", fontsize=14, fontweight="bold")
ax.set_xlabel("Year"); ax.set_ylabel("Market Share %")
ax.legend(); ax.set_ylim(0, 60)
plt.tight_layout()
plt.savefig("outputs/2_app_market_share.png", dpi=150)
plt.close()
print("[OK] Chart 2 saved: App Market Share")

# 3. App Market Share Pie (2024)
fig, ax = plt.subplots(figsize=(7, 7))
latest = apps[apps["Year"] == 2024]
ax.pie(latest["Market_Share_%"], labels=latest["App"], autopct="%1.1f%%",
       colors=sns.color_palette("Set2", 4), startangle=140,
       wedgeprops={"edgecolor": "white", "linewidth": 1.5})
ax.set_title("UPI App Market Share 2024", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/3_app_pie_2024.png", dpi=150)
plt.close()
print("[OK] Chart 3 saved: App Pie 2024")

# 4. Top 10 States by UPI Transactions
fig, ax = plt.subplots(figsize=(11, 5))
top10 = states.nlargest(10, "UPI_Transactions_Crore")
bars = ax.barh(top10["State"], top10["UPI_Transactions_Crore"], color=sns.color_palette("Blues_d", 10))
ax.bar_label(bars, fmt="%.1f Cr", padding=3, fontsize=9)
ax.set_title("Top 10 States by UPI Transactions (2024)", fontsize=14, fontweight="bold")
ax.set_xlabel("Transactions (Crore)"); ax.invert_yaxis()
plt.tight_layout()
plt.savefig("outputs/4_top_states.png", dpi=150)
plt.close()
print("[OK] Chart 4 saved: Top States")

# 5. Digital Adoption % by State
fig, ax = plt.subplots(figsize=(13, 6))
sorted_states = states.sort_values("Digital_Adoption_%", ascending=True)
colors_bar = ["#E74C3C" if x < 55 else "#F39C12" if x < 70 else "#2ECC71" for x in sorted_states["Digital_Adoption_%"]]
bars = ax.barh(sorted_states["State"], sorted_states["Digital_Adoption_%"], color=colors_bar)
ax.bar_label(bars, fmt="%.0f%%", padding=3, fontsize=8)
ax.set_title("Digital Payment Adoption % by State\n(Red=Low, Orange=Medium, Green=High)", fontsize=14, fontweight="bold")
ax.set_xlabel("Digital Adoption %"); ax.set_xlim(0, 100)
plt.tight_layout()
plt.savefig("outputs/5_state_adoption.png", dpi=150)
plt.close()
print("[OK] Chart 5 saved: State Adoption")

# 6. Rural vs Urban Gap
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(ru["Year"], ru["Urban_Digital_Share_%"], marker="o", linewidth=2.5, color="#2E75B6", label="Urban")
ax.plot(ru["Year"], ru["Rural_Digital_Share_%"], marker="s", linewidth=2.5, color="#E74C3C", label="Rural")
ax.fill_between(ru["Year"], ru["Urban_Digital_Share_%"], ru["Rural_Digital_Share_%"], alpha=0.15, color="#7F8C8D")
ax.set_title("Rural vs Urban Digital Payment Gap (2019-2024)", fontsize=14, fontweight="bold")
ax.set_xlabel("Year"); ax.set_ylabel("Digital Payment Share %")
ax.legend(); ax.set_ylim(0, 100)
for _, row in ru.iterrows():
    gap = row["Urban_Digital_Share_%"] - row["Rural_Digital_Share_%"]
    ax.annotate(f"Gap:{gap}%", (row["Year"], (row["Urban_Digital_Share_%"] + row["Rural_Digital_Share_%"])/2),
                ha="center", fontsize=8, color="#7F8C8D")
plt.tight_layout()
plt.savefig("outputs/6_rural_urban_gap.png", dpi=150)
plt.close()
print("[OK] Chart 6 saved: Rural vs Urban Gap")

# 7. Demonetization Impact
fig, ax1 = plt.subplots(figsize=(10, 5))
ax2 = ax1.twinx()
x = range(len(demo["Month"]))
ax1.bar(x, demo["Cash_Txn_Index"], color="#E74C3C", alpha=0.7, label="Cash Index")
ax2.plot(x, demo["Digital_Txn_Index"], color="#2ECC71", marker="o", linewidth=2.5, label="Digital Index")
ax1.set_xticks(list(x)); ax1.set_xticklabels(demo["Month"])
ax1.set_title("Demonetization Impact: Cash vs Digital Transactions\n(Nov 2016 - Mar 2017)", fontsize=14, fontweight="bold")
ax1.set_ylabel("Cash Transaction Index", color="#E74C3C")
ax2.set_ylabel("Digital Transaction Index", color="#2ECC71")
ax1.legend(loc="upper left"); ax2.legend(loc="upper right")
plt.tight_layout()
plt.savefig("outputs/7_demonetization_impact.png", dpi=150)
plt.close()
print("[OK] Chart 7 saved: Demonetization Impact")

# 8. Monthly Transaction Trend with Festival Highlights
fig, ax = plt.subplots(figsize=(14, 5))
colors_m = ["#E74C3C" if f == "Yes" else "#2E75B6" for f in monthly["Festival_Season"]]
ax.bar(range(len(monthly)), monthly["Transactions_Crore"], color=colors_m, alpha=0.8)
ax.set_title("Monthly UPI Transactions (2022-2024)\n(Red = Festival Season)", fontsize=14, fontweight="bold")
ax.set_xlabel("Month"); ax.set_ylabel("Transactions (Crore)")
step = 3
ax.set_xticks(range(0, len(monthly), step))
ax.set_xticklabels(monthly["Month"].iloc[::step], rotation=45, ha="right", fontsize=8)
plt.tight_layout()
plt.savefig("outputs/8_monthly_trend.png", dpi=150)
plt.close()
print("[OK] Chart 8 saved: Monthly Trend")

# 9. Registered Users Growth
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(upi["Year"], upi["Registered_Users_Crore"], marker="o", color="#9B59B6", linewidth=2.5)
ax.fill_between(upi["Year"], upi["Registered_Users_Crore"], alpha=0.2, color="#9B59B6")
for _, row in upi.iterrows():
    ax.annotate(f"{row['Registered_Users_Crore']}Cr", (row["Year"], row["Registered_Users_Crore"]),
                textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8)
ax.set_title("UPI Registered Users Growth (2016-2024)", fontsize=14, fontweight="bold")
ax.set_xlabel("Year"); ax.set_ylabel("Registered Users (Crore)")
plt.tight_layout()
plt.savefig("outputs/9_user_growth.png", dpi=150)
plt.close()
print("[OK] Chart 9 saved: User Growth")

# 10. Full Dashboard
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle("India's Digital Payment Revolution Analyzer - Dashboard", fontsize=16, fontweight="bold", y=1.01)

# (0,0) UPI Growth
axes[0, 0].bar(upi["Year"], upi["UPI_Transactions_Crore"], color="#2E75B6")
axes[0, 0].set_title("UPI Transaction Growth"); axes[0, 0].set_xlabel("Year")

# (0,1) App Market Share 2024
latest = apps[apps["Year"] == 2024]
axes[0, 1].pie(latest["Market_Share_%"], labels=latest["App"], autopct="%1.0f%%",
               colors=sns.color_palette("Set2", 4))
axes[0, 1].set_title("App Market Share 2024")

# (0,2) Rural vs Urban
axes[0, 2].plot(ru["Year"], ru["Urban_Digital_Share_%"], marker="o", label="Urban", color="#2E75B6")
axes[0, 2].plot(ru["Year"], ru["Rural_Digital_Share_%"], marker="s", label="Rural", color="#E74C3C")
axes[0, 2].set_title("Rural vs Urban Gap"); axes[0, 2].legend()

# (1,0) Top 5 States
top5 = states.nlargest(5, "UPI_Transactions_Crore")
axes[1, 0].barh(top5["State"], top5["UPI_Transactions_Crore"], color=sns.color_palette("Blues_d", 5))
axes[1, 0].set_title("Top 5 States"); axes[1, 0].invert_yaxis()

# (1,1) Demonetization
axes[1, 1].plot(demo["Month"], demo["Digital_Txn_Index"], marker="o", color="#2ECC71", linewidth=2)
axes[1, 1].set_title("Demonetization - Digital Spike"); axes[1, 1].tick_params(axis="x", rotation=45)

# (1,2) User Growth
axes[1, 2].plot(upi["Year"], upi["Registered_Users_Crore"], marker="o", color="#9B59B6", linewidth=2)
axes[1, 2].fill_between(upi["Year"], upi["Registered_Users_Crore"], alpha=0.2, color="#9B59B6")
axes[1, 2].set_title("Registered Users Growth")

plt.tight_layout()
plt.savefig("outputs/10_dashboard.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] Chart 10 saved: Full Dashboard")

print("\n[DONE] All charts saved in outputs/ folder!")
