# Data Analyst Portfolio | SQL · Python · Excel

Six reproducible analytics case studies using bundled historical teaching datasets. AI-assisted learning portfolio for entry-level analyst roles. Each folder contains business questions, source attribution, limitations and four SQL queries. A shared Python runner generates interactive HTML dashboards, Excel workbooks, CSV query results, cleaned data, SQLite databases and quality audits.

| Case study | Dataset size |
|---|---|
| [Real Estate Sales & Market Intelligence](real-estate-market-intelligence/) | 8,602 city-month source rows |
| [Retail Diamond Pricing & Product Analytics](retail-diamond-pricing/) | 53,940 source rows; 53,920 valid dimensions |
| [Restaurant Revenue & Customer Spending Analytics](restaurant-spending-analysis/) | 244 bills |
| [Car-Sharing Fleet Utilization Analytics](car-sharing-utilization/) | 249 geographic observations |
| [Global Health & Economic Development Analytics](global-health-economic-trends/) | 1,704 country-year observations; 142 countries |
| [Historical Stock Performance & Risk Analytics](historical-stock-performance/) | 105 observations per ticker, six tickers |

## Run locally
```bash
python -m pip install -r requirements.txt
python run_analysis.py all
```
Or run one project: `python run_analysis.py restaurant-spending-analysis`. Open its `outputs/dashboard.html` or `outputs/analysis.xlsx`. No separate database server required.

The [dataset and dashboard index](DATASETS_AND_DASHBOARDS.md) links to the published CSV and HTML files after the publishing workflow succeeds. Other generated outputs remain excluded from Git. These are historical learning cases, not live corporate data. No native Power BI PBIX is included. [Interview preparation](INTERVIEW_PREP.md) and [Power BI practice](POWER_BI_GUIDE.md).

The portfolio is AI-assisted; reproduce and explain each analysis before presenting it in an interview.
