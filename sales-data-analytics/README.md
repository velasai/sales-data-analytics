# Sales Data Analytics

## Overview
Analysed Superstore sales data (2015-2018) to find sales trends, top products and regional performance.

## Tools Used
Python (Pandas, Matplotlib), SQL (SQLite), Power BI

## Key Insights
- Total sales grew from ~480K (2015) to ~722K (2018), roughly 50% growth
- West region is the top performer (~710K); South is the lowest (~389K)
- Technology is the top category (~827K)
- Top product: Canon imageCLASS 2200 Advanced Copier (~61.6K)

## Dashboard
![Dashboard](dashboard/dashboard.png)

## Project Structure
- `data/` : raw and cleaned datasets
- `analysis.py` : data cleaning and analysis (Python)
- `sql/queries.sql` : SQL queries
- `dashboard/` : Power BI dashboard (.pbix) and screenshots

## How to Run
1. Clone the repo
2. `pip install pandas matplotlib`
3. Run `python analysis.py`