# Optional Power BI exercise

Run a project, open Power BI Desktop, import its outputs/cleaned.csv and verify data types. Create KPI cards, a chart and a slicer. Compare the dashboard totals against the generated SQL CSVs. For restaurant analysis, use measures Total bill revenue = SUM(fact[total_bill]), Average check = AVERAGE(fact[total_bill]), and Weighted tip rate = DIVIDE(SUM(fact[tip]),SUM(fact[total_bill])). Rename the imported table to fact before using these measures. Save your own PBIX. No PBIX is supplied.
