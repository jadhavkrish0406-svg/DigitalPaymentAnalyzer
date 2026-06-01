import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

# ── UPI Transaction Volume & Value (2016-2024) ────────────────────────────────
upi_yearly = pd.DataFrame({
    "Year": [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
    "UPI_Transactions_Crore": [0.01, 0.92, 5.35, 10.79, 22.31, 38.74, 74.05, 117.60, 172.21],
    "UPI_Value_Lakh_Crore":   [0.00, 0.07, 8.76, 18.36, 41.04, 71.54, 125.94, 182.74, 247.81],
    "Active_UPI_Apps":        [1, 3, 7, 10, 15, 20, 25, 30, 35],
    "Registered_Users_Crore": [0.10, 1.25, 4.00, 8.00, 15.00, 23.00, 35.00, 50.00, 65.00],
})
upi_yearly.to_csv("data/upi_yearly_growth.csv", index=False)
print("[OK] UPI yearly data saved")

# ── App Market Share (2019-2024) ──────────────────────────────────────────────
app_data = []
years = [2019, 2020, 2021, 2022, 2023, 2024]
phonepe = [35, 38, 42, 46, 48, 49]
gpay    = [30, 33, 35, 33, 31, 30]
paytm   = [25, 20, 15, 12, 10, 8]
others  = [10, 9, 8, 9, 11, 13]

for i, y in enumerate(years):
    app_data.append({"Year": y, "App": "PhonePe",   "Market_Share_%": phonepe[i]})
    app_data.append({"Year": y, "App": "Google Pay", "Market_Share_%": gpay[i]})
    app_data.append({"Year": y, "App": "Paytm",      "Market_Share_%": paytm[i]})
    app_data.append({"Year": y, "App": "Others",     "Market_Share_%": others[i]})

pd.DataFrame(app_data).to_csv("data/app_market_share.csv", index=False)
print("[OK] App market share data saved")

# ── State-wise UPI Adoption (2024) ───────────────────────────────────────────
states = [
    "Maharashtra", "Karnataka", "Delhi", "Tamil Nadu", "Telangana",
    "Gujarat", "Rajasthan", "Uttar Pradesh", "West Bengal", "Kerala",
    "Andhra Pradesh", "Madhya Pradesh", "Punjab", "Haryana", "Bihar",
    "Odisha", "Assam", "Jharkhand", "Chhattisgarh", "Uttarakhand"
]
state_data = pd.DataFrame({
    "State": states,
    "UPI_Transactions_Crore": [18.5, 15.2, 14.8, 12.3, 11.7, 10.5, 8.2, 7.9, 7.1, 6.8,
                                6.5, 5.9, 5.4, 5.1, 4.8, 3.9, 3.2, 2.8, 2.5, 2.1],
    "Digital_Adoption_%":     [78, 82, 85, 76, 80, 74, 62, 55, 60, 79,
                                68, 58, 70, 72, 45, 52, 48, 44, 42, 65],
    "Avg_Transaction_Value":  [1850, 2100, 2400, 1650, 1900, 1750, 1400, 1200, 1350, 1800,
                                1550, 1300, 1600, 1700, 1100, 1250, 1150, 1050, 1000, 1450],
    "Internet_Penetration_%": [72, 78, 88, 70, 75, 68, 58, 50, 55, 76,
                                62, 54, 65, 68, 40, 48, 44, 40, 38, 60],
})
state_data.to_csv("data/state_wise_adoption.csv", index=False)
print("[OK] State-wise data saved")

# ── Monthly Transaction Trend (2022-2024) ────────────────────────────────────
months = pd.date_range(start="2022-01-01", end="2024-12-01", freq="MS")
base = 500
monthly_data = []
for m in months:
    festival = 1.0
    if m.month in [10, 11]:  # Diwali season
        festival = 1.35
    elif m.month in [3, 4]:  # Holi / New Year
        festival = 1.15
    elif m.month == 12:      # Christmas / New Year
        festival = 1.20
    trend = base * (1 + (m.year - 2022) * 0.28 + (m.month - 1) * 0.01)
    txn = round(trend * festival * random.uniform(0.97, 1.03), 2)
    val = round(txn * random.uniform(1800, 2200), 2)
    monthly_data.append({
        "Month": m.strftime("%b-%Y"),
        "Transactions_Crore": txn,
        "Value_Crore": val,
        "Festival_Season": "Yes" if festival > 1.0 else "No"
    })
pd.DataFrame(monthly_data).to_csv("data/monthly_trend.csv", index=False)
print("[OK] Monthly trend data saved")

# ── Rural vs Urban Digital Payment ───────────────────────────────────────────
rural_urban = pd.DataFrame({
    "Year":                    [2019, 2020, 2021, 2022, 2023, 2024],
    "Urban_Digital_Share_%":   [72,   78,   83,   87,   90,   93],
    "Rural_Digital_Share_%":   [12,   18,   26,   35,   44,   52],
    "Urban_Avg_Txn_Value":     [2100, 2200, 2350, 2500, 2650, 2800],
    "Rural_Avg_Txn_Value":     [450,  520,  650,  780,  920,  1050],
})
rural_urban.to_csv("data/rural_urban_gap.csv", index=False)
print("[OK] Rural vs Urban data saved")

# ── Demonetization Impact (Oct 2016 - Mar 2017) ───────────────────────────────
demo_data = pd.DataFrame({
    "Month":              ["Oct-16", "Nov-16", "Dec-16", "Jan-17", "Feb-17", "Mar-17"],
    "Cash_Txn_Index":     [100, 42, 38, 55, 68, 78],
    "Digital_Txn_Index":  [100, 285, 340, 310, 290, 275],
    "UPI_Growth_%":       [0, 185, 240, 210, 190, 175],
    "ATM_Withdrawals_Cr": [2.8, 1.1, 0.9, 1.4, 1.8, 2.1],
})
demo_data.to_csv("data/demonetization_impact.csv", index=False)
print("[OK] Demonetization impact data saved")

print("\n[DONE] All datasets created successfully!")
