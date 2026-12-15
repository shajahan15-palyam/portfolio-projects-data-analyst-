# Retail Diamond Pricing & Product Analytics

**Business question:** How do product characteristics relate to price?

**Dataset:** Historical diamond product dataset. 53,940 source rows; 53,920 valid dimensions. [Source documentation](https://ggplot2.tidyverse.org/reference/diamonds.html).

## Method
Audit missing values and duplicates; apply documented cleaning in the shared runner; execute SQLite queries; export a dashboard and Excel results.

## Findings
The original local analysis found a median valid-item price of $2,401 and excluded 20 rows with invalid dimensions.

## Limitations
Listing prices are not realized sales, margins or causal effects. Product mix confounds comparisons.

## SQL analysis
- [cut prices](sql/cut_prices.sql)
- [carat bands](sql/carat_bands.sql)
- [quality ranking](sql/quality_ranking.sql)
- [cut share](sql/cut_share.sql)

## Reproduce
From repository root run `python run_analysis.py retail-diamond-pricing` after installing requirements. See generated outputs/ for charts, Excel, SQLite, CSVs and data quality audit. Generated files are intentionally not tracked.
