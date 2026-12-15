# Restaurant Revenue & Customer Spending Analytics

**Business question:** Which recorded meal periods and party sizes have higher check values?

**Dataset:** Historical restaurant bill sample. 244 bills. [Source documentation](https://search.r-project.org/CRAN/refmans/reshape/html/tips.html).

## Method
Audit missing values and duplicates; apply documented cleaning in the shared runner; execute SQLite queries; export a dashboard and Excel results.

## Findings
The original local analysis recorded $4,827.77 in bill revenue, $19.79 per check and a weighted tip rate of 15.2%.

## Limitations
One historical waiter sample without dates, menu items or operating costs. Recorded revenue is not full restaurant revenue.

## SQL analysis
- [day revenue](sql/day_revenue.sql)
- [meal checks](sql/meal_checks.sql)
- [party spending](sql/party_spending.sql)
- [meal revenue share](sql/meal_revenue_share.sql)

## Reproduce
From repository root run `python run_analysis.py restaurant-spending-analysis` after installing requirements. See generated outputs/ for charts, Excel, SQLite, CSVs and data quality audit. Generated files are intentionally not tracked.
