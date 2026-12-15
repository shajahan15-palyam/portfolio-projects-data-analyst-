# Real Estate Sales & Market Intelligence

**Business question:** Where are housing transactions concentrated and how do recorded sales change over time?

**Dataset:** Texas monthly housing data, 2000–2015. 8,602 city-month source rows. [Source documentation](https://ggplot2.tidyverse.org/reference/txhousing.html).

## Method
Audit missing values and duplicates; apply documented cleaning in the shared runner; execute SQLite queries; export a dashboard and Excel results.

## Findings
The original local analysis recorded 4,415,202 sales and approximately $858.5 billion in reported sale value; missing reporting requires caution.

## Limitations
Aggregate data with missing sales and volume; a city-level median cannot be averaged into a statewide median. Historical Texas data only.

## SQL analysis
- [annual sales](sql/annual_sales.sql)
- [city sales](sql/city_sales.sql)
- [annual growth](sql/annual_growth.sql)
- [reporting coverage](sql/reporting_coverage.sql)

## Reproduce
From repository root run `python run_analysis.py real-estate-market-intelligence` after installing requirements. See generated outputs/ for charts, Excel, SQLite, CSVs and data quality audit. Generated files are intentionally not tracked.
