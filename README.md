# India's Digital Payment Revolution Analyzer

> A data analytics project that analyzes India's 8-year transformation from cash to digital payments — covering UPI growth, app market share battles, state-wise adoption, rural vs urban gap, demonetization impact and festival season trends.

---

## Objective

India went from near-zero digital payments in 2016 to 172 Crore UPI transactions per month in 2024. This project answers:
- How did UPI grow from 2016 to 2024?
- Who won the app market share battle — PhonePe, GPay or Paytm?
- Which states adopted digital payments the most?
- How big is the Rural vs Urban digital divide?
- What was the real impact of Demonetization on digital payments?
- Do festival seasons spike UPI transactions?

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core programming |
| Pandas | Data cleaning & analysis |
| Matplotlib | Charts & visualizations |
| Seaborn | Advanced visualizations |
| OpenPyXL | Excel report generation |

---

## Project Structure

```
DigitalPaymentAnalyzer/
│
├── data/
│   ├── upi_yearly_growth.csv
│   ├── app_market_share.csv
│   ├── state_wise_adoption.csv
│   ├── monthly_trend.csv
│   ├── rural_urban_gap.csv
│   └── demonetization_impact.csv
│
├── outputs/
│   ├── 1_upi_growth.png
│   ├── 2_app_market_share.png
│   ├── 3_app_pie_2024.png
│   ├── 4_top_states.png
│   ├── 5_state_adoption.png
│   ├── 6_rural_urban_gap.png
│   ├── 7_demonetization_impact.png
│   ├── 8_monthly_trend.png
│   ├── 9_user_growth.png
│   ├── 10_dashboard.png
│   └── digital_payment_analysis.xlsx
│
├── generate_dataset.py
├── data_cleaning.py
├── analysis.py
├── visualizations.py
├── main.py
├── requirements.txt
└── README.md
```

---

## How to Run

```bash
git clone https://github.com/jadhavkrish0406-svg/DigitalPaymentAnalyzer.git
cd DigitalPaymentAnalyzer
python main.py
```

---

## Key Findings

- UPI transactions grew by **1,722,000%** from 2016 to 2024
- **PhonePe** dominates with 49% market share in 2024
- **Paytm** dropped from 25% (2019) to just 8% (2024)
- **Maharashtra, Karnataka & Delhi** are top 3 UPI states
- Rural digital adoption is still **41% behind** urban areas
- Demonetization caused **285% spike** in digital transactions in Nov 2016
- Festival seasons drive **25-35% higher** UPI transactions

---

## Sample Dashboard

![Dashboard](outputs/10_dashboard.png)

---

## Author

**Krish Jadhav**
- BSc IT | CGPA: 8.90
- Data Analytics & Data Science Certified
- [LinkedIn](https://linkedin.com/in/krishjadhav) | [GitHub](https://github.com/jadhavkrish0406-svg)
