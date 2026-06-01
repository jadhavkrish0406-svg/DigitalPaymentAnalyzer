import pandas as pd

def run_analysis():
    print("=" * 55)
    print("   INDIA DIGITAL PAYMENT REVOLUTION - KEY INSIGHTS")
    print("=" * 55)

    upi     = pd.read_csv("data/upi_yearly_growth.csv")
    apps    = pd.read_csv("data/app_market_share.csv")
    states  = pd.read_csv("data/state_wise_adoption.csv")
    monthly = pd.read_csv("data/monthly_trend.csv")
    ru      = pd.read_csv("data/rural_urban_gap.csv")
    demo    = pd.read_csv("data/demonetization_impact.csv")

    print("\n[1] UPI GROWTH 2016-2024:")
    print(upi[["Year", "UPI_Transactions_Crore", "UPI_Value_Lakh_Crore"]].to_string(index=False))

    growth = ((upi["UPI_Transactions_Crore"].iloc[-1] - upi["UPI_Transactions_Crore"].iloc[0])
               / upi["UPI_Transactions_Crore"].iloc[0] * 100)
    print(f"\nTotal UPI Growth (2016-2024): {growth:,.0f}%")

    print("\n[2] APP MARKET SHARE (2024):")
    latest_apps = apps[apps["Year"] == 2024]
    print(latest_apps[["App", "Market_Share_%"]].to_string(index=False))

    print("\n[3] TOP 5 STATES BY UPI TRANSACTIONS:")
    print(states.nlargest(5, "UPI_Transactions_Crore")[["State", "UPI_Transactions_Crore", "Digital_Adoption_%"]].to_string(index=False))

    print("\n[4] BOTTOM 5 STATES BY DIGITAL ADOPTION:")
    print(states.nsmallest(5, "Digital_Adoption_%")[["State", "Digital_Adoption_%", "Internet_Penetration_%"]].to_string(index=False))

    print("\n[5] RURAL vs URBAN DIGITAL GAP (2024):")
    latest_ru = ru[ru["Year"] == 2024].iloc[0]
    print(f"Urban Digital Share: {latest_ru['Urban_Digital_Share_%']}%")
    print(f"Rural Digital Share: {latest_ru['Rural_Digital_Share_%']}%")
    print(f"Gap: {latest_ru['Urban_Digital_Share_%'] - latest_ru['Rural_Digital_Share_%']}%")

    print("\n[6] DEMONETIZATION IMPACT (Nov 2016):")
    print(demo[["Month", "Cash_Txn_Index", "Digital_Txn_Index", "UPI_Growth_%"]].to_string(index=False))

    print("\n[7] FESTIVAL SEASON TRANSACTION SPIKE:")
    festival = monthly[monthly["Festival_Season"] == "Yes"]["Transactions_Crore"].mean().round(2)
    normal   = monthly[monthly["Festival_Season"] == "No"]["Transactions_Crore"].mean().round(2)
    print(f"Festival Season Avg Transactions: {festival} Crore")
    print(f"Normal Season Avg Transactions:   {normal} Crore")
    print(f"Festival Spike: {round((festival-normal)/normal*100, 1)}% higher")

    with pd.ExcelWriter("outputs/digital_payment_analysis.xlsx", engine="openpyxl") as writer:
        upi.to_excel(writer, sheet_name="UPI Yearly Growth", index=False)
        apps.to_excel(writer, sheet_name="App Market Share", index=False)
        states.to_excel(writer, sheet_name="State Wise Adoption", index=False)
        monthly.to_excel(writer, sheet_name="Monthly Trend", index=False)
        ru.to_excel(writer, sheet_name="Rural vs Urban", index=False)
        demo.to_excel(writer, sheet_name="Demonetization Impact", index=False)

    print("\n[OK] Full analysis saved to outputs/digital_payment_analysis.xlsx")

if __name__ == "__main__":
    run_analysis()
