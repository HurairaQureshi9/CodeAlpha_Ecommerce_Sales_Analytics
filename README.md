# E-Commerce Sales Data Analysis & Dashboard

**CodeAlpha Data Analytics Internship — Project 1 (EDA + Data Visualization)**

## Overview
This project analyzes transaction-level e-commerce sales data and presents the results through Python EDA, data-quality checks, summary reports, visualizations, and an interactive HTML dashboard.

## Dataset
- File: `data/Ecommerce_Cleaned_Data.csv`
- Records: 392,692
- Columns: 15
- Date coverage: 01 Dec 2010 to 09 Dec 2011
- Countries: 37
- Distinct product descriptions: 3,877

## Key Performance Indicators
| Metric | Result |
|---|---:|
| Total Revenue | £8,887,208.89 |
| Unique Orders | 18,532 |
| Unique Customers | 4,338 |
| Quantity Sold | 5,152,002 |
| Average Order Value | £479.56 |
| Countries | 37 |
| Products | 3,877 |

## Project Structure
```text
CodeAlpha_Ecommerce_Sales_Analytics/
├── data/
│   └── Ecommerce_Cleaned_Data.csv
├── dashboard/
│   └── E-Commerce_Sales_Analytics_Dashboard.html
├── notebooks/
│   └── Ecommerce_Sales_EDA.ipynb
├── src/
│   └── eda_analysis.py
├── reports/
│   ├── data_quality_report.csv
│   ├── kpi_summary.csv
│   ├── monthly_revenue.csv
│   ├── top_10_countries.csv
│   └── top_10_products.csv
├── visuals/
│   ├── monthly_revenue.png
│   ├── top_10_countries.png
│   └── top_10_products.png
├── requirements.txt
└── README.md
```

## How to Run
1. Install Python 3.10+.
2. Open a terminal in the project root.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the analysis:
   ```bash
   python src/eda_analysis.py
   ```
5. Open `notebooks/Ecommerce_Sales_EDA.ipynb` in Jupyter Notebook or VS Code.
6. Open `dashboard/E-Commerce_Sales_Analytics_Dashboard.html` in a web browser.

## Tools & Libraries
Python, Pandas, NumPy, Matplotlib, Jupyter Notebook, HTML, CSS, JavaScript.

## Analysis Scope
- Dataset structure and descriptive statistics
- Missing-value, duplicate, date and numeric-field checks
- Revenue, order, customer and quantity KPIs
- Monthly revenue trend
- Top countries by revenue
- Top products by revenue
- Interactive dashboard for sales performance exploration

## Notes
- Revenue is analyzed from the supplied `Revenue` field.
- Orders and customers are counted distinctly.
- The dashboard is an HTML file and does not require Power BI.
- Monetary values are shown in GBP (£), consistent with the source dataset/dashboard context.

## Dataset Download

The cleaned e-commerce dataset is available here:

[Download Ecommerce_Cleaned_Data.csv](https://drive.google.com/file/d/1AO3aHfeC7EQ_NNOEINChoYq2mVMXY69N/view?usp=sharing)
