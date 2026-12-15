# Historical Stock Performance & Risk Analytics

**Business question:** How did normalized price changes and observed drawdowns differ between tickers in this historical sample?

**Dataset:** Plotly normalized historical stock-price sample, 2018–2019. 105 observations per ticker, six tickers. [Source documentation](https://plotly.com/python-api-reference/generated/plotly.express.data.html#plotly.express.data.stocks).

## Method
Audit missing values and duplicates; apply documented cleaning in the shared runner; execute SQLite queries; export a dashboard and Excel results.

## Findings
In the bundled sample, the final normalized MSFT value is approximately 1.7882 compared with its starting index of 1.0. This is a historical price-index change, not a forecast or total return.

## Limitations
Sample normalized prices, not live quotes or verified dividend-adjusted returns. No fees, dividends or trading recommendation.

## SQL analysis
- [period change](sql/period_change.sql)
- [max drawdown](sql/max_drawdown.sql)
- [weekly movements](sql/weekly_movements.sql)
- [index history](sql/index_history.sql)

## Reproduce
From repository root run `python run_analysis.py historical-stock-performance` after installing requirements. See generated outputs/ for charts, Excel, SQLite, CSVs and data quality audit. Generated files are intentionally not tracked.
